"""T2: builder draft CapCut nyata dari plan JSON + theme-assets.json (+ cover + QA).

Alur: plan JSON (T1) -> pyCapCut (factory.kit) -> patch resource_id aset (transisi/filter/efek/font)
-> draft_cover.jpg + output cover + meta -> QA struktur.

Syarat: CapCut Desktop TERTUTUP saat build (draft ditulis ke folder Projects).
"""
from __future__ import annotations

import json
import os
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import pycapcut as cc  # noqa: E402
from pycapcut import SEC, trange_seconds  # noqa: E402
from PIL import Image, ImageDraw, ImageFont, ImageOps  # noqa: E402

from factory import config, kit  # noqa: E402

from . import qa as qa_mod  # noqa: E402
from .assign import expand_slots, slot_seconds  # noqa: E402
from .plan import load_theme  # noqa: E402

THEME_ASSETS = ROOT / "produk" / "theme-assets.json"
MUSIC_DIR = ROOT / "assets_bank" / "_music"
MUSIC_FILES = {
    "7369849943040657409": "capcut_cafe_aesthetic_7369849943040657409.mp3",
    "7377879412664240140": "capcut_travel_folk_7377879412664240140.mp3",
    "7448932770816509962": "capcut_cinematic_piano_7448932770816509962.mp3",
}
TTF_DIR = Path(os.environ.get("LOCALAPPDATA", "")) / "CapCut" / "User Data" / "Cache" / "effect"
WIN_FONTS = Path(r"C:\Windows\Fonts")
DB_PATH = ROOT / "skill-pack" / "capcut-pro-editor" / "assets" / "capcut-aset-database" / "aset.db"
LAB_DRAFT = Path(os.environ.get("LOCALAPPDATA", "")) / "CapCut" / "User Data" / "Projects" / "com.lveditor.draft" / "TEMPLA LAB" / "draft_content.json"

_ttf_cache: dict[str, str | None] = {}


def _sfx_cache_map() -> dict[str, str]:
    """effect_id SFX -> path mp3 di Cache/music (diambil dari draft TEMPLA LAB hasil panen UI)."""
    out: dict[str, str] = {}
    try:
        c = json.loads(LAB_DRAFT.read_text(encoding="utf-8"))
        for a in c.get("materials", {}).get("audios", []):
            eid = str(a.get("effect_id") or "")
            p = a.get("path") or ""
            if eid and p and os.path.isfile(p):
                out.setdefault(eid, p)
    except Exception:
        pass
    return out


def _anim_params_by_id() -> dict[str, dict]:
    """resource_id animasi teks -> {nama, path_example, category_id, category_name, duration} (live + aset jalan)."""
    out: dict[str, dict] = {}
    try:
        con = sqlite3.connect(DB_PATH)
        for kat in ("animasi_teks_masuk", "animasi_teks_keluar", "animasi_teks_loop"):
            for rid, nama, pj in con.execute("SELECT resource_id, nama, params FROM katalog_live WHERE kategori=?", (kat,)):
                if rid:
                    try:
                        d = json.loads(pj) if pj else {}
                    except Exception:
                        d = {}
                    d["nama"] = nama
                    out[str(rid)] = d
        for r in con.execute("SELECT resource_id, nama_enum, nama_tampil FROM aset WHERE kategori LIKE 'animasi_teks_%' AND status_uji='jalan' AND sumber<>'capcut_ui_live'"):
            rid = str(r[0] or "")
            if rid and rid not in out:
                out[rid] = {"nama": r[2] or r[1] or "", "path_example": "", "category_id": "", "category_name": ""}
        con.close()
    except Exception:
        pass
    return out


def _catalog_map() -> dict[str, dict]:
    """resource_id -> {kategori, nama, file, params} dari katalog_live + aset jalan (non-live)."""
    out: dict[str, dict] = {}
    try:
        con = sqlite3.connect(DB_PATH)
        for kat, nama, rid, nfile, pj in con.execute(
                "SELECT kategori, nama, resource_id, nama_file, params FROM katalog_live WHERE resource_id<>'' OR effect_id<>''"):
            if not rid:
                continue
            try:
                params = json.loads(pj) if pj else {}
            except Exception:
                params = {}
            out[str(rid)] = {"kategori": kat, "nama": nama, "file": nfile or "", "params": params}
        for r in con.execute("SELECT kategori, nama_enum, nama_tampil, resource_id, effect_id FROM aset WHERE status_uji='jalan' AND sumber<>'capcut_ui_live'"):
            rid = str(r[3] or r[4] or "")
            if rid and rid not in out:
                out[rid] = {"kategori": r[0], "nama": r[2] or r[1], "file": r[1] or "", "params": {}}
        con.close()
    except Exception:
        pass
    return out


