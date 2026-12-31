"""Bangun draft baru `WEEKEND IN THE CITY` — edit lengkap dengan musik CapCut BEDA dari `1231`.

Musik: "cafe aesthetic" (music_id 7369849943040657409, 125 BPM, beat 0.48 dtk, downbeat tiap 4 beat
0.01 / 1.95 / 3.88 / 5.82 / 7.74 / 9.67 / 11.62 / 13.56 / 15.48 / 17.42 / 19.37 / 21.31 / 23.23).
Footage: `assets_bank/nd_weekend_newyork` (6 klip, beda dari `1231` yang pakai nd_daily_vlog_city):
slot_00 skyline -> slot_03 cafe coffee flatlay -> slot_04 Brooklyn bridge -> slot_06 golden hour
chrysler skyline -> slot_07 city lights night -> slot_08 going home evening street.
- 5 transisi live CapCut di junction beat: Zoom Strike -> Wide Stretch -> Bokeh Burn -> Textured Light
  -> Grainy Dissolve.
- Filter live CapCut: Latte Flash 22% (beda dari Warm Teal di `1231`).
- Efek VectCut: Grain (full) + Leak 1 (9.1-10.8, masuk golden hour) + Gold Sparkles (9.67-13.56).
- 17 segmen teks di 8 track: Anton / Montserrat / Poppins_Bold / PlayfairDisplay_Italic + Pacifico
  ("magic hour", "until next weekend,"); animasi 渐显 / 向上弹入 / 放大 / 向上滑动 / 渐隐.
- 4 SFX library CapCut: Shutter Sound of the Camera, Transition I7, Sparkle and simple scene change,
  Whoosh 转场.
- Overlay vignette + fade in/out hitam + cover 1080x1920.
"""
import json
import os
import shutil
import sqlite3
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

import pycapcut as cc  # noqa: E402
from pycapcut import SEC, trange_seconds  # noqa: E402
from factory import config, kit  # noqa: E402
from creator_lab.core.build import _find_ttf, _sfx_cache_map  # noqa: E402
from creator_lab.core.qa import qa_draft  # noqa: E402

DB = ROOT / "skill-pack" / "capcut-pro-editor" / "assets" / "capcut-aset-database" / "aset.db"
NAME = "WEEKEND IN THE CITY"
BANK = ROOT / "assets_bank" / "nd_weekend_newyork"
SHOW1 = ROOT / "assets_bank" / "_showcase"
SHOW3 = ROOT / "assets_bank" / "_showcase3"
DEMO = ROOT / "assets_bank" / "_weekend_city"
MUSIC = ROOT / "assets_bank" / "_music" / "capcut_cafe_aesthetic_7369849943040657409.mp3"
BEAT = ROOT / "assets_bank" / "_music" / "capcut_cafe_aesthetic_7369849943040657409.beat"
WHITE = (1.0, 1.0, 1.0)
CREAM = (0.95, 0.93, 0.88)
YELLOW = (1.0, 0.86, 0.20)
FPS = 30

# transisi live CapCut di junction beat (nama katalog_live, durasi dtk)
TRANS = [("Zoom Strike", 0.38), ("Wide Stretch", 0.40), ("Bokeh Burn", 0.45),
         ("Textured Light", 0.45), ("Grainy Dissolve", 0.45)]
FILTER = "Latte Flash"
EFFECTS = ["Grain", "Leak_1", "Gold_Sparkles"]
SFX = [
    ("Shutter Sound of the Camera", 0.03, 0.55),
    ("Transition I7", None, 0.55),                    # D2 - 0.33
    ("Sparkle and simple scene change", None, 0.50),  # D5
    ("Whoosh 转场", None, 0.50),                      # D9 - 0.42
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
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-ss", "1.5", "-i", str(BANK / "slot_06.mp4"),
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
    dr.text((540, 855), "WEEKEND", font=f1, fill=(255, 255, 255), anchor="mm", stroke_width=5, stroke_fill=(0, 0, 0))
    f2 = ImageFont.truetype(_find_ttf("Poppins_Bold"), 72)
    dr.text((540, 1000), "IN THE CITY", font=f2, fill=(255, 219, 51), anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0))
    f3 = ImageFont.truetype(_find_ttf("Montserrat"), 32)
    dr.text((540, 1088), "COFFEE  ·  BRIDGES  ·  GOLDEN HOUR", font=f3, fill=(245, 238, 226), anchor="mm", stroke_width=2,
            stroke_fill=(0, 0, 0))
    cv.save(out_path, quality=93)
    return out_path


