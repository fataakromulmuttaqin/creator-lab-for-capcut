"""Assignment slot per role (greedy + diversity), ordering, dan best_window untuk video (L1)."""
from __future__ import annotations

import math
import random
import re

import numpy as np
import cv2

from .scoring import diversity_gain, final_score, role_fit

ROLE_ORDER = {"hero": 0, "cover": 0, "band": 1, "grid_tile": 2, "fullscreen": 3, "montage": 4}


def expand_slots(spec: dict) -> list[dict]:
    slots = []
    for s in spec.get("slots", []):
        for _ in range(int(s.get("count", 1))):
            slots.append({"role": s["role"], "beats": s.get("beats")})
    return slots


def slot_seconds(slot: dict, spec: dict) -> float:
    bpm = float(spec.get("bpm_default") or 110.0)
    if slot.get("beats"):
        return slot["beats"] * 60.0 / bpm
    return float(spec.get("slot_detik_default") or 4.0)


def _clamp(x, lo=0.0, hi=1.0):
    return float(max(lo, min(hi, x)))


def assign(assets: list[dict], spec: dict, seed: int = 42, mode: str = "L1",
           weights: dict | None = None, rejected: list[dict] | None = None,
           alt_n: int = 5) -> tuple[list[dict], list[str]]:
    """Greedy assign kandidat ke slot (role ketat dulu). Kembalikan (entries terurut, warnings).

    Tiap entry menyimpan `alternatif` (top alt_n kandidat lain untuk slot itu, urut skor) untuk override di UI.
    """
    rng = random.Random(seed)
    jitter = [rng.uniform(0.0, 1.0) for _ in assets]
    slots = expand_slots(spec)
    prio = sorted(range(len(slots)), key=lambda i: (ROLE_ORDER.get(slots[i]["role"], 9), i))
    used: set[int] = set()
    chosen: dict[int, dict] = {}
    sel_hists: list[list[float]] = []
    warnings: list[str] = []
    rejected = rejected or []

    def evaluate(a, role, idx):
        div = diversity_gain(a["hist"], sel_hists)
        rf = role_fit(role, a["m"])
        sc = final_score(a["tech"], div, rf, theme_fit=a.get("theme_fit", 0.0), weights=weights, mode=mode)
        return sc + (jitter[idx] if idx is not None else 0.0), sc, div, rf

    for si in prio:
        role = slots[si]["role"]
        pick = None
        for ptype in ("normal", "lowres", "rejected"):
            best = None
            scored = []
            if ptype == "normal":
                pool = [(ai, a) for ai, a in enumerate(assets) if ai not in used and not a["flags"]]
            elif ptype == "lowres":
                pool = [(ai, a) for ai, a in enumerate(assets) if ai not in used and a["flags"]]
            else:
                pool = [(None, a) for a in rejected if a.get("hash") not in {c["asset"]["mf"].hash for c in chosen.values()}]
            for ai, a in pool:
                if ptype == "rejected":
                    used_hash = {c["asset"]["mf"].hash for c in chosen.values()}
                    if a["hash"] in used_hash:
                        continue
                scj, sc, div, rf = evaluate(a, role, ai)
                scored.append((scj, ai, a, sc, div, rf))
                if best is None or scj > best[0]:
                    best = (scj, ai, a, sc, div, rf)
            if best is not None:
                pick = (ptype, best, scored)
                break
        if pick is None:
            warnings.append(f"slot {si + 1} ({role}): tidak ada kandidat tersisa — kekurangan bahan")
            continue
        ptype, (scj, ai, a, sc, div, rf), scored = pick
        if ai is not None:
            used.add(ai)
        alts = []
        for scj2, ai2, a2, sc2, div2, rf2 in sorted(scored, key=lambda x: -x[0]):
            if a2 is a or (ai2 is not None and ai2 == ai):
                continue
            alts.append({"asset": a2, "score_final": round(sc2, 2),
                         "detail": {"tech": a2["tech"], "div": round(div2, 3), "role_fit": round(rf2, 3),
                                    "jitter": round(scj2 - sc2, 3)}})
            if len(alts) >= alt_n:
                break
        chosen[si] = {"asset": a, "score_final": round(sc, 2), "detail": {"tech": a["tech"], "div": round(div, 3),
                     "role_fit": round(rf, 3), "jitter": round(scj - sc, 3)}, "pool": ptype, "alternatif": alts}
        sel_hists.append(a["hist"])
        if ptype == "lowres":
            warnings.append(f"slot {si + 1} ({role}): memakai kandidat resolusi rendah ({a['mf'].name})")
        elif ptype == "rejected":
            warnings.append(f"slot {si + 1} ({role}): memakai kandidat di bawah standar ({a['mf'].name}) — {a.get('alasan_tolak')}")

    entries = []
    for si in range(len(slots)):
        if si in chosen:
            e = dict(chosen[si])
            e["slot"] = si
            e["role"] = slots[si]["role"]
            e["slot_seconds"] = round(slot_seconds(slots[si], spec), 2)
            entries.append(e)
    return order_entries(entries, spec.get("ordering", "given")), warnings


def _nat(s: str):
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", s or "")]


def order_entries(entries: list[dict], ordering: str) -> list[dict]:
    if ordering == "chronology":
        def key(e):
            ca = e["asset"]["mf"].captured_at
            nm = _nat(e["asset"]["mf"].name)
            return (0, ca or "", nm) if ca else (1, "", nm)
        return sorted(entries, key=key)
    if ordering == "energy_arc":
        def en(e):
            m = e["asset"]["m"]
            return 0.5 * m["motion"] + 0.3 * m["colorfulness"] + 0.2 * m["warmth"]
        arr = sorted(entries, key=en)
        k = (len(arr) + 1) // 2
        return arr[:k] + arr[k:][::-1]
    if ordering == "warm_to_cool":
        return sorted(entries, key=lambda e: e["asset"]["m"].get("warmth", 0.0), reverse=True)
    return list(entries)


def best_window(mf, slot_sec: float) -> dict | None:
    """Untuk video: pilih jendela sepanjang slot_sec yang memaksimalkan kualitas frame (L1)."""
    if mf.kind != "video":
        return None
    if mf.duration <= 0:
        return {"start": 0.0, "end": 0.0}
    if mf.duration <= slot_sec or len(mf.frame_times) < 2:
        return {"start": 0.0, "end": round(min(mf.duration, slot_sec), 2)}
    qs = []
    for f in mf.frames:
        gray = (0.299 * f[..., 0] + 0.587 * f[..., 1] + 0.114 * f[..., 2]).astype(np.uint8)
        lap = cv2.Laplacian(gray, cv2.CV_64F).var()
        luma = float(gray.mean()) / 255.0
        qs.append(math.sqrt(max(0.0, lap) / 1500.0) + (1.0 - abs(luma - 0.5) * 2.0))
    times = mf.frame_times
    step = mf.duration / max(1, len(times))
    k = max(1, int(round(slot_sec / max(step, 1e-6))))
    best_i, best_s = 0, -1e9
    for i in range(0, max(1, len(times) - k + 1)):
        s = sum(qs[i:i + k]) / k
        if s > best_s:
            best_s, best_i = s, i
    start = max(0.0, min(times[best_i], max(0.0, mf.duration - slot_sec)))
    return {"start": round(start, 2), "end": round(min(mf.duration, start + slot_sec), 2)}
