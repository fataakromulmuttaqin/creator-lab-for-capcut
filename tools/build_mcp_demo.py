"""Bangun ulang draft `1231` (project demo yang dibuat lewat MCP capcut) jadi edit lengkap.

Aturan wajib editing (31 Des 2026): footage + musik + transisi + teks bervariasi + aset CapCut + cover.
Isi:
- 4 klip footage `assets_bank/nd_daily_vlog_city`: slot_00 (night city) -> slot_04 (coffee/book)
  -> slot_05 (sunset arch) -> slot_08 (sunset drive), semua Ken Burns tipis.
- Musik library CapCut: "Happy Daily Vlog Traveling Folk Indie Acoustic Inspiring" (ActualVibe,
  music_id 7377879412664240140, 109,09 BPM) — fade in 0.2s / out 1.5s.
- 3 transisi live CapCut di junction beat: Grainy Dissolve (b8=4.78) -> Textured Light (b16=9.15)
  -> Bokeh Burn (b28=15.69).
- Filter live CapCut: Warm Teal 22%.
- Efek video VectCut: Grain (full) + Light leak (8.65-10.1) + Film Frame (15.69-end) + Leak 1 (14.9-16.4).
- 13 segmen teks di 8 track (font Anton / Montserrat / PlayfairDisplay_Italic + Pacifico untuk label
  "golden hour"), animasi 渐显 / 向上弹入 / 放大 / 向上滑动 / 渐隐, warna putih/krem/kuning.
- 4 SFX library CapCut: camera shutter (0.41), swish whoosh (4.56), sparkle (9.15), whoosh movie (15.34).
- Overlay vignette + fade in/out hitam + cover 1080x1920.
"""
import json
import os
import shutil
import sqlite3
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

import pycapcut as cc  # noqa: E402
from pycapcut import ClipSettings, SEC, trange_seconds  # noqa: E402
from factory import config, kit  # noqa: E402
from creator_lab.core.build import _find_ttf, _sfx_cache_map  # noqa: E402
from creator_lab.core.qa import qa_draft  # noqa: E402

DB = ROOT / "skill-pack" / "capcut-pro-editor" / "assets" / "capcut-aset-database" / "aset.db"
NAME = "1231"
BANK = ROOT / "assets_bank" / "nd_daily_vlog_city"
SHOW1 = ROOT / "assets_bank" / "_showcase"
SHOW3 = ROOT / "assets_bank" / "_showcase3"
DEMO = ROOT / "assets_bank" / "_mcp_demo"
MUSIC = ROOT / "assets_bank" / "_music" / "capcut_travel_folk_7377879412664240140.mp3"
BEAT = ROOT / "assets_bank" / "_music" / "capcut_travel_folk_7377879412664240140.beat"
WHITE = (1.0, 1.0, 1.0)
CREAM = (0.95, 0.93, 0.88)
YELLOW = (1.0, 0.86, 0.20)
FPS = 30

# transisi & filter live CapCut (katalog_live, status_uji jalan)
TRANS = [("Grainy Dissolve", 0.45), ("Textured Light", 0.60), ("Bokeh Burn", 0.50)]
FILTER = "Warm Teal"
EFFECTS = ["Grain", "Light_leak", "Film_Frame", "Leak_1"]
SFX = [
    # (nama di katalog_live, start, volume)
    ("Camera shutter sound (analog)(808890)", 0.41, 0.55),
    ("swish_whoosh (large)(794558)", None, 0.55),      # start diisi dari beat (D2 - 0.22)
    ("Sparkle Sound Short 2", None, 0.50),             # D4
    ("Whoosh movie 6(1503715)", None, 0.50),           # D7 - 0.35
]


def qsec(t, dur):
    fr = int(round(t * FPS))
    maxfr = max(0, int(round(dur * FPS)) - 1)
    return max(0, min(fr, maxfr)) / FPS


