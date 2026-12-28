"""Orkestrasi T1: theme spec -> ingest -> L1 -> scoring -> assign -> plan JSON."""
from __future__ import annotations

import json
import time
from datetime import datetime
from pathlib import Path

from . import assign, ingest, l1
from .scoring import L1_WEIGHTS

THEMES_DIR = Path(__file__).resolve().parent.parent / "themes"


def load_theme(theme_id: str, themes_dir: str | Path | None = None) -> dict:
    d = Path(themes_dir) if themes_dir else THEMES_DIR
    p = d / f"{theme_id}.json"
    if not p.exists():
        raise FileNotFoundError(f"tema tidak ditemukan: {p}")
    return json.loads(p.read_text(encoding="utf-8"))


def list_themes(themes_dir: str | Path | None = None) -> list[dict]:
    d = Path(themes_dir) if themes_dir else THEMES_DIR
    out = []
    for p in sorted(d.glob("*.json")):
        if p.name.startswith("_"):
            continue
        try:
            out.append(json.loads(p.read_text(encoding="utf-8")))
        except Exception:
            continue
    return out


def _cache_path(h: str) -> Path:
    return ingest.cache_dir() / f"{h}.json"


def cached_metrics(h: str) -> dict | None:
    p = _cache_path(h)
    if p.exists():
        try:
            return json.loads(p.read_text(encoding="utf-8")).get("m")
        except Exception:
            return None
    return None


def save_metrics(h: str, m: dict) -> None:
    try:
        _cache_path(h).write_text(json.dumps({"versi": 1, "m": m}, ensure_ascii=False), encoding="utf-8")
    except Exception:
        pass


def _reason(m: dict, e: dict) -> str:
    d = e["detail"]
    return (f"tech {d['tech']:.1f} (tajam {m.get('sharpness', 0.0):.2f}, eksposur {m.get('exposure', 0.0):.2f}, "
            f"warna {m.get('colorfulness', 0.0):.2f}, hangat {m.get('warmth', 0.0):.2f}); diversity {d['div']:.2f}; role-fit {d['role_fit']:.2f}")


def build_plan(theme_id: str, directory: str | Path, seed: int = 42, use_cache: bool = True,
               themes_dir: str | Path | None = None) -> dict:
    spec = load_theme(theme_id, themes_dir)
    mood = spec.get("mood", "warm")
    t0 = time.time()
    assets: list[dict] = []
    rejected: list[dict] = []
    skipped: list[dict] = []
    seen: dict[str, str] = {}

    for path, kind in ingest.list_media(directory):
        try:
            mf = ingest.load_media(path, kind, with_frames=False)
        except Exception as e:  # noqa: BLE001
            skipped.append({"file": path.name, "alasan": f"gagal dibaca: {e}"})
            continue
        if mf.hash in seen:
            skipped.append({"file": path.name, "alasan": f"duplikat (hash sama dengan {seen[mf.hash]})"})
            continue
        seen[mf.hash] = path.name
        m = cached_metrics(mf.hash) if use_cache else None
        if m is None:
            mf = ingest.load_media(path, kind, with_frames=True)
            if not mf.frames:
                m = None
            else:
                m = l1.analyze(mf.frames, kind)
                if use_cache:
                    save_metrics(mf.hash, m)
        reason, flags = l1.hard_filter(mf, m)
        if reason:
            rejected.append({"mf": mf, "m": m or {}, "flags": flags, "alasan_tolak": reason, "hash": mf.hash,
                             "hist": (m or {}).get("hist") or [0.0],
                             "tech": l1.tech_score(m, mood) if m else 0.0})
            continue
        assets.append({"mf": mf, "m": m, "flags": flags, "tech": l1.tech_score(m, mood),
                       "hist": m["hist"], "hash": mf.hash})

    entries, warnings = assign.assign(assets, spec, seed=seed, mode="L1", weights=L1_WEIGHTS, rejected=rejected)

    def _slot_row(asset, score_final, detail, urutan, slot_no, role, slot_sec):
        mf = asset["mf"]
        m = asset["m"]
        row = {
            "urutan": urutan,
            "slot": slot_no,
            "role": role,
            "file": mf.name,
            "tipe": mf.kind,
            "hash": mf.hash,
            "resolusi": [mf.width, mf.height],
            "durasi": round(mf.duration, 2) if mf.kind == "video" else None,
            "captured_at": mf.captured_at,
            "skor": {"final": score_final, **detail},
            "metrik": {k: m.get(k) for k in ("sharpness", "exposure", "colorfulness", "warmth", "motion", "faces")},
            "alasan": _reason(m, {"detail": detail, "tech": detail.get("tech", 0.0)}),
        }
        if mf.kind == "video":
            row["best_window"] = assign.best_window(mf, slot_sec)
        return row

    slots_out = []
    for i, e in enumerate(entries):
        row = _slot_row(e["asset"], e["score_final"], e["detail"], i + 1, e["slot"] + 1, e["role"], e["slot_seconds"])
        if e["pool"] != "normal":
            row["pool"] = e["pool"]
        row["alternatif"] = [
            _slot_row(alt["asset"], alt["score_final"], alt["detail"], i + 1, e["slot"] + 1, e["role"], e["slot_seconds"])
            for alt in (e.get("alternatif") or [])
        ]
        slots_out.append(row)

    needs = len(assign.expand_slots(spec))
    return {
        "creator_lab": "0.1.0-t1",
        "dibuat": datetime.now().isoformat(timespec="seconds"),
        "theme": {"id": spec["id"], "nama": spec.get("nama", spec["id"]), "mood": mood,
                  "ordering": spec.get("ordering", "given"), "bpm_default": spec.get("bpm_default"),
                  "slot_detik_default": spec.get("slot_detik_default")},
        "dir": str(Path(directory)),
        "seed": seed,
        "mode": "L1",
        "weights": L1_WEIGHTS,
        "ringkasan": {"file_media": len(seen), "kandidat_lolos": len(assets), "ditolak": len(rejected),
                      "skip": len(skipped), "slot_terisi": len(slots_out), "slot_dibutuhkan": needs,
                      "waktu_detik": round(time.time() - t0, 2)},
        "slots": slots_out,
        "ditolak": [{"file": r["mf"].name, "alasan": r["alasan_tolak"], "flags": r["flags"]} for r in rejected],
        "skip": skipped,
        "warnings": warnings,
    }
