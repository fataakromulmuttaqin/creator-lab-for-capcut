"""Bangun draft baru `WILD & FREE` — nature escape (tema: hutan/gunung/padang/laut/sunset).

Berbeda total dari 3 project harian sebelumnya (1231 city vlog, WEEKEND IN THE CITY,
LITTLE MOMENTS year-end diary): tema alam/bebas, musik akustik nature, font display
BlackMango + editorial OldStandard, filter Sunny Breeze, efek Blossom Glow/Prism Flare/Film Frame.

Musik: "Beautiful Wild Nature" — Simon Armitage (music_id 7376182933185480741, 82,19 BPM,
beat 0,73 dtk, downbeat value=1 tiap ~2,93 dtk mulai 0,32 dtk). Diambil dari panel Audio
CapCut (search "nature" -> baris 1) lewat draft TT Audio Harvest; mp3+.beat di-cache lalu
disalin ke assets_bank/_music/.
Footage: `assets_bank/wild_nature` (15 klip dari `footage capcut/`, bank 01/02/03/08):
road sun -> autumn forest -> tall pines -> bamboo -> mountain path -> empty road ->
green meadow -> red poppies -> golden wheat -> turquoise waves -> woman at sea ->
feet on sand -> arms-open sunset beach -> river sunset -> sunset timelapse.
- 14 transisi live CapCut, semua beda: Organic Holes -> Vertical Unfold -> Dot Blur Wipe ->
  Panel Wipe -> Sequence Flip -> Fisheye Sweep -> Ripped Wipe -> Strip Steps -> Tile Cover ->
  Water Distort -> Strip Click -> Horizontal Flip -> Photo Stack -> Anime Shift.
- Filter live CapCut: Sunny Breeze 28%.
- Efek VectCut (status jalan): Film_Frame (full) + Blossom Glow (babak padang) +
  Prism Flare (klimax sunset).
- 27 segmen teks di 8 track: BlackMango_Black (display), OldStandardTT_Regular (editorial),
  Montserrat (kicker/sub); animasi 渐显 / 向上弹入 / 放大 / 向上滑动 / 渐隐; 5 kicker pill gelap.
- 5 SFX library CapCut: wind whoosh, wind transition, short bell, swish whoosh, sparkle.
- Overlay vignette + fade hitam in/out + cover 1080x1920.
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
NAME = "WILD & FREE"
BANK = ROOT / "assets_bank" / "wild_nature"
SHOW1 = ROOT / "assets_bank" / "_showcase"
SHOW3 = ROOT / "assets_bank" / "_showcase3"
MUSIC_ID = "7376182933185480741"
MUSIC = ROOT / "assets_bank" / "_music" / f"capcut_beautiful_wild_nature_{MUSIC_ID}.mp3"
BEAT = ROOT / "assets_bank" / "_music" / f"capcut_beautiful_wild_nature_{MUSIC_ID}.beat"
BLACKMANGO_TTF = Path(r"C:\Users\asus_\AppData\Local\CapCut\User Data\Cache\effect\133755993"
                      r"\8fe0a5dfb979cfff2e326617c543b4ab\BlackMango-Black.ttf")
WHITE = (1.0, 1.0, 1.0)
CREAM = (0.95, 0.93, 0.88)
GOLD = (1.0, 0.82, 0.45)
SAGE = (0.80, 0.88, 0.68)
FPS = 30

# 14 transisi live CapCut di junction downbeat (nama katalog_live, durasi dtk)
TRANS = [
    ("Organic Holes", 0.50),      # road -> autumn forest
    ("Vertical Unfold", 0.45),    # -> tall pines
    ("Dot Blur Wipe", 0.50),      # -> bamboo
    ("Panel Wipe", 0.45),         # -> mountain path
    ("Sequence Flip", 0.40),      # -> empty road
    ("Fisheye Sweep", 0.50),      # -> green meadow
    ("Ripped Wipe", 0.45),        # -> red poppies
    ("Strip Steps", 0.45),        # -> golden wheat
    ("Tile Cover", 0.50),         # -> turquoise waves
    ("Water Distort", 0.50),      # -> woman at sea
    ("Strip Click", 0.40),        # -> feet on sand
    ("Horizontal Flip", 0.45),    # -> arms-open sunset
    ("Photo Stack", 0.50),        # -> river sunset
    ("Anime Shift", 0.45),        # -> sunset timelapse
]
FILTER = "Sunny Breeze"
EFFECTS = ["Film_Frame", "Blossom Glow", "Prism Flare"]
SFX = [
    # nama katalog_live, start (detik), volume, durasi maksimum (detik)
    ("wind noise_whoosh(1397209)", 0.10, 0.50, 2.60),
    ("Scene changes and transition sounds that cut through the wind(1432916)", 3.20, 0.45, 1.60),
    ("Short bell sound", 17.95, 0.35, 2.00),
    ("swish_whoosh (large)(794558)", 26.62, 0.40, 0.80),
    ("Sparkle (for expressing the beauty of sparkling)(104410)", 35.50, 0.32, 3.20),
]

# font yang dipatch ke VectCut (resource_id dari aset.db) setelah save
FONT_PATCH = {
    # BlackMango_Black (display outdoor)
    "WILD": "BlackMango_Black",
    "& FREE": "BlackMango_Black",
    "the forest keeps": "BlackMango_Black",
    "breathe it all in.": "BlackMango_Black",
    "up where the air": "BlackMango_Black",
    "stay a little": "BlackMango_Black",
    "color everywhere.": "BlackMango_Black",
    "the sea doesn't": "BlackMango_Black",
    "hurry.": "BlackMango_Black",
    "alive.": "BlackMango_Black",
    "stay wild.": "BlackMango_Black",
    "WILD & FREE": "BlackMango_Black",
    # OldStandardTT_Regular (editorial serif)
    "its own time.": "OldStandardTT_Regular",
    "feels new.": "OldStandardTT_Regular",
    "go where the road goes.": "OldStandardTT_Regular",
    "longer in the green.": "OldStandardTT_Regular",
    "golden, even on\nordinary days.": "OldStandardTT_Regular",
    "neither should we.": "OldStandardTT_Regular",
    "bare feet, warm sand.": "OldStandardTT_Regular",
    "take only memories.": "OldStandardTT_Regular",
    "until the next trail.": "OldStandardTT_Regular",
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


def live_effect(nama):
    """Efek video live UI dari katalog_live (sumber capcut_ui_effects), termasuk template adjust_params."""
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    r = con.execute("SELECT * FROM katalog_live WHERE kategori='efek_video' AND nama=?", (nama,)).fetchone()
    con.close()
    if r is None:
        raise KeyError(f"live efek_video/{nama}")
    d = dict(r)
    pj = json.loads(d.get("params") or "{}")
    ap = []
    for p in pj.get("adjust_params", []):
        ap.append({"name": p.get("name"),
                   "value": p.get("value", p.get("default", 1.0)),
                   "default_value": p.get("default", p.get("default_value", 1.0)),
                   "left_value": p.get("left", p.get("left_value", 0.0)),
                   "right_value": p.get("right", p.get("right_value", 0.0)),
                   "is_linked": True, "element_id": "", "value_str": ""})
    return {"effect_id": str(d["effect_id"]), "resource_id": str(d["resource_id"]), "nama": d["nama"],
            "adjust_params": ap, "apply_target_type": pj.get("apply_target_type", 2)}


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
        kit._apply_kfs(seg, "alpha", kf_alpha)
    script.add_segment(seg, track)
    return seg


def load_downbeats():
    d = json.loads(BEAT.read_text(encoding="utf-8"))
    times = [t / 1000.0 for t in d["time"]]
    vals = d.get("value") or []
    db = [t for t, v in zip(times, vals) if v == 1]
    assert len(db) >= 16, f"downbeat cuma {len(db)}"
    return db


def make_cover(out_path: Path):
    tmp = ROOT / "assets_bank" / "_wild_sheet" / "cover_bg.jpg"
    tmp.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-ss", "10.0", "-i",
                    str(BANK / "slot_14.mp4"), "-frames:v", "1",
                    "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920",
                    "-q:v", "2", str(tmp)], check=True)
    cv = Image.open(tmp).convert("RGB")
    ov = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    for y in range(1920):
        a = int(max(0.0, 0.62 - abs(y - 900) / 880.0) * 255)
        if a > 0:
            d.line([(0, y), (1080, y)], fill=(8, 10, 8, a))
    cv = Image.alpha_composite(cv.convert("RGBA"), ov).convert("RGB")
    dr = ImageDraw.Draw(cv)
    f0 = ImageFont.truetype(_find_ttf("Montserrat"), 30)
    dr.text((540, 690), "A  NATURE  ESCAPE", font=f0, fill=(238, 244, 232), anchor="mm",
            stroke_width=2, stroke_fill=(0, 0, 0))
    f1 = ImageFont.truetype(str(BLACKMANGO_TTF), 208)
    dr.text((540, 858), "WILD", font=f1, fill=(255, 255, 255), anchor="mm",
            stroke_width=6, stroke_fill=(0, 0, 0))
    f2 = ImageFont.truetype(str(BLACKMANGO_TTF), 118)
    dr.text((540, 1028), "& FREE", font=f2, fill=(255, 209, 115), anchor="mm",
            stroke_width=5, stroke_fill=(0, 0, 0))
    f3 = ImageFont.truetype(_find_ttf("Montserrat"), 26)
    dr.text((540, 1152), "FORESTS  ·  MOUNTAINS  ·  MEADOWS  ·  THE SEA", font=f3,
            fill=(238, 244, 232), anchor="mm", stroke_width=2, stroke_fill=(0, 0, 0))
    cv.save(out_path, quality=93)
    return out_path


def build():
    D = load_downbeats()
    # C[0]=0; C[1..15] = downbeat ke-2..16 (3,25 ... 44,23) -> 15 klip, 14 junction
    C = [0.0] + D[1:16]
    END = C[-1]
    assert abs(C[1] - 3.25) < 0.06 and abs(END - 44.23) < 0.06, (C[1], END)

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

    # ---------------- footage: 15 klip, 14 transisi di downbeat ----------------
    # (file, src_start)
    clips = [
        ("slot_00.mp4", 2.0), ("slot_01.mp4", 1.0), ("slot_02.mp4", 4.0), ("slot_03.mp4", 0.6),
        ("slot_04.mp4", 0.3), ("slot_05.mp4", 1.0), ("slot_06.mp4", 2.0), ("slot_07.mp4", 1.0),
        ("slot_08.mp4", 2.5), ("slot_09.mp4", 0.5), ("slot_10.mp4", 1.0), ("slot_11.mp4", 5.0),
        ("slot_12.mp4", 0.3), ("slot_13.mp4", 1.0), ("slot_14.mp4", 6.0),
    ]
    for i, (fn, src0) in enumerate(clips):
        dur = C[i + 1] - C[i]
        kfs = [(0, 1.04), (dur, 1.10 if i % 3 else 1.08)]
        kfx = [(0, 0.012 if i % 2 == 0 else -0.010), (dur, -0.012 if i % 2 == 0 else 0.010)]
        kfy = [(0, -0.010 if i % 2 == 0 else 0.012), (dur, 0.010 if i % 2 == 0 else -0.012)]
        add_clip_v(script, "main", BANK / fn, C[i], C[i + 1], src_start=src0,
                   kf_scale=kfs, kf_x=kfx, kf_y=kfy,
                   transition=(kit.T("叠化") if i > 0 else None),
                   transition_dur=(TRANS[i - 1][1] * SEC if i > 0 else None))

    # ---------------- overlay vignette + fade in/out ----------------
    shade = SHOW3 / "shade_soft.png"
    black = SHOW1 / "fade_black.png"
    add_img(script, "shade", shade, 0.0, END)
    add_img(script, "fade", black, 0.0, 0.55, kf_alpha=[(0, 1.0), (0.55, 0.0)])
    D2F = 1.0
    add_img(script, "fade", black, END - D2F, END, kf_alpha=[(0, 0.0), (0.06, 0.0), (D2F, 1.0)])

    # ---------------- teks (27 segmen, 8 track) ----------------
    def line(track, text, start, end, *, font, size, color, y, intro, outro="渐隐", intro_dur=0.45,
             outro_dur=0.30, spacing=0, line_spacing=0, shadow=kit.SOFT_SHADOW_WIDE, background=None):
        kw = dict(font_name=font, size=size, color=color, y=y, shadow=shadow, intro=intro,
                  intro_dur=int(round(intro_dur * SEC)), outro=outro, outro_dur=int(round(outro_dur * SEC)),
                  letter_spacing=spacing, line_spacing=line_spacing, background=background)
        return kit.add_text(script, track, text, start, end, **kw)

    F_SANS, F_BOLD = config.FONT_SANS, config.FONT_SANS_BOLD

    def kicker(track, text, start, end, y):
        return line(track, text, start, end, font=F_SANS, size=4.6, color=SAGE, y=y, intro="渐显",
                    intro_dur=0.35, spacing=4, shadow=kit.SOFT_SHADOW, background=kit.DARK_BG)

    def tend(k, pad=0.16):
        return round(C[k + 1] - pad, 3)

    # Babak 0 (0 -> 3,25) — road sun: label + hero 2 baris + sub
    line("t4", "a nature escape", 0.10, tend(0), font=F_SANS, size=5.0, color=CREAM, y=0.185,
         intro="渐显", intro_dur=0.50, spacing=6, shadow=kit.SOFT_SHADOW)
    line("t1", "WILD", 0.45, tend(0), font=F_BOLD, size=42, color=WHITE, y=0.09, intro="向上弹入",
         intro_dur=0.60)   # patch -> BlackMango_Black
    line("t2", "& FREE", 1.05, tend(0), font=F_BOLD, size=28, color=GOLD, y=-0.02, intro="放大",
         intro_dur=0.55)   # patch -> BlackMango_Black
    line("t3", "forests · mountains · meadows · the sea", 1.70, tend(0), font=F_SANS, size=3.6,
         color=WHITE, y=-0.115, intro="渐显", intro_dur=0.45, spacing=1, shadow=kit.SOFT_SHADOW)

    # Babak 1 — hutan (klip 1-3: leaves walk, pines, bamboo)
    kicker("t5", "01 · deep forest", 3.32, tend(1), 0.15)
    line("t1", "the forest keeps", 3.40, tend(1), font=F_BOLD, size=24, color=WHITE, y=0.06,
         intro="向上弹入", intro_dur=0.50)
    line("t2", "its own time.", 6.30, tend(2), font=F_SANS, size=17, color=SAGE, y=0.0,
         intro="放大", intro_dur=0.50)   # patch -> OldStandard
    line("t1", "breathe it all in.", 9.25, tend(3), font=F_BOLD, size=22, color=WHITE, y=0.0,
         intro="向上滑动", intro_dur=0.50)

    # Babak 2 — gunung & jalan (klip 4-5)
    kicker("t5", "02 · higher ground", 12.12, tend(4), 0.14)
    line("t1", "up where the air", 12.20, tend(4), font=F_BOLD, size=22, color=WHITE, y=0.06,
         intro="向上弹入", intro_dur=0.50)
    line("t2", "feels new.", 12.85, tend(4), font=F_SANS, size=17, color=GOLD, y=-0.045,
         intro="放大", intro_dur=0.50)
    line("t3", "go where the road goes.", 15.10, tend(5), font=F_SANS, size=15, color=CREAM, y=0.0,
         intro="渐显", intro_dur=0.45)

    # Babak 3 — padang (klip 6-8: meadow, poppies, wheat)
    kicker("t5", "03 · open fields", 17.98, tend(6), 0.15)
    line("t1", "stay a little", 18.05, tend(6), font=F_BOLD, size=25, color=WHITE, y=0.06,
         intro="向上弹入", intro_dur=0.50)
    line("t2", "longer in the green.", 18.70, tend(6), font=F_SANS, size=16, color=SAGE, y=-0.04,
         intro="放大", intro_dur=0.50)
    line("t1", "color everywhere.", 20.90, tend(7), font=F_BOLD, size=22, color=WHITE, y=0.0,
         intro="向上滑动", intro_dur=0.45)
    line("t3", "golden, even on\nordinary days.", 23.85, tend(8), font=F_SANS, size=15, color=CREAM,
         y=0.02, intro="渐显", intro_dur=0.45, line_spacing=6)

    # Babak 4 — laut (klip 9-12: waves, woman, feet, arms open)
    kicker("t5", "04 · salt & wind", 26.75, tend(9), 0.14)
    line("t1", "the sea doesn't", 26.82, tend(9), font=F_BOLD, size=24, color=WHITE, y=0.06,
         intro="向上弹入", intro_dur=0.45)
    line("t2", "hurry.", 27.45, tend(9), font=F_BOLD, size=30, color=SAGE, y=-0.05, intro="放大",
         intro_dur=0.50)
    line("t3", "neither should we.", 29.70, tend(10), font=F_SANS, size=16, color=CREAM, y=0.0,
         intro="渐显", intro_dur=0.45)
    line("t4", "bare feet, warm sand.", 32.65, tend(11), font=F_SANS, size=16, color=GOLD, y=0.0,
         intro="向上滑动", intro_dur=0.45)
    line("t1", "alive.", 35.60, tend(12), font=F_BOLD, size=42, color=GOLD, y=0.0, intro="放大",
         intro_dur=0.55)

    # Penutup — sunset (klip 13-14: river sunset, timelapse)
    line("t3", "take only memories.", 38.50, tend(13), font=F_SANS, size=16, color=CREAM, y=0.05,
         intro="渐显", intro_dur=0.50)
    line("t2", "stay wild.", 41.40, tend(14), font=F_BOLD, size=30, color=GOLD, y=0.10,
         intro="向上弹入", intro_dur=0.50)
    line("t1", "WILD & FREE", 41.75, tend(14), font=F_BOLD, size=22, color=WHITE, y=-0.01,
         intro="向上滑动", intro_dur=0.50)
    line("t4", "until the next trail.", 42.30, tend(14), font=F_SANS, size=14, color=SAGE, y=-0.10,
         intro="放大", intro_dur=0.50)

    # ---------------- efek, filter, musik ----------------
    script.add_effect(cc.VideoSceneEffectType.Betamax, trange_seconds(0, end=END), "fx1")               # Film_Frame full
    script.add_effect(cc.VideoSceneEffectType.Betamax, trange_seconds(C[6], end=C[9]), "fx2")          # Blossom Glow padang
    script.add_effect(cc.VideoSceneEffectType.Betamax, trange_seconds(C[12], end=END), "fx3")          # Prism Flare klimaks
    script.add_filter(cc.FilterType.冷蓝, trange_seconds(0, end=END), "grade", intensity=28)

    music = cc.AudioSegment(str(MUSIC), trange_seconds(0, duration=END), volume=1.0)
    music.add_fade("0.5s", "2.0s")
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
        try:
            r = row("efek_video", nama)
            mat.update({"name": r["nama_tampil"], "effect_id": r["effect_id"], "resource_id": r["resource_id"],
                        "adjust_params": adj_params(r["params"])})
        except KeyError:
            r = live_effect(nama)
            mat.update({"name": r["nama"], "effect_id": r["effect_id"], "resource_id": r["resource_id"],
                        "adjust_params": r["adjust_params"], "apply_target_type": r["apply_target_type"]})

    # ---- patch font: BlackMango_Black + OldStandardTT_Regular ----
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

    # ---- patch audio: musik -> musik library; SFX -> sound library ----
    def _norm(path):
        return os.path.normcase(os.path.normpath(str(path)))

    music_norm = _norm(MUSIC)
    sfx_paths = {_norm(s["path"]): s for s in sfx_plan}
    music_patched = sfx_patched = 0
    for m in content["materials"].get("audios", []):
        np = _norm(m.get("path") or "")
        if np == music_norm:
            m.update({"type": "music", "name": "Beautiful Wild Nature", "music_id": MUSIC_ID,
                      "resource_id": "", "effect_id": "", "category_name": "search_audio",
                      "category_id": "0", "app_id": 1775, "source_platform": 0,
                      "copyright_limit_type": "none"})
            music_patched += 1
        elif np in sfx_paths:
            sa = sfx_paths[np]
            m.update({"type": "sound", "name": sa["nama"], "effect_id": str(sa["asset"]["id"]),
                      "resource_id": "", "category_name": "heycan_search_sound", "category_id": "0",
                      "app_id": 1775, "music_id": "", "copyright_limit_type": "none"})
            sfx_patched += 1
    assert music_patched == 1, music_patched
    assert sfx_patched == len(sfx_plan), (sfx_patched, len(sfx_plan))

    p.write_text(json.dumps(content, ensure_ascii=False), encoding="utf-8")

    # ---- cover + meta + QA ----
    cover = make_cover(ROOT / "output" / "wild_nature_cover.jpg")
    shutil.copy2(cover, p.parent / "draft_cover.jpg")
    qa = qa_draft(p.parent, expect_music=True)
    meta = {
        "draft": NAME,
        "duration": round(END, 3),
        "theme": "nature escape: hutan -> gunung -> padang -> laut -> sunset (BEDA dari city/diary projects)",
        "music": f"Beautiful Wild Nature - Simon Armitage, CapCut library (music_id {MUSIC_ID}), "
                 "82.19 BPM, beat 0.73s, downbeat tiap ~2.93s mulai 0.32s",
        "timeline": [{"clip": clips[i][0], "start": round(C[i], 3), "end": round(C[i + 1], 3),
                      "src_in": clips[i][1]} for i in range(15)],
        "transitions": [{"nama": n, "durasi": d} for n, d in TRANS],
        "filter": {"nama": FILTER, "intensitas": 28},
        "effects": EFFECTS,
        "texts": len(content["materials"]["texts"]),
        "text_detail": {
            "patched_vectcut": sorted(FONT_PATCH),
            "fonts": ["BlackMango_Black", "OldStandardTT_Regular", "Montserrat"],
        },
        "sfx": [{"nama": s["nama"], "start": s["start"], "dur": s["dur"]} for s in sfx_plan],
        "cover": str(cover),
        "qa": qa,
    }
    (ROOT / "output" / "wild_nature_meta.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    print("draft saved & patched:", p)
    print("QA:", json.dumps(qa, ensure_ascii=False))
    print("cover:", cover)


if __name__ == "__main__":
    build()