def row(kategori, nama_enum):
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    r = con.execute("SELECT * FROM aset WHERE kategori=? AND nama_enum=? AND sumber='vectcutapi-capcut'",
                    (kategori, nama_enum)).fetchone()
    if r is None:
        raise KeyError(f"{kategori}/{nama_enum}")
    d = dict(r)
    d["params"] = [dict(x) for x in con.execute(
        "SELECT nama, nilai_default, nilai_min, nilai_max FROM param_aset WHERE aset_id=? ORDER BY rowid", (d["id"],))]
    con.close()
    return d


def live_row(kategori, nama):
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    r = con.execute("SELECT * FROM katalog_live WHERE kategori=? AND nama=?", (kategori, nama)).fetchone()
    con.close()
    if r is None:
        raise KeyError(f"live {kategori}/{nama}")
    d = dict(r)
    d["id"] = str(d.get("effect_id") or d.get("resource_id") or "")
    return d


def adj_params(params):
    return [{"default_value": p["nilai_default"], "max_value": p["nilai_max"], "min_value": p["nilai_min"],
             "name": p["nama"], "parameterIndex": i, "portIndex": 0, "value": p["nilai_default"]}
            for i, p in enumerate(params)]


def add_clip_v(script, track, path, start, end, *, src_start=0.0, kf_scale=None, kf_x=None, transition=None,
               transition_dur=None):
    dur = end - start
    mat = cc.VideoMaterial(str(path))
    seg = cc.VideoSegment(mat, trange_seconds(start, end=end),
                          source_timerange=trange_seconds(src_start, duration=dur), volume=0.0)
    kit._apply_kfs(seg, "uniform_scale", kf_scale)
    kit._apply_kfs(seg, "position_x", [(qsec(t, dur), v) for t, v in (kf_x or [])])
    if transition is not None:
        seg.add_transition(transition, duration=transition_dur)
    script.add_segment(seg, track)
    return seg


def add_img(script, track, path, start, end, *, kf_alpha=None):
    dur = end - start
    seg = cc.VideoSegment(cc.VideoMaterial(str(path)), trange_seconds(start, end=end))
    if kf_alpha:
        kit._apply_kfs(seg, "alpha", [(qsec(t, dur), v) for t, v in kf_alpha])
    script.add_segment(seg, track)
    return seg


def load_beats():
    d = json.loads(BEAT.read_text(encoding="utf-8"))
    return [t / 1000.0 for t in d["time"]]


def make_cover(out_path: Path):
    DEMO.mkdir(parents=True, exist_ok=True)
    bg = DEMO / "cover_bg.jpg"
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-ss", "4.5", "-i", str(BANK / "slot_05.mp4"),
                    "-frames:v", "1", "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920",
                    "-q:v", "2", str(bg)], check=True)
    cv = Image.open(bg).convert("RGB")
    ov = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    for y in range(1920):
        a = int(max(0.0, 0.62 - abs(y - 980) / 1000.0) * 255)
        if a > 0:
            d.line([(0, y), (1080, y)], fill=(6, 8, 14, a))
    cv = Image.alpha_composite(cv.convert("RGBA"), ov).convert("RGB")
    dr = ImageDraw.Draw(cv)
    f1 = ImageFont.truetype(_find_ttf("Anton"), 176)
    dr.text((540, 870), "CAPCUT MCP", font=f1, fill=(255, 255, 255), anchor="mm", stroke_width=5, stroke_fill=(0, 0, 0))
    f2 = ImageFont.truetype(_find_ttf("Poppins_Bold"), 62)
    dr.text((540, 1015), "DEMO VIDEO", font=f2, fill=(255, 219, 51), anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0))
    f3 = ImageFont.truetype(_find_ttf("Montserrat"), 34)
    dr.text((540, 1100), "CITY  ·  COFFEE  ·  SUNSET", font=f3, fill=(245, 238, 226), anchor="mm")
    cv.save(out_path, quality=93)
    return out_path