def build():
    b = load_beats()
    D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, END = (
        b[0], b[4], b[8], b[12], b[16], b[20], b[24], b[28], b[32], b[36], b[40], b[44], b[48])
    T_END1 = D2 - 0.12
    T_END2 = D3 - 0.17
    T_END3 = D5 - 0.20
    T_END4 = D7 - 0.18
    T_END5 = D9 - 0.17
    T_END6 = D11 + 0.84

    script = kit.create_draft(NAME)
    kit.add_track(script, cc.TrackType.video, "main", 0)
    kit.add_track(script, cc.TrackType.video, "shade", 1)
    kit.add_track(script, cc.TrackType.video, "fade", 2)
    for i in range(1, 9):
        kit.add_track(script, cc.TrackType.text, f"t{i}", i)
    for i in range(1, 4):
        kit.add_track(script, cc.TrackType.effect, f"fx{i}", i - 1)
    kit.add_track(script, cc.TrackType.filter, "grade", 0)
    kit.add_track(script, cc.TrackType.audio, "music", 0)
    for i in range(1, 5):
        kit.add_track(script, cc.TrackType.audio, f"sfx{i}", i)

    # ---------------- footage + 5 transisi di junction beat ----------------
    add_clip_v(script, "main", BANK / "slot_00.mp4", 0.0, D2, src_start=0.5,
               kf_scale=[(0, 1.04), (D2, 1.10)], kf_x=[(0, 0.012), (D2, -0.012)])
    add_clip_v(script, "main", BANK / "slot_03.mp4", D2, D3, src_start=0.8,
               kf_scale=[(0, 1.06), (D3 - D2, 1.12)], kf_x=[(0, -0.01), (D3 - D2, 0.01)],
               transition=kit.T("叠化"), transition_dur=TRANS[0][1] * SEC)
    add_clip_v(script, "main", BANK / "slot_04.mp4", D3, D5, src_start=1.0,
               kf_scale=[(0, 1.05), (D5 - D3, 1.10)], kf_x=[(0, 0.012), (D5 - D3, -0.012)],
               transition=kit.T("叠化"), transition_dur=TRANS[1][1] * SEC)
    add_clip_v(script, "main", BANK / "slot_06.mp4", D5, D7, src_start=0.6,
               kf_scale=[(0, 1.04), (D7 - D5, 1.11)], kf_x=[(0, 0.0), (D7 - D5, 0.012)],
               transition=kit.T("叠化"), transition_dur=TRANS[2][1] * SEC)
    add_clip_v(script, "main", BANK / "slot_07.mp4", D7, D9, src_start=0.5,
               kf_scale=[(0, 1.07), (D9 - D7, 1.12)], kf_x=[(0, 0.012), (D9 - D7, -0.012)],
               transition=kit.T("叠化"), transition_dur=TRANS[3][1] * SEC)
    add_clip_v(script, "main", BANK / "slot_08.mp4", D9, END, src_start=0.8,
               kf_scale=[(0, 1.03), (END - D9, 1.10)], kf_x=[(0, -0.012), (END - D9, 0.012)],
               transition=kit.T("叠化"), transition_dur=TRANS[4][1] * SEC)

    # ---------------- overlay vignette + fade in/out ----------------
    shade = SHOW3 / "shade_soft.png"
    black = SHOW1 / "fade_black.png"
    add_img(script, "shade", shade, 0.0, END)
    add_img(script, "fade", black, 0.0, 0.45, kf_alpha=[(0, 1.0), (0.45, 0.0)])
    D2F = 0.75
    add_img(script, "fade", black, END - D2F, END, kf_alpha=[(0, 0.0), (0.06, 0.0), (D2F, 1.0)])

    # ---------------- teks (17 segmen, 8 track) ----------------
    def line(track, text, start, end, *, font, size, color, y, intro, outro="渐隐", intro_dur=0.45, outro_dur=0.30,
             spacing=0, shadow=kit.SOFT_SHADOW_WIDE):
        kw = dict(font_name=font, size=size, color=color, y=y, shadow=shadow, intro=intro,
                  intro_dur=int(round(intro_dur * SEC)), outro=outro, outro_dur=int(round(outro_dur * SEC)),
                  letter_spacing=spacing)
        return kit.add_text(script, track, text, start, end, **kw)

    F_SANS, F_TITLE, F_ITALIC = config.FONT_SANS, config.FONT_TITLE_SANS, config.FONT_SERIF_ITALIC
    F_BOLD = config.FONT_SANS_BOLD

    # Babak 1 (0-3.88) — skyline: label + hero + sub
    line("t4", "a little weekend diary", D0, T_END1, font=F_SANS, size=5.0, color=CREAM, y=0.175,
         intro="渐显", intro_dur=0.40, spacing=6, shadow=kit.SOFT_SHADOW)
    line("t1", "WEEKEND", D0, T_END1, font=F_TITLE, size=27, color=WHITE, y=0.07, intro="向上弹入")
    line("t2", "IN THE CITY", D1, T_END1, font=F_BOLD, size=12.5, color=YELLOW, y=-0.025, intro="放大",
         intro_dur=0.45)
    line("t3", "coffee · bridges · golden hour", D1, T_END1, font=F_SANS, size=4.3, color=WHITE, y=-0.12,
         intro="渐显", intro_dur=0.40, spacing=1, shadow=kit.SOFT_SHADOW)

    # Babak 2 (3.88-5.82) — 1 bar: coffee flatlay
    line("t5", "coffee first.", D2, T_END2, font=F_TITLE, size=20, color=WHITE, y=0.02, intro="放大",
         intro_dur=0.45, outro_dur=0.28)

    # Babak 3 (5.82-9.67) — Brooklyn bridge
    line("t6", "then a walk", D3, T_END3, font=F_SANS, size=9.2, color=WHITE, y=0.105, intro="向上滑动")
    line("t7", "across the bridge.", b[14], T_END3, font=F_ITALIC, size=10.6, color=CREAM, y=0.008,
         intro="放大", intro_dur=0.5)
    line("t1", "no map, no rush.", D4, T_END3, font=F_TITLE, size=17, color=YELLOW, y=-0.09, intro="向上弹入")

    # Babak 4 (9.67-13.56) — golden hour skyline
    line("t6", "magic hour", D5, T_END4, font=F_SANS, size=10.2, color=CREAM, y=0.155, intro="渐显",
         intro_dur=0.45)   # font dipatch ke Pacifico setelah save
    line("t5", "the sky turns gold,", b[21], T_END4, font=F_TITLE, size=18, color=WHITE, y=0.045, intro="向上弹入")
    line("t4", "and the city glows.", D6, T_END4, font=F_SANS, size=9.6, color=CREAM, y=-0.055, intro="向上滑动")
    line("t2", "stay a little longer.", b[26], T_END4, font=F_ITALIC, size=10.4, color=YELLOW, y=-0.14,
         intro="放大", intro_dur=0.45, outro_dur=0.25)

    # Babak 5 (13.56-17.42) — city lights night
    line("t7", "city lights on,", D7, T_END5, font=F_SANS, size=9.4, color=WHITE, y=0.10, intro="向上滑动")
    line("t8", "everyone's going somewhere.", b[30], T_END5, font=F_ITALIC, size=8.8, color=CREAM, y=0.0,
         intro="渐显", intro_dur=0.5)
    line("t3", "so are we.", D8, T_END5, font=F_TITLE, size=19, color=YELLOW, y=-0.095, intro="放大",
         intro_dur=0.45)

    # Babak 6 (17.42-23.23) — going home: closing
    line("t1", "until next weekend,", D9, T_END6, font=F_SANS, size=12.5, color=CREAM, y=0.045, intro="渐显",
         intro_dur=0.55, outro_dur=0.35)   # font dipatch ke Pacifico setelah save
    line("t2", "GOOD NIGHT, CITY", D10, T_END6, font=F_SANS, size=5.0, color=WHITE, y=-0.045,
         intro="渐显", intro_dur=0.45, outro_dur=0.35, spacing=7, shadow=kit.SOFT_SHADOW)

    # ---------------- efek, filter, musik ----------------
    script.add_effect(cc.VideoSceneEffectType.Betamax, trange_seconds(0, end=END), "fx1")
    script.add_effect(cc.VideoSceneEffectType.Betamax, trange_seconds(9.1, end=10.8), "fx2")
    script.add_effect(cc.VideoSceneEffectType.Betamax, trange_seconds(D5, end=D7), "fx3")
    script.add_filter(cc.FilterType.冷蓝, trange_seconds(0, end=END), "grade", intensity=22)

    music = cc.AudioSegment(str(MUSIC), trange_seconds(0, duration=END), volume=1.0)
    music.add_fade("0.2s", "1.5s")
    script.add_segment(music, "music")

    # ---------------- SFX library CapCut ----------------
    sfx_map = _sfx_cache_map()
    sfx_plan = []
    starts = {0: SFX[0][1], 1: round(D2 - 0.33, 2), 2: D5, 3: round(D9 - 0.42, 2)}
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
    assert len(trans) == len(TRANS), len(trans)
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

    # ---- patch font script -> Pacifico ("magic hour", "until next weekend,") ----
    f_pac = row("font", "Pacifico_Regular")
    hit = 0
    for t in content["materials"]["texts"]:
        c = json.loads(t["content"])
        if c.get("text", "") in ("magic hour", "until next weekend,"):
            c["styles"][0]["font"] = {"id": f_pac["resource_id"], "path": "D:"}
            t["content"] = json.dumps(c, ensure_ascii=False)
            hit += 1
    assert hit == 2, hit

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
    cover = make_cover(ROOT / "output" / "weekend_city_cover.jpg")
    shutil.copy2(cover, p.parent / "draft_cover.jpg")
    qa = qa_draft(p.parent, expect_music=True)
    meta = {
        "draft": NAME,
        "duration": round(END, 3),
        "music": "cafe aesthetic - CapCut library (music_id 7369849943040657409), 125 BPM, beat 0.48s "
                 "(BEDA dari draft 1231 yang pakai travel folk 7377879412664240140)",
        "footage": ["slot_00.mp4 skyline 0-3.88", "slot_03.mp4 cafe coffee flatlay 3.88-5.82",
                    "slot_04.mp4 Brooklyn bridge 5.82-9.67", "slot_06.mp4 golden hour skyline 9.67-13.56",
                    "slot_07.mp4 city lights night 13.56-17.42", "slot_08.mp4 going home 17.42-23.23"],
        "transitions": [{"nama": n, "durasi": d} for n, d in TRANS],
        "filter": {"nama": FILTER, "intensitas": 22},
        "effects": EFFECTS,
        "texts": 17,
        "sfx": [{"nama": s["nama"], "start": s["start"], "dur": s["dur"]} for s in sfx_plan],
        "cover": str(cover),
        "qa": qa,
    }
    (ROOT / "output" / "weekend_city_meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    print("draft saved & patched:", p)
    print("QA:", json.dumps(qa, ensure_ascii=False))
    print("cover:", cover)


if __name__ == "__main__":
    build()
