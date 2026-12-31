"""Bangun draft baru `LITTLE MOMENTS` — edit lengkap dengan musik CapCut BEDA dari `1231` & `WEEKEND IN THE CITY`.

Musik: "Cinematic Piano" — Aliaksei Yukhnevich (music_id 7448932770816509962, 109,09 BPM, beat 0,55 dtk,
downbeat tiap 4 beat mulai 2,18 dtk: 2,18 / 4,36 / 6,55 / 8,73 / 10,91 / 13,10 / 15,28 / 17,46 / 19,64 /
21,83 / 24,01 / 26,19 / 28,37 / 30,56 / 32,74). Intro sepi 0-4 dtk, masuk 4,36 dtk.
Footage: `assets_bank/nd_recap` (12 klip, bank yang belum pernah dipakai di edit lengkap):
slot_00 tram/kota -> slot_01 coffee art -> slot_02 golden trees -> slot_03 dad & kid -> slot_04 turquoise bay
-> slot_05 nyc street -> slot_06 boat wake -> slot_07 night street -> slot_08 window sunset -> slot_09 toddler
-> slot_10 autumn park -> slot_11 beach sunset.
- 11 transisi live CapCut di junction beat: Ghosting Morph -> Frost Merge -> Woozy Grain -> Water Wobble ->
  Smear Sweep -> Aqua Wave Wipe -> Vintage Warp -> Clockwipe Warp -> Particle Fuzz -> Corner Wipe -> White Line Burst.
- Filter live CapCut: Autumn Pastel 24% (beda dari Warm Teal & Latte Flash).
- Efek VectCut: Grain (full) + Light_leak (6,45-8,2) + Film_Frame (28,37-end).
- 28 segmen teks di 8 track: PlayfairDisplay_Bold (judul serif), Pacifico (script), PlayfairDisplay_Italic,
  Montserrat; animasi 渐显 / 向上弹入 / 放大 / 向上滑动 / 渐隐.
- 5 SFX library CapCut: Paper page turn sound 1 scene change swipe, Scene Transition 2, Sparkle wind chime
  sound, Whoosh movie 6, Sparkle Sound Short 2.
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
NAME = "LITTLE MOMENTS"
BANK = ROOT / "assets_bank" / "nd_recap"
SHOW1 = ROOT / "assets_bank" / "_showcase"
SHOW3 = ROOT / "assets_bank" / "_showcase3"
DEMO = ROOT / "assets_bank" / "_little_moments"
MUSIC = ROOT / "assets_bank" / "_music" / "capcut_cinematic_piano_7448932770816509962.mp3"
BEAT = ROOT / "assets_bank" / "_music" / "capcut_cinematic_piano_7448932770816509962.beat"
PF_BOLD_TTF = Path(r"C:\Users\asus_\AppData\Local\CapCut\User Data\Cache\effect\155387741\7dc783e1cc6be2ca8bd21a837b7bd0cc\PlayfairDisplay-Bold.ttf")
WHITE = (1.0, 1.0, 1.0)
CREAM = (0.95, 0.93, 0.88)
PEACH = (1.0, 0.84, 0.66)
FPS = 30

# transisi live CapCut di junction beat (nama katalog_live, durasi dtk) — 11 junction, semua beda
TRANS = [
    ("Ghosting Morph", 0.45),   # -> coffee
    ("Frost Merge", 0.45),      # -> golden trees
    ("Woozy Grain", 0.40),      # -> dad & kid
    ("Water Wobble", 0.45),     # -> turquoise bay
    ("Smear Sweep", 0.40),      # -> nyc street
    ("Aqua Wave Wipe", 0.50),   # -> boat wake
    ("Vintage Warp", 0.40),     # -> night street
    ("Clockwipe Warp", 0.45),   # -> window sunset
    ("Particle Fuzz", 0.50),    # -> toddler
    ("Corner Wipe", 0.40),      # -> autumn park
    ("White Line Burst", 0.50), # -> beach sunset
]
FILTER = "Autumn Pastel"
EFFECTS = ["Grain", "Light_leak", "Film_Frame"]
SFX = [
    # nama katalog_live, start (detik), volume, durasi maksimum (detik)
    ("Paper page turn sound 1 scene change swipe", 0.05, 0.55, 1.30),
    ("Scene Transition 2", 4.30, 0.45, 0.75),
    ("Sparkle wind chime sound(23326)", 13.10, 0.35, 2.40),
    ("Whoosh movie 6(1503715)", 17.40, 0.40, 1.20),
    ("Sparkle Sound Short 2", 28.38, 0.45, 1.00),
]

# font yang dipatch ke VectCut (resource_id dari aset.db) setelah save
FONT_PATCH = {
    "LITTLE": "PlayfairDisplay_Bold",
    "coffee first.": "PlayfairDisplay_Bold",
    "the light was golden,": "PlayfairDisplay_Bold",
    "little hands,": "PlayfairDisplay_Bold",
    "big adventures.": "PlayfairDisplay_Bold",
    "somewhere quiet.": "PlayfairDisplay_Bold",
    "the city called,": "PlayfairDisplay_Bold",
    "time slowed down.": "PlayfairDisplay_Bold",
    "evening walks,": "PlayfairDisplay_Bold",
    "soft sunsets.": "PlayfairDisplay_Bold",
    "the smallest things": "PlayfairDisplay_Bold",
    "fill the heart most.": "PlayfairDisplay_Bold",
    "nowhere else to be.": "PlayfairDisplay_Bold",
    "LITTLE MOMENTS": "PlayfairDisplay_Bold",
    "moments": "Pacifico_Regular",
    "here's to more": "Pacifico_Regular",
}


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


def add_clip_v(script, track, path, start, end, *, src_start=0.0, kf_scale=None, kf_x=None, kf_y=None,
               transition=None, transition_dur=None):
    dur = end - start
    mat = cc.VideoMaterial(str(path))
    seg = cc.VideoSegment(mat, trange_seconds(start, end=end),
                          source_timerange=trange_seconds(src_start, duration=dur), volume=0.0)
    kit._apply_kfs(seg, "uniform_scale", kf_scale)
    kit._apply_kfs(seg, "position_x", [(qsec(t, dur), v) for t, v in (kf_x or [])])
    kit._apply_kfs(seg, "position_y", [(qsec(t, dur), v) for t, v in (kf_y or [])])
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
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-ss", "2.5", "-i", str(BANK / "slot_11.mp4"),
                    "-frames:v", "1", "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920",
                    "-q:v", "2", str(bg)], check=True)
    cv = Image.open(bg).convert("RGB")
    ov = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    for y in range(1920):
        a = int(max(0.0, 0.58 - abs(y - 930) / 900.0) * 255)
        if a > 0:
            d.line([(0, y), (1080, y)], fill=(8, 6, 12, a))
    cv = Image.alpha_composite(cv.convert("RGBA"), ov).convert("RGB")
    dr = ImageDraw.Draw(cv)
    f0 = ImageFont.truetype(_find_ttf("Montserrat"), 30)
    dr.text((540, 742), "A  LITTLE  YEAR-END  DIARY", font=f0, fill=(245, 238, 226), anchor="mm", stroke_width=2,
            stroke_fill=(0, 0, 0))
    f1 = ImageFont.truetype(str(PF_BOLD_TTF), 186)
    dr.text((540, 872), "LITTLE", font=f1, fill=(255, 255, 255), anchor="mm", stroke_width=5, stroke_fill=(0, 0, 0))
    f2 = ImageFont.truetype(_find_ttf("Pacifico"), 132)
    dr.text((540, 1024), "moments", font=f2, fill=(255, 214, 168), anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0))
    f3 = ImageFont.truetype(_find_ttf("Montserrat"), 27)
    dr.text((540, 1136), "COFFEE  ·  GOLDEN TREES  ·  BLUE WATER  ·  SUNSETS", font=f3, fill=(245, 238, 226),
            anchor="mm", stroke_width=2, stroke_fill=(0, 0, 0))
    cv.save(out_path, quality=93)
    return out_path


def build():
    b = load_beats()
    D = [b[3 + 4 * k] for k in range(15)]  # D[0]=2.18 ... D[14]=32.74 (downbeat value=1)
    C = [0.0, D[1], D[2], D[4], D[5], D[6], D[7], D[8], D[9], D[10], D[11], D[12], D[14]]
    END = C[-1]
    assert abs(END - 32.74) < 0.05, END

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
    for i in range(1, 6):
        kit.add_track(script, cc.TrackType.audio, f"sfx{i}", i)

    # ---------------- footage: 12 klip, 11 transisi di junction beat ----------------
    # (file, src_start, kf_scale, kf_x, kf_y)
    clips = [
        ("slot_00.mp4", 0.8, [(0, 1.04), (C[1] - C[0], 1.09)], [(0, 0.012), (C[1] - C[0], -0.012)], None),
        ("slot_01.mp4", 1.0, [(0, 1.06), (C[2] - C[1], 1.12)], [(0, -0.010), (C[2] - C[1], 0.010)], None),
        ("slot_02.mp4", 0.5, [(0, 1.03), (C[3] - C[2], 1.09)], [(0, 0.012), (C[3] - C[2], -0.012)], None),
        ("slot_03.mp4", 1.0, [(0, 1.07), (C[4] - C[3], 1.12)], None, [(0, -0.012), (C[4] - C[3], 0.010)]),
        ("slot_04.mp4", 1.2, [(0, 1.04), (C[5] - C[4], 1.10)], [(0, 0.010), (C[5] - C[4], -0.010)], None),
        ("slot_05.mp4", 1.0, [(0, 1.05), (C[6] - C[5], 1.11)], None, [(0, 0.012), (C[6] - C[5], -0.012)]),
        ("slot_06.mp4", 1.2, [(0, 1.03), (C[7] - C[6], 1.10)], [(0, -0.010), (C[7] - C[6], 0.010)], None),
        ("slot_07.mp4", 1.0, [(0, 1.05), (C[8] - C[7], 1.11)], None, [(0, -0.010), (C[8] - C[7], 0.012)]),
        ("slot_08.mp4", 1.5, [(0, 1.04), (C[9] - C[8], 1.09)], [(0, 0.010), (C[9] - C[8], -0.010)], None),
        ("slot_09.mp4", 1.0, [(0, 1.06), (C[10] - C[9], 1.12)], [(0, -0.010), (C[10] - C[9], 0.010)], None),
        ("slot_10.mp4", 1.5, [(0, 1.04), (C[11] - C[10], 1.10)], None, [(0, 0.010), (C[11] - C[10], -0.010)]),
        ("slot_11.mp4", 0.8, [(0, 1.03), (C[12] - C[11], 1.09)], [(0, 0.012), (C[12] - C[11], -0.012)], None),
    ]
    for i, (fn, src0, kfs, kfx, kfy) in enumerate(clips):
        seg = add_clip_v(script, "main", BANK / fn, C[i], C[i + 1], src_start=src0, kf_scale=kfs, kf_x=kfx, kf_y=kfy,
                         transition=(kit.T("叠化") if i > 0 else None),
                         transition_dur=(TRANS[i - 1][1] * SEC if i > 0 else None))

    # ---------------- overlay vignette + fade in/out ----------------
    shade = SHOW3 / "shade_soft.png"
    black = SHOW1 / "fade_black.png"
    add_img(script, "shade", shade, 0.0, END)
    add_img(script, "fade", black, 0.0, 0.55, kf_alpha=[(0, 1.0), (0.55, 0.0)])
    D2F = 0.95
    add_img(script, "fade", black, END - D2F, END, kf_alpha=[(0, 0.0), (0.06, 0.0), (D2F, 1.0)])

    # ---------------- teks (28 segmen, 8 track) ----------------
    def line(track, text, start, end, *, font, size, color, y, intro, outro="渐隐", intro_dur=0.45, outro_dur=0.30,
             spacing=0, shadow=kit.SOFT_SHADOW_WIDE, background=None):
        kw = dict(font_name=font, size=size, color=color, y=y, shadow=shadow, intro=intro,
                  intro_dur=int(round(intro_dur * SEC)), outro=outro, outro_dur=int(round(outro_dur * SEC)),
                  letter_spacing=spacing, background=background)
        return kit.add_text(script, track, text, start, end, **kw)

    F_SANS, F_TITLE, F_ITALIC = config.FONT_SANS, config.FONT_TITLE_SANS, config.FONT_SERIF_ITALIC
    F_BOLD = config.FONT_SANS_BOLD

    def kicker(track, text, start, end, y):
        return line(track, text, start, end, font=F_SANS, size=4.6, color=PEACH, y=y, intro="渐显",
                    intro_dur=0.35, spacing=4, shadow=kit.SOFT_SHADOW, background=kit.DARK_BG)

    def tend(k, pad=0.16):
        return round(C[k + 1] - pad, 3)

    # Babak 1 (0 -> 4,36) — tram/kota: label + hero + script + sub
    line("t4", "a little year-end diary", 0.10, tend(0), font=F_SANS, size=5.0, color=CREAM, y=0.185,
         intro="渐显", intro_dur=0.50, spacing=6, shadow=kit.SOFT_SHADOW)
    line("t1", "LITTLE", 0.45, tend(0), font=F_BOLD, size=34, color=WHITE, y=0.085, intro="向上弹入",
         intro_dur=0.60)   # patch -> PlayfairDisplay_Bold
    line("t2", "moments", 1.05, tend(0), font=F_SANS, size=27, color=PEACH, y=-0.02, intro="放大",
         intro_dur=0.55)   # patch -> Pacifico_Regular
    line("t3", "coffee · golden trees · blue water · sunsets", 2.18, tend(0), font=F_SANS, size=3.7, color=WHITE,
         y=-0.115, intro="渐显", intro_dur=0.45, spacing=1, shadow=kit.SOFT_SHADOW)

    # Babak 2 (4,36 -> 6,55) — coffee flatlay
    kicker("t5", "01 · slow mornings", 4.42, tend(1), 0.115)
    line("t6", "coffee first.", 4.50, tend(1), font=F_BOLD, size=26, color=WHITE, y=0.005, intro="向上滑动")

    # Babak 3 (6,55 -> 10,91) — golden trees (2 bar)
    kicker("t7", "02 · golden days", 6.62, tend(2), 0.165)
    line("t1", "the light was golden,", 6.70, tend(2), font=F_BOLD, size=23, color=WHITE, y=0.06,
         intro="向上弹入", intro_dur=0.50)
    line("t2", "even on ordinary days.", 8.25, tend(2), font=F_ITALIC, size=12.5, color=CREAM, y=-0.035,
         intro="放大", intro_dur=0.50)

    # Babak 4 (10,91 -> 13,10) — dad & kid
    line("t3", "little hands,", 10.97, tend(3), font=F_BOLD, size=24, color=WHITE, y=0.055, intro="向上滑动")
    line("t4", "big adventures.", 11.18, tend(3), font=F_BOLD, size=24, color=PEACH, y=-0.045, intro="向上弹入",
         intro_dur=0.50)

    # Babak 5 (13,10 -> 15,28) — turquoise bay
    kicker("t5", "03 · somewhere blue", 13.16, tend(4), 0.12)
    line("t6", "somewhere quiet.", 13.24, tend(4), font=F_BOLD, size=26, color=WHITE, y=0.005, intro="放大",
         intro_dur=0.50)

    # Babak 6 (15,28 -> 17,46) — nyc street
    line("t7", "the city called,", 15.34, tend(5), font=F_BOLD, size=25, color=WHITE, y=0.055, intro="向上弹入",
         intro_dur=0.45)
    line("t8", "and we said yes.", 15.95, tend(5), font=F_ITALIC, size=13.5, color=PEACH, y=-0.045, intro="放大",
         intro_dur=0.50)

    # Babak 7 (17,46 -> 19,64) — boat wake
    kicker("t1", "04 · open water", 17.52, tend(6), 0.12)
    line("t2", "time slowed down.", 17.60, tend(6), font=F_BOLD, size=26, color=WHITE, y=0.005, intro="向上滑动",
         intro_dur=0.50)

    # Babak 8 (19,64 -> 21,83) — night street
    line("t3", "evening walks,", 19.70, tend(7), font=F_BOLD, size=26, color=WHITE, y=0.055, intro="渐显",
         intro_dur=0.40)
    line("t4", "and slow talks.", 20.25, tend(7), font=F_ITALIC, size=15, color=CREAM, y=-0.045, intro="放大",
         intro_dur=0.50)

    # Babak 9 (21,83 -> 24,01) — window sunset
    kicker("t5", "05 · quiet evenings", 21.89, tend(8), 0.12)
    line("t6", "soft sunsets.", 21.97, tend(8), font=F_BOLD, size=28, color=WHITE, y=0.005, intro="放大",
         intro_dur=0.50)

    # Babak 10 (24,01 -> 26,19) — toddler
    line("t7", "the smallest things", 24.07, tend(9), font=F_BOLD, size=21.5, color=WHITE, y=0.055,
         intro="向上弹入", intro_dur=0.45)
    line("t8", "fill the heart most.", 24.55, tend(9), font=F_BOLD, size=21.5, color=CREAM, y=-0.045,
         intro="向上滑动", intro_dur=0.45)

    # Babak 11 (26,19 -> 28,37) — autumn park
    kicker("t1", "06 · slow afternoons", 26.25, tend(10), 0.12)
    line("t2", "nowhere else to be.", 26.33, tend(10), font=F_BOLD, size=24, color=WHITE, y=0.005,
         intro="向上滑动", intro_dur=0.45)

    # Babak 12 (28,37 -> 32,74) — beach sunset (2 bar): closing
    line("t3", "here's to more", 28.55, tend(11, 0.16), font=F_SANS, size=23, color=PEACH, y=0.095,
         intro="渐显", intro_dur=0.50)   # patch -> Pacifico_Regular
    line("t4", "LITTLE MOMENTS", 28.95, tend(11, 0.16), font=F_BOLD, size=20.5, color=WHITE, y=0.0,
         intro="向上弹入", intro_dur=0.55)
    line("t5", "see you next year.", 29.85, tend(11, 0.16), font=F_ITALIC, size=14, color=CREAM, y=-0.075,
         intro="放大", intro_dur=0.50)

    # ---------------- efek, filter, musik ----------------
    script.add_effect(cc.VideoSceneEffectType.Betamax, trange_seconds(0, end=END), "fx1")                # Grain full
    script.add_effect(cc.VideoSceneEffectType.Betamax, trange_seconds(6.45, end=8.20), "fx2")           # Light_leak
    script.add_effect(cc.VideoSceneEffectType.Betamax, trange_seconds(C[11], end=END), "fx3")           # Film_Frame
    script.add_filter(cc.FilterType.冷蓝, trange_seconds(0, end=END), "grade", intensity=24)

    music = cc.AudioSegment(str(MUSIC), trange_seconds(0, duration=END), volume=1.0)
    music.add_fade("0.3s", "1.5s")
    script.add_segment(music, "music")

    # ---------------- SFX library CapCut ----------------
    sfx_map = _sfx_cache_map()
    sfx_plan = []
    for i, (nama, st, vol, maxd) in enumerate(SFX):
        a = live_row("efek_suara", nama)
        path = sfx_map.get(a["id"])
        if not path:
            raise RuntimeError(f"SFX tidak ada di cache: {nama} ({a['id']})")
        d = min(float(a.get("durasi_detik") or 1.0), maxd)
        md = float(getattr(cc.AudioMaterial(path), "duration", 0) or 0) / SEC
        if md > 0:
            d = max(0.1, min(d, md) - 0.02)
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

    # ---- patch font: PlayfairDisplay_Bold + Pacifico_Regular ----
    font_rows = {}
    hit = 0
    for t in content["materials"]["texts"]:
        c = json.loads(t["content"])
        txt = c.get("text", "")
        fname = FONT_PATCH.get(txt)
        if fname:
            if fname not in font_rows:
                font_rows[fname] = row("font", fname)
            c["styles"][0]["font"] = {"id": font_rows[fname]["resource_id"], "path": "D:"}
            t["content"] = json.dumps(c, ensure_ascii=False)
            hit += 1
    assert hit == len(FONT_PATCH), (hit, len(FONT_PATCH))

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
    cover = make_cover(ROOT / "output" / "little_moments_cover.jpg")
    shutil.copy2(cover, p.parent / "draft_cover.jpg")
    qa = qa_draft(p.parent, expect_music=True)
    meta = {
        "draft": NAME,
        "duration": round(END, 3),
        "music": "Cinematic Piano - Aliaksei Yukhnevich, CapCut library (music_id 7448932770816509962), "
                 "109.09 BPM, beat 0.55s, downbeat tiap 4 beat mulai 2.18s (BEDA dari 1231 travel folk & "
                 "WEEKEND IN THE CITY cafe aesthetic)",
        "timeline": [{"clip": clips[i][0], "start": round(C[i], 3), "end": round(C[i + 1], 3)} for i in range(12)],
        "transitions": [{"nama": n, "durasi": d} for n, d in TRANS],
        "filter": {"nama": FILTER, "intensitas": 24},
        "effects": EFFECTS,
        "texts": len(content["materials"]["texts"]),
        "text_detail": {
            "patched_vectcut": sorted(FONT_PATCH),
            "fonts": ["PlayfairDisplay_Bold", "Pacifico_Regular", "PlayfairDisplay_Italic", "Montserrat"],
        },
        "sfx": [{"nama": s["nama"], "start": s["start"], "dur": s["dur"]} for s in sfx_plan],
        "cover": str(cover),
        "qa": qa,
    }
    (ROOT / "output" / "little_moments_meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2),
                                                              encoding="utf-8")
    print("draft saved & patched:", p)
    print("QA:", json.dumps(qa, ensure_ascii=False))
    print("cover:", cover)


if __name__ == "__main__":
    build()