def build():
    b = load_beats()
    D2, D4, D7, END = b[8], b[16], b[28], b[44]      # 4.78 / 9.15 / 15.69 / 24.43
    T_END1 = D2 - 0.15
    T_END2 = D4 - 0.20
    T_END3 = D7 - 0.20
    T_END4 = b[40] - 0.20                            # 22.03

    script = kit.create_draft(NAME)
    kit.add_track(script, cc.TrackType.video, "main", 0)
    kit.add_track(script, cc.TrackType.video, "shade", 1)
    kit.add_track(script, cc.TrackType.video, "fade", 2)
    for i in range(1, 9):
        kit.add_track(script, cc.TrackType.text, f"t{i}", i)
    for i in range(1, 5):
        kit.add_track(script, cc.TrackType.effect, f"fx{i}", i - 1)
    kit.add_track(script, cc.TrackType.filter, "grade", 0)
    kit.add_track(script, cc.TrackType.audio, "music", 0)
    for i in range(1, 5):
        kit.add_track(script, cc.TrackType.audio, f"sfx{i}", i)

    # ---------------- footage + transisi di junction beat ----------------
    add_clip_v(script, "main", BANK / "slot_00.mp4", 0.0, D2, src_start=0.0,
               kf_scale=[(0, 1.05), (D2, 1.11)], kf_x=[(0, 0.0), (D2, 0.015)])
    add_clip_v(script, "main", BANK / "slot_04.mp4", D2, D4, src_start=0.6,
               kf_scale=[(0, 1.07), (D4 - D2, 1.12)], kf_x=[(0, 0.012), (D4 - D2, -0.012)],
               transition=kit.T("叠化"), transition_dur=TRANS[0][1] * SEC)
    add_clip_v(script, "main", BANK / "slot_05.mp4", D4, D7, src_start=1.6,
               kf_scale=[(0, 1.03), (D7 - D4, 1.10)], kf_x=[(0, -0.012), (D7 - D4, 0.012)],
               transition=kit.T("叠化"), transition_dur=TRANS[1][1] * SEC)
    add_clip_v(script, "main", BANK / "slot_08.mp4", D7, END, src_start=15.0,
               kf_scale=[(0, 1.04), (END - D7, 1.11)], kf_x=[(0, 0.012), (END - D7, -0.012)],
               transition=kit.T("叠化"), transition_dur=TRANS[2][1] * SEC)

    # ---------------- overlay vignette + fade in/out ----------------
    shade = SHOW3 / "shade_soft.png"
    black = SHOW1 / "fade_black.png"
    add_img(script, "shade", shade, 0.0, END)
    add_img(script, "fade", black, 0.0, 0.5, kf_alpha=[(0, 1.0), (0.5, 0.0)])
    D2F = 0.8
    add_img(script, "fade", black, END - D2F, END, kf_alpha=[(0, 0.0), (0.06, 0.0), (D2F, 1.0)])

    # ---------------- teks (13 segmen, 8 track) ----------------
    def line(track, text, start, end, *, font, size, color, y, intro, outro="渐隐", intro_dur=0.45, outro_dur=0.30,
             spacing=0, shadow=kit.SOFT_SHADOW_WIDE):
        kw = dict(font_name=font, size=size, color=color, y=y, shadow=shadow, intro=intro,
                  intro_dur=int(round(intro_dur * SEC)), outro=outro, outro_dur=int(round(outro_dur * SEC)),
                  letter_spacing=spacing)
        return kit.add_text(script, track, text, start, end, **kw)

    F_SANS, F_TITLE, F_ITALIC = config.FONT_SANS, config.FONT_TITLE_SANS, config.FONT_SERIF_ITALIC

    # Babak 1 (0-4.78) — night city: label + hero + sub
    line("t4", "a video made with", b[0], T_END1, font=F_SANS, size=5.0, color=CREAM, y=0.175,
         intro="渐显", intro_dur=0.40, spacing=6, shadow=kit.SOFT_SHADOW)
    line("t1", "CAPCUT", b[0], T_END1, font=F_TITLE, size=27, color=WHITE, y=0.07, intro="向上弹入")
    line("t2", "MCP DEMO", b[4], T_END1, font=F_TITLE, size=19, color=YELLOW, y=-0.025, intro="放大", intro_dur=0.5)
    line("t3", "clips · music · transitions", b[4], T_END1, font=F_SANS, size=4.3, color=WHITE, y=-0.12,
         intro="渐显", intro_dur=0.40, spacing=1, shadow=kit.SOFT_SHADOW)

    # Babak 2 (4.78-9.15) — coffee/book
    line("t5", "slow mornings,", D2, T_END2, font=F_SANS, size=10.2, color=WHITE, y=0.105, intro="向上滑动")
    line("t6", "coffee & a good book.", b[10], T_END2, font=F_ITALIC, size=11.2, color=CREAM, y=0.0,
         intro="放大", intro_dur=0.5)
    line("t7", "no rush.", b[12], T_END2, font=F_TITLE, size=19, color=YELLOW, y=-0.095, intro="向上弹入")

    # Babak 3 (9.15-15.69) — sunset arch
    line("t8", "golden hour", D4, T_END3, font=F_SANS, size=9.5, color=CREAM, y=0.145, intro="渐显",
         intro_dur=0.45)   # font dipatch ke Pacifico setelah save
    line("t1", "chase the light,", b[17], T_END3, font=F_TITLE, size=20, color=WHITE, y=0.04, intro="向上弹入")
    line("t2", "let the city glow.", b[20], T_END3, font=F_SANS, size=10.2, color=CREAM, y=-0.06, intro="向上滑动")
    line("t3", "one more frame.", b[24], T_END3, font=F_ITALIC, size=11.8, color=YELLOW, y=-0.15,
         intro="放大", intro_dur=0.5)

    # Babak 4 (15.69-24.43) — sunset drive: closing
    line("t4", "that's a wrap.", D7, T_END4, font=F_ITALIC, size=14.5, color=CREAM, y=0.04, intro="渐显",
         intro_dur=0.5, outro_dur=0.35)
    line("t5", "MADE WITH CAPCUT MCP", b[30], T_END4, font=F_SANS, size=5.0, color=WHITE, y=-0.045,
         intro="渐显", intro_dur=0.5, outro_dur=0.35, spacing=6, shadow=kit.SOFT_SHADOW)

    # ---------------- efek, filter, musik ----------------
    script.add_effect(cc.VideoSceneEffectType.Betamax, trange_seconds(0, end=END), "fx1")
    script.add_effect(cc.VideoSceneEffectType.Betamax, trange_seconds(8.65, end=10.1), "fx2")
    script.add_effect(cc.VideoSceneEffectType.Betamax, trange_seconds(D7, end=END), "fx3")
    script.add_effect(cc.VideoSceneEffectType.Betamax, trange_seconds(14.9, end=16.4), "fx4")
    script.add_filter(cc.FilterType.冷蓝, trange_seconds(0, end=END), "grade", intensity=22)

    music = cc.AudioSegment(str(MUSIC), trange_seconds(0, duration=END), volume=0.85)
    music.add_fade("0.2s", "1.5s")
    script.add_segment(music, "music")

    # ---------------- SFX library CapCut ----------------
    sfx_map = _sfx_cache_map()
    sfx_plan = []
    starts = {0: b[0], 1: D2 - 0.22, 2: D4, 3: D7 - 0.35}
    for i, (nama, _, vol) in enumerate(SFX):
        a = live_row("efek_suara", nama)
        path = sfx_map.get(a["id"])
        if not path:
            raise RuntimeError(f"SFX tidak ada di cache: {nama} ({a['id']})")
        d = min(float(a.get("durasi_detik") or 1.0), 4.0)
        md = float(getattr(cc.AudioMaterial(path), "duration", 0) or 0) / SEC
        if md > 0:
            d = max(0.1, min(d, md) - 0.02)
        st = round(starts[i], 2)
        sseg = cc.AudioSegment(path, trange_seconds(st, duration=round(d, 2)), volume=vol)
        script.add_segment(sseg, f"sfx{i + 1}")
        sfx_plan.append({"asset": a, "path": path, "start": st, "dur": round(d, 2), "nama": nama})

    script.save()
    p = Path(script.save_path)
    content = json.loads(p.read_text(encoding="utf-8"))

    # ---- patch transisi (live CapCut) ----
    trans = content["materials"]["transitions"]
    assert len(trans) == 3, len(trans)
    for mat, (nama, dur) in zip(trans, TRANS):
        r = live_row("transisi", nama)
        mat.update({"name": nama, "effect_id": r["id"], "resource_id": r["id"], "is_overlap": True,
                    "duration": int(round(dur * 1_000_000))})

    # ---- patch filter (live CapCut) ----
    fr = live_row("filter", FILTER)
    for m in content["materials"].get("effects", []):
        if m.get("type") == "filter":
            m.update({"name": FILTER, "effect_id": fr["id"], "resource_id": fr["id"]})

    # ---- patch efek video (VectCut) ----
    effs = [m for m in content["materials"]["video_effects"] if m.get("type") == "video_effect"]
    assert len(effs) == len(EFFECTS), len(effs)
    for mat, nama in zip(effs, EFFECTS):
        r = row("efek_video", nama)
        mat.update({"name": r["nama_tampil"], "effect_id": r["effect_id"], "resource_id": r["resource_id"],
                    "adjust_params": adj_params(r["params"])})

    # ---- patch font "golden hour" -> Pacifico ----
    f_pac = row("font", "Pacifico_Regular")
    hit = 0
    for t in content["materials"]["texts"]:
        c = json.loads(t["content"])
        if c.get("text", "") == "golden hour":
            c["styles"][0]["font"] = {"id": f_pac["resource_id"], "path": "D:"}
            t["content"] = json.dumps(c, ensure_ascii=False)
            hit += 1
    assert hit == 1, hit

    # ---- patch SFX audio -> sound library CapCut ----
    def _norm(path):
        return os.path.normcase(os.path.normpath(str(path)))

    sfx_paths = {_norm(s["path"]): s for s in sfx_plan}
    sfx_patched = 0
    for m in content["materials"].get("audios", []):
        if _norm(m.get("path") or "") in sfx_paths:
            sa = sfx_paths[_norm(m["path"])]
            m.update({"type": "sound", "name": sa["nama"], "effect_id": str(sa["asset"]["id"]), "resource_id": "",
                      "category_name": "heycan_search_sound", "category_id": "0", "app_id": 1775,
                      "music_id": "", "copyright_limit_type": "none"})
            sfx_patched += 1
    assert sfx_patched == len(sfx_plan), (sfx_patched, len(sfx_plan))

    p.write_text(json.dumps(content, ensure_ascii=False), encoding="utf-8")

    # ---- cover + meta + QA ----
    cover = make_cover(ROOT / "output" / "mcp_demo_cover.jpg")
    shutil.copy2(cover, p.parent / "draft_cover.jpg")
    qa = qa_draft(p.parent, expect_music=True)
    meta = {
        "draft": NAME,
        "duration": round(END, 3),
        "beats": {"D2": round(D2, 3), "D4": round(D4, 3), "D7": round(D7, 3), "END": round(END, 3)},
        "music": "Happy Daily Vlog Traveling Folk Indie Acoustic Inspiring - ActualVibe "
                 "(CapCut library, music_id 7377879412664240140), 109.09 BPM",
        "footage": ["slot_00.mp4 night city 0-4.78", "slot_04.mp4 coffee/book 4.78-9.15",
                    "slot_05.mp4 sunset arch 9.15-15.69", "slot_08.mp4 sunset drive 15.69-24.43"],
        "transitions": [{"nama": n, "durasi": d} for n, d in TRANS],
        "filter": {"nama": FILTER, "intensitas": 22},
        "effects": EFFECTS,
        "texts": 13,
        "sfx": [{"nama": s["nama"], "start": s["start"], "dur": s["dur"]} for s in sfx_plan],
        "cover": str(cover),
        "qa": qa,
    }
    (ROOT / "output" / "mcp_demo_meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    print("draft saved & patched:", p)
    print("QA:", json.dumps(qa, ensure_ascii=False))
    print("cover:", cover)


if __name__ == "__main__":
    build()