def capcut_running() -> int:
    out = subprocess.run(["tasklist", "/FI", "IMAGENAME eq CapCut.exe", "/FO", "CSV", "/NH"],
                         capture_output=True, text=True).stdout
    return len([l for l in out.strip().splitlines() if "CapCut.exe" in l])


def load_theme_assets() -> dict:
    return json.loads(THEME_ASSETS.read_text(encoding="utf-8"))


def _find_ttf(name_hint: str | None) -> str | None:
    if not name_hint:
        return None
    key = name_hint.lower()
    if key in _ttf_cache:
        return _ttf_cache[key]
    hint = re.sub(r"[^a-z0-9]", "", key)
    found = None
    if TTF_DIR.is_dir() and hint:
        for p in TTF_DIR.rglob("*.ttf"):
            stem = re.sub(r"[^a-z0-9]", "", p.stem.lower())
            if stem.startswith(hint[:12]) or hint.startswith(stem[:12]):
                found = str(p)
                break
    if found is None and WIN_FONTS.is_dir():
        for cand in ("segoeuib.ttf", "arialbd.ttf", "segoeui.ttf"):
            if (WIN_FONTS / cand).exists():
                found = str(WIN_FONTS / cand)
                break
    _ttf_cache[key] = found
    return found


def _video_frame(path: Path, t: float, out_jpg: Path) -> None:
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", str(path),
                    "-frames:v", "1", "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920",
                    "-q:v", "2", str(out_jpg)], check=True, capture_output=True)


def _photo_canvas(path: Path, out_jpg: Path) -> None:
    with Image.open(path) as im:
        im = ImageOps.exif_transpose(im).convert("RGB")
        w, h = im.size
        target = 1080 / 1920
        if w / h > target:
            nw = int(h * target)
            x0 = (w - nw) // 2
            im = im.crop((x0, 0, x0 + nw, h))
        else:
            nh = int(w / target)
            y0 = (h - nh) // 2
            im = im.crop((0, y0, w, y0 + nh))
        im.resize((1080, 1920), Image.LANCZOS).save(out_jpg, quality=92)


def gen_cover(theme_id: str, spec: dict, assets: dict, plan: dict, plan_dir: Path, out_path: Path,
              line1: str | None = None, line2: str | None = None,
              font_judul: str | None = None, font_line2: str | None = None) -> Path:
    tmp = Path(tempfile.mkdtemp(prefix="creator_lab_cover_"))
    try:
        e = plan["slots"][0]
        src = plan_dir / e["file"]
        bg = tmp / "bg.jpg"
        if e["tipe"] == "video":
            _video_frame(src, float(e.get("best_window", {}).get("start", 0) or 0) + 0.8, bg)
        else:
            _photo_canvas(src, bg)
        cv = Image.open(bg).convert("RGB")
        ov = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        for y in range(1920):
            a = int(max(0.0, 0.56 - abs(y - 1000) / 1080.0) * 255)
            if a > 0:
                d.line([(0, y), (1080, y)], fill=(6, 8, 14, a))
        cv = Image.alpha_composite(cv.convert("RGBA"), ov).convert("RGB")
        dr = ImageDraw.Draw(cv)
        teks = assets.get("contoh_teks") or [spec.get("text", {}).get("title", "CREATOR LAB")]
        line1 = line1 if line1 else teks[0]
        line2 = line2 if line2 is not None else (teks[1] if len(teks) > 1 else "")
        f1a = assets["font"]["judul"]
        f2a = assets["font"].get("script") or assets["font"].get("subjudul") or assets["font"].get("aksen") or f1a
        f1_path = _find_ttf(font_judul or f1a.get("file") or f1a.get("nama")) or _find_ttf(f1a.get("file") or f1a.get("nama"))
        f2_path = _find_ttf(font_line2 or f2a.get("file") or f2a.get("nama")) or f1_path
        size1 = 190
        f1 = None
        while size1 > 50:
            f1 = ImageFont.truetype(f1_path, size1)
            if dr.textlength(line1, font=f1) <= 880:
                break
            size1 -= 6
        dr.text((540, 890), line1, font=f1, fill=(255, 255, 255), anchor="mm", stroke_width=5, stroke_fill=(0, 0, 0))
        if line2:
            size2 = max(54, int(size1 * 0.45))
            f2f = ImageFont.truetype(f2_path, size2)
            while size2 > 30 and dr.textlength(line2, font=f2f) > 880:
                size2 -= 4
                f2f = ImageFont.truetype(f2_path, size2)
            dr.text((540, 1055), line2, font=f2f, fill=(245, 238, 226), anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0))
        cv.save(out_path, quality=93)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return out_path


def build_from_plan(theme_id: str, plan, draft_name: str | None = None, with_music: bool = True,
                    out_dir: str | Path | None = None, fps: int = 30,
                    title_line1: str | None = None, title_line2: str | None = None,
                    music_file: str | None = None, style: dict | None = None) -> dict:
    if capcut_running():
        raise RuntimeError("CapCut sedang berjalan — tutup dulu sebelum build draft (draft ditulis ke folder Projects).")
    if isinstance(plan, (str, Path)):
        plan = json.loads(Path(plan).read_text(encoding="utf-8"))
    spec = load_theme(theme_id)
    assets = load_theme_assets()["tema"][theme_id]
    style = style or {}
    top = assets.get("top10") or None   # gaya top10 (dari zip capcut-drafts-10-style): judul/sub/caption + kf native
    cat = _catalog_map()

    def _res(rid):
        r = cat.get(str(rid))
        if not r:
            return None
        return {"nama": r["nama"], "id": str(rid), "file": r.get("file") or "", "params": r.get("params") or {}}
    plan_dir = Path(plan["dir"])
    if not plan_dir.is_absolute():
        plan_dir = ROOT / plan_dir
    entries = plan.get("slots", [])
    if not entries:
        raise ValueError("plan tanpa slot")
    slots = expand_slots(spec)
    draft_name = draft_name or f"CREATOR LAB DEMO {spec.get('nama', theme_id)}"

    # ---------- jadwal ----------
    sched = []
    t = 0.0
    for e in entries:
        sidx = int(e["slot"]) - 1
        sl = slots[sidx] if 0 <= sidx < len(slots) else {"role": e["role"]}
        want = slot_seconds(sl, spec)
        dur = want
        if e["tipe"] == "video" and e.get("durasi"):
            start = float((e.get("best_window") or {}).get("start", 0) or 0)
            avail = max(0.1, float(e["durasi"]) - start - 0.05)  # margin aman (durasi plan dibulatkan 2 desimal)
            dur = min(want, avail)
        frames = max(2, int(round(dur * fps)))
        dur = frames / fps
        sched.append({"entry": e, "start": t, "dur": dur, "role": e["role"]})
        t += dur
    END = round(t, 3)

    # ---------- transisi di junction (lewati grid_tile & segmen sangat pendek) ----------
    trans_assets = assets.get("transisi", [])
    if style.get("transisi"):
        ov = style["transisi"] if isinstance(style["transisi"], list) else [style["transisi"]]
        res = [x for x in (_res(v) for v in ov) if x]
        if res:
            trans_assets = res
    trans_plan: list[tuple[int, dict]] = []
    if trans_assets:
        k = 0
        for i in range(1, len(sched)):
            if sched[i]["role"] == "grid_tile" or sched[i - 1]["role"] == "grid_tile":
                continue
            if sched[i]["dur"] < 1.0 or sched[i - 1]["dur"] < 1.0:
                continue
            trans_plan.append((i, trans_assets[k % len(trans_assets)]))
            k += 1
    trans_dur_us = int(round(0.4 * SEC))

    # ---------- SFX: judul (0.30) -> junction pertama -> junction terakhir -> penutup ----------
    sfx_assets = assets.get("sfx") or []
    if style.get("sfx") is False:
        sfx_assets = []
    sfx_map = _sfx_cache_map()
    junctions_t = [sched[i]["start"] for i, _ in trans_plan] or [sched[i]["start"] for i in range(1, len(sched))]
    sfx_slots = [0.30] + junctions_t[:1] + (junctions_t[-1:] if len(junctions_t) > 1 else []) + [max(0.0, END - 2.0)]
    sfx_plan: list[dict] = []
    if sfx_assets and sfx_map:
        for i, sa in enumerate(sfx_assets[:4]):
            path = sfx_map.get(str(sa.get("id") or ""))
            if not path:
                continue
            d = min(float(sa.get("durasi_detik") or 1.0), 4.0)
            try:
                md = float(getattr(cc.AudioMaterial(path), "duration", 0) or 0) / SEC
                if md > 0:
                    d = max(0.1, min(d, md) - 0.02)
            except Exception:
                pass
            t = sfx_slots[i] if i < len(sfx_slots) else 0.3 + i
            t = round(max(0.0, min(t, max(0.0, END - d - 0.05))), 2)
            sfx_plan.append({"asset": sa, "path": path, "start": t, "dur": round(d, 2)})

    # ---------- buat draft ----------
    script = kit.create_draft(draft_name)
    kit.add_track(script, cc.TrackType.video, "main", 0)
    kit.add_track(script, cc.TrackType.text, "t1", 1)
    kit.add_track(script, cc.TrackType.text, "t2", 2)
    if top and top.get("captions"):
        kit.add_track(script, cc.TrackType.text, "t3", 3)
    kit.add_track(script, cc.TrackType.effect, "fx1", 0)
    kit.add_track(script, cc.TrackType.filter, "grade", 0)
    if with_music:
        kit.add_track(script, cc.TrackType.audio, "music", 0)
    # satu track per SFX supaya SFX yang panjang/berdekatan tidak saling overlap di track yang sama
    for k in range(len(sfx_plan)):
        kit.add_track(script, cc.TrackType.audio, f"sfx{k + 1}", k + 1)

    trans_at = {i: a for i, a in trans_plan}
    for i, s in enumerate(sched):
        e = s["entry"]
        p = plan_dir / e["file"]
        st, en = s["start"], s["start"] + s["dur"]
        if e["tipe"] == "video":
            src = float((e.get("best_window") or {}).get("start", 0) or 0)
            if src > float(e.get("durasi") or 0) - 0.05:
                src = 0.0
            seg = cc.VideoSegment(cc.VideoMaterial(str(p)), trange_seconds(st, end=en),
                                  source_timerange=trange_seconds(src, duration=s["dur"]), volume=0.0)
        else:
            seg = cc.VideoSegment(cc.VideoMaterial(str(p)), trange_seconds(st, end=en))
        if top and top.get("gerak"):
            g = top["gerak"]
            d = s["dur"]

            def _pickg(v, idx=i):
                if v is None:
                    return None
                if isinstance(v[0], (list, tuple)):
                    return v[idx % len(v)]
                return v

            dk = max(0.01, d - 0.01)   # margin aman: durasi segmen CapCut bisa dibulatkan 1-2 mikrodetik lebih pendek
            sc = _pickg(g.get("scale"))
            if sc:
                kit._apply_kfs(seg, "uniform_scale", [(0.0, float(sc[0])), (dk, float(sc[1]))])
            py = _pickg(g.get("posy"))
            if py:
                kit._apply_kfs(seg, "position_y", [(0.0, float(py[0])), (dk, float(py[1]))])
            px = _pickg(g.get("posx"))
            if px:
                kit._apply_kfs(seg, "position_x", [(0.0, float(px[0])), (dk, float(px[1]))])
            rt = _pickg(g.get("rot"))
            if rt:
                kit._apply_kfs(seg, "rotation", [(0.0, float(rt[0])), (dk, float(rt[1]))])
        if i in trans_at:
            seg.add_transition(kit.T("叠化"), duration=trans_dur_us)
        script.add_segment(seg, "main")

    # ---------- teks ----------
    teks = assets.get("contoh_teks") or [spec.get("text", {}).get("title", "CREATOR LAB")]
    line1 = title_line1 if title_line1 else teks[0]
    line2 = title_line2 if title_line2 is not None else (teks[1] if len(teks) > 1 else "")
    f1a = assets["font"]["judul"]
    f2 = assets["font"].get("script") or assets["font"].get("subjudul") or assets["font"].get("aksen") or assets["font"].get("body") or f1a
    font1, f1name, f1file = f1a["id"], f1a["nama"], f1a.get("file") or f1a["nama"]
    font2, f2name, f2file = f2["id"], f2["nama"], f2.get("file") or f2["nama"]
    if style.get("font_judul"):
        r = _res(style["font_judul"])
        if r:
            font1, f1name, f1file = r["id"], r["nama"], r.get("file") or r["nama"]
    if style.get("font_line2"):
        r = _res(style["font_line2"])
        if r:
            font2, f2name, f2file = r["id"], r["nama"], r.get("file") or r["nama"]
    text_font_map: dict[str, str] = {}
    if top:
        # ---------- gaya top10: judul / sub / caption per klip, animasi keyframe native ----------
        judul = title_line1 if title_line1 else (top.get("judul") or line1)
        sub = title_line2 if title_line2 is not None else (top.get("sub") or "")
        anim = top.get("anim") or "fade"
        line1, line2 = judul, sub

        def _t10_text(trk, text, t0, t1, size, y):
            base_y = 0.0 if anim == "slide" else y
            seg_t = kit.add_text(script, trk, text, t0, t1, font_name=config.FONT_SANS, size=size,
                                 color=kit.WHITE, y=base_y, shadow=kit.SOFT_SHADOW)
            d = max(0.2, t1 - t0 - 0.01)
            if anim == "slide":
                kit._apply_kfs(seg_t, "alpha", [(0.0, 0.0), (min(0.4, d), 1.0)])
                kit._apply_kfs(seg_t, "position_y", [(0.0, y + 0.08), (min(0.5, d), y)])
            elif anim == "pop":
                kit._apply_kfs(seg_t, "scale_x", [(0.0, 0.6), (min(0.3, d), 1.12), (min(0.5, d), 1.0)])
            elif anim == "tilt":
                kit._apply_kfs(seg_t, "rotation", [(0.0, -8.0), (min(0.5, d), 0.0)])
                kit._apply_kfs(seg_t, "scale_x", [(0.0, 0.8), (min(0.5, d), 1.0)])
            else:
                kit._apply_kfs(seg_t, "alpha", [(0.0, 0.0), (min(0.45, d), 1.0)])
            return seg_t

        if judul:
            _t10_text("t1", judul, 0.25, min(0.25 + 2.6, END), 14, 0.3)
            text_font_map[judul] = font1
        if sub:
            _t10_text("t2", sub, max(0.25, END - 2.4), max(0.6, END - 0.2), 11, 0.0)
            text_font_map[sub] = font1
        caps = top.get("captions") or []
        for i, s in enumerate(sched):
            txt = caps[i % len(caps)] if caps else ""
            if not txt:
                continue
            c0 = round(s["start"] + 0.25, 3)
            c1 = min(END, round(s["start"] + s["dur"] - 0.25, 3))
            if c1 - c0 < 0.4:
                continue
            _t10_text("t3", txt, c0, c1, 8, -0.62)
            text_font_map[txt] = font2
    else:
        kit.add_text(script, "t1", line1, 0.30, END - 0.30, font_name=config.FONT_SANS_BOLD, size=14,
                     color=kit.CREAM, y=0.085, shadow=kit.SOFT_SHADOW_WIDE, intro="渐显", outro="渐隐",
                     intro_dur=0.45 * SEC, outro_dur=0.3 * SEC)
        if line2:
            kit.add_text(script, "t2", line2, 0.55, END - 0.30, font_name=config.FONT_SANS, size=22,
                         color=kit.WHITE, y=-0.02, shadow=kit.SOFT_SHADOW_WIDE, intro="渐显", outro="渐隐",
                         intro_dur=0.45 * SEC, outro_dur=0.3 * SEC)
        text_font_map[line1] = font1
        if line2:
            text_font_map[line2] = font2

    # ---------- efek video + filter (bisa dioverride style) ----------
    fx_asset = (assets.get("efek_video") or [None])[0]
    flt_asset = (assets.get("filter") or [None])[0]
    flt_intensity = float(flt_asset.get("intensity_saran", 15)) if flt_asset else 15.0
    if "filter" in style:
        fv = style.get("filter")
        if fv in (None, "", False):
            flt_asset = None
        else:
            r = _res(fv)
            if r:
                flt_asset = {"nama": r["nama"], "id": r["id"]}
    if style.get("filter_intensity") not in (None, ""):
        try:
            flt_intensity = float(style["filter_intensity"])
        except Exception:
            pass
    if "efek_video" in style:
        ev = style.get("efek_video")
        if ev in (None, "", False):
            fx_asset = None
        else:
            r = _res(ev)
            if r:
                fx_new = {"nama": r["nama"], "id": r["id"]}
                pd = {x.get("name"): x.get("value", x.get("default"))
                      for x in (r.get("params", {}).get("adjust_params") or []) if x.get("name")}
                if pd:
                    fx_new["params_default"] = pd
                fx_asset = fx_new
    if fx_asset:
        script.add_effect(cc.VideoSceneEffectType.Betamax, trange_seconds(0, end=END), "fx1")
    if flt_asset:
        script.add_filter(cc.FilterType.温柔, trange_seconds(0, end=END), "grade", intensity=flt_intensity)

    # ---------- musik ----------
    music_path = None
    if with_music:
        if music_file:
            cand = MUSIC_DIR / Path(str(music_file)).name
            if cand.exists():
                music_path = cand
        if music_path is None:
            mid = str(assets.get("musik_saran", {}).get("music_id") or "")
            fn = MUSIC_FILES.get(mid)
            if fn and (MUSIC_DIR / fn).exists():
                music_path = MUSIC_DIR / fn
        if music_path is not None:
            mus = cc.AudioSegment(str(music_path), trange_seconds(0, duration=END), volume=0.85)
            mus.add_fade("0.2s", "1.2s")
            script.add_segment(mus, "music")
        else:
            with_music = False

    for k, sp in enumerate(sfx_plan):
        sseg = cc.AudioSegment(sp["path"], trange_seconds(sp["start"], duration=sp["dur"]), volume=0.6)
        script.add_segment(sseg, f"sfx{k + 1}")

    script.save()
    p = Path(script.save_path)
    content = json.loads(p.read_text(encoding="utf-8"))

    # ---------- patch aset (pola terbukti ND-K / ND-J) ----------
    trans = content["materials"].get("transitions", [])
    for mat, (si, a) in zip(trans, trans_plan):
        mat.update({"name": a["nama"], "effect_id": a["id"], "resource_id": a["id"],
                    "is_overlap": True, "duration": trans_dur_us})
    if flt_asset:
        for m in content["materials"].get("effects", []):
            if m.get("type") == "filter":
                m.update({"name": flt_asset["nama"], "effect_id": flt_asset["id"], "resource_id": flt_asset["id"]})
    if fx_asset:
        effs = [m for m in content["materials"].get("video_effects", []) if m.get("type") == "video_effect"]
        if effs:
            pd = fx_asset.get("params_default") or {}
            adj = [{"name": k, "value": v, "default_value": v, "left_value": 0.0, "right_value": 0.0,
                    "is_linked": True, "element_id": "", "value_str": ""} for k, v in pd.items()]
            effs[0].update({"name": fx_asset["nama"], "effect_id": fx_asset["id"], "resource_id": fx_asset["id"],
                            "adjust_params": adj})
    hit = 0
    for tmat in content["materials"].get("texts", []):
        c = json.loads(tmat["content"])
        txt = c.get("text", "")
        fid = text_font_map.get(txt)
        if fid:
            c["styles"][0]["font"] = {"id": fid, "path": "D:"}
            tmat["content"] = json.dumps(c, ensure_ascii=False)
            hit += 1

    # ---------- patch SFX: material audio lokal -> sound library (effect_id) ----------
    sfx_paths = {sp["path"]: sp["asset"] for sp in sfx_plan}
    sfx_patched = 0
    for m in content["materials"].get("audios", []):
        if m.get("path") in sfx_paths:
            sa = sfx_paths[m["path"]]
            m.update({"type": "sound", "name": sa["nama"], "effect_id": str(sa["id"]), "resource_id": "",
                      "category_name": "heycan_search_sound", "category_id": "0", "app_id": 1775,
                      "music_id": "", "copyright_limit_type": "none"})
            sfx_patched += 1

    # ---------- patch animasi teks live (material_animations) ----------
    anim_params = _anim_params_by_id()
    ma_dur: dict[str, int] = {}
    for tr in content.get("tracks", []):
        for seg in tr.get("segments", []):
            for ref in seg.get("extra_material_refs", []) or []:
                ma_dur[ref] = seg.get("target_timerange", {}).get("duration", 0)
    anim_cfg = dict(assets.get("animasi_teks") or {})
    for typ, key in (("in", "anim_in"), ("out", "anim_out")):
        rid = style.get(key)
        if rid:
            r = _res(rid)
            if r:
                anim_cfg[typ] = [{"nama": r["nama"], "id": r["id"]}]
    anims_used: list[dict] = []
    for ma in content["materials"].get("material_animations", []):
        tdur = ma_dur.get(ma.get("id")) or 0
        for a in ma.get("animations", []) or []:
            typ = a.get("type")
            cand_list = anim_cfg.get(typ) or []
            if not cand_list:
                continue
            n = sum(1 for x in anims_used if x["type"] == typ)
            cand = cand_list[n % len(cand_list)]
            pmeta = anim_params.get(str(cand["id"]), {})
            a.update({"id": cand["id"], "resource_id": str(cand["id"]), "name": cand["nama"],
                      "path": pmeta.get("path_example") or a.get("path", ""),
                      "category_id": pmeta.get("category_id", ""), "category_name": pmeta.get("category_name", ""),
                      "source_platform": 1, "third_resource_id": "0", "request_id": ""})
            if pmeta.get("duration"):
                a["duration"] = int(pmeta["duration"])
            if typ == "out" and tdur:
                a["start"] = max(0, int(tdur) - int(a.get("duration") or 500000))
            anims_used.append({"type": typ, "nama": cand["nama"], "id": str(cand["id"])})

    p.write_text(json.dumps(content, ensure_ascii=False), encoding="utf-8")

    # ---------- cover ----------
    out_dir = Path(out_dir) if out_dir else ROOT / "output"
    out_dir.mkdir(parents=True, exist_ok=True)
    slug = re.sub(r"[^a-z0-9]+", "_", draft_name.lower()).strip("_") or "creator_lab"
    cover_out = out_dir / f"{slug}_cover.jpg"
    gen_cover(theme_id, spec, assets, plan, plan_dir, cover_out, line1=line1, line2=line2,
              font_judul=f1file, font_line2=(f1file if top else f2file))
    shutil.copy2(cover_out, p.parent / "draft_cover.jpg")

    # ---------- QA ----------
    qa_res = qa_mod.qa_draft(p.parent, expect_music=bool(with_music))

    meta = {
        "draft": draft_name, "theme": theme_id, "dibuat": datetime.now().isoformat(timespec="seconds"),
        "duration": END, "draft_dir": str(p.parent), "cover": str(cover_out),
        "music": music_path.name if music_path else None,
        "assets_used": {"font_judul": f1name, "font_line2": f2name,
                        "transisi": [a["nama"] for _, a in trans_plan],
                        "filter": flt_asset["nama"] if flt_asset else None,
                        "filter_intensity": flt_intensity if flt_asset else None,
                        "efek_video": fx_asset["nama"] if fx_asset else None,
                        "sfx": [{"nama": sp["asset"]["nama"], "pada": sp["start"]} for sp in sfx_plan],
                        "animasi_teks": anims_used},
        "jadwal": [{"urutan": i + 1, "role": s["role"], "file": s["entry"]["file"],
                    "mulai": round(s["start"], 2), "durasi": round(s["dur"], 2)} for i, s in enumerate(sched)],
        "qa": qa_res,
    }
    meta_path = out_dir / f"{slug}_meta.json"
    meta_path.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    return {"draft": draft_name, "draft_dir": str(p.parent), "duration": END, "cover": str(cover_out),
            "meta": str(meta_path), "qa": qa_res, "music": meta["music"],
            "transisi": meta["assets_used"]["transisi"], "filter": meta["assets_used"]["filter"],
            "efek": meta["assets_used"]["efek_video"], "font_patched": hit,
            "sfx": [sp["asset"]["nama"] for sp in sfx_plan], "sfx_patched": sfx_patched,
            "animasi": anims_used}
