"""Bangun draft `AFTER HOURS` — film editorial malam kota (paling keren, full aset CapCut).

BEDA dari 4 project sebelumnya: tema neon-noir / fashion-editorial, bukan city diary / nature.
Teks staccato uppercase (bukan kalimat manis/alay): BebasNeue + Inter_Black + XanhMono,
animasi glitch/neon/chromatic + loop timecode.

Musik: "Dark Techno Driving Rhythm" — Delphine Hayes (CapCut library,
music_id 7705321283537340466, 169,7 dtk). Beat 133,3 BPM (0,45 dtk) terdeteksi via
onset-autocorrelation; DROP besar di 18,045 dtk -> video dimulai TEPAT di drop
(source_timerange music = 18,045 dtk) dengan downbeat tiap 1,80 dtk (1 bar) = 24 bar = 43,20 dtk.

Footage: `assets_bank/after_hours` (24 klip x 1 bar, dari folder 04 Kota/05 Lifestyle/
06 Mobil/08 Langit/10 Abstrak di `footage capcut/`): neon red fashion -> city/rain/crosswalk
-> driving/bokeh/fluid chrome -> back to night figure & editorial portrait.
- 23 transisi live CapCut, SEMUA beda (1 per junction).
- 7 efek video (Grain + Light_leak VectCut; Analog Fever, Neon Dot Sweep, Prism Flare,
  Tape Burn Sweep, RGB Aura Pulse live UI).
- 4 filter live CapCut (Scarlet Night, Duotone Break, Blue Light Glow, Mono Glitch).
- 30 segmen teks di 8 track + 9 SFX library + 6 flash overlay + vignette + fade.
- Motion: zoom punch, impact shake (8 frame decay), whip pan berpasangan, Ken Burns.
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
NAME = "AFTER HOURS"
BANK = ROOT / "assets_bank" / "after_hours"
SHOW1 = ROOT / "assets_bank" / "_showcase"
SHOW3 = ROOT / "assets_bank" / "_showcase3"
FXDIR = ROOT / "assets_bank" / "_night_sheet"
MUSIC_ID = "7705321283537340466"
MUSIC = ROOT / "assets_bank" / "_music" / f"capcut_dark_techno_driving_rhythm_{MUSIC_ID}.mp3"
MUSIC_OFFSET = 18.045  # drop + fase beat (133,3 BPM, bar 1,80 dtk)
BAR = 1.80
FPS = 30
END = BAR * 24  # 43,20 dtk

WHITE = (1.0, 1.0, 1.0)
CREAM = (0.92, 0.92, 0.95)
RED = (1.0, 0.18, 0.30)      # neon scarlet
CYAN = (0.32, 0.92, 1.0)     # electric cyan

# 23 transisi live CapCut, SEMUA beda (nama katalog_live, durasi dtk)
TRANS = [
    ("Digital Tear", 0.30),        # 1.8
    ("Dual Core Burst", 0.35),     # 3.6
    ("Zoom Strike", 0.30),         # 5.4
    ("Rave Rays", 0.40),           # 7.2  -> ACT II
    ("Atomic Charge", 0.30),       # 9.0
    ("Pixel Wipe", 0.35),          # 10.8
    ("Grid Build", 0.35),          # 12.6
    ("Framed Pump", 0.35),         # 14.4
    ("Photo Card Spin", 0.40),     # 16.2
    ("Spinner Transition", 0.35),  # 18.0
    ("Wide Stretch", 0.35),        # 19.8
    ("Retract Piecuts", 0.40),     # 21.6 -> ACT III
    ("Smear Sweep", 0.35),         # 23.4
    ("White Line Burst", 0.40),    # 25.2
    ("Dot Blur Wipe", 0.40),       # 27.0
    ("Clockwipe Warp", 0.40),      # 28.8
    ("Ripped Wipe", 0.35),         # 30.6
    ("Photo Frame Fan", 0.40),     # 32.4
    ("Textured Light", 0.40),      # 34.2 -> ACT IV
    ("Left", 0.25),                # 36.0
    ("Bokeh Burn", 0.40),          # 37.8
    ("Grainy Dissolve", 0.45),     # 39.6
    ("Corner Wipe", 0.35),         # 41.4
]

# efek video: (nama, start, end, sumber: 'vectcut' atau 'live')
EFFECTS = [
    ("Grain", 0.0, END, "vectcut"),
    ("Analog Fever", 0.0, 7.20, "live"),
    ("Neon Dot Sweep", 7.20, 14.40, "live"),
    ("Prism Flare", 14.40, 21.60, "live"),
    ("Tape Burn Sweep", 21.60, 25.20, "live"),
    ("RGB Aura Pulse", 28.80, 34.20, "live"),
    ("Light_leak", 39.60, END, "vectcut"),
]

# filter live CapCut: (nama, start, end, intensitas)
FILTERS = [
    ("Scarlet Night", 0.0, 14.40, 28),
    ("Duotone Break", 14.40, 28.80, 26),
    ("Blue Light Glow", 28.80, 36.00, 30),
    ("Mono Glitch", 28.80, 30.60, 35),
]

SFX = [
    # nama katalog_live, start, volume, durasi maksimum
    ("Bass impact(1171693)", 0.00, 0.60, 1.60),
    ("Camera shutter sound (analog)(808890)", 1.80, 0.45, 0.80),
    ("swish_whoosh (large)(794558)", 7.18, 0.50, 0.80),
    ("Glitch noise(1115580)", 14.38, 0.35, 1.20),
    ("Transition I7", 21.58, 0.50, 1.00),
    ("Click! finger snapping6(1024817)", 25.20, 0.40, 0.80),
    ("Sundon: Impact sound", 28.78, 0.45, 1.50),
    ("Sparkle (for expressing the beauty of sparkling)(104410)", 37.80, 0.35, 2.00),
    ("Whoosh movie 6(1503715)", 39.60, 0.40, 1.20),
]

# (waktu, warna, peak alpha) — flash frame di downbeat kunci
FLASHES = [
    (0.00, "red", 0.55), (7.20, "red", 0.70), (14.40, "white", 0.45),
    (21.60, "cyan", 0.70), (28.80, "red", 0.65), (34.20, "cyan", 0.50),
    (36.00, "white", 0.45),
]

FONT_PATCH = {
    "AFTER": "BebasNeue", "HOURS": "BebasNeue", "ALL LIGHTS ON.": "BebasNeue",
    "MOVE.": "BebasNeue", "NO CURFEW.": "BebasNeue", "RED LIGHT.": "BebasNeue",
    "NO PLANS.": "BebasNeue", "STILL AWAKE.": "BebasNeue", "OFF GRID.": "BebasNeue",
    "NO DESTINATION.": "BebasNeue", "NO BRAKES.": "BebasNeue", "ALL NIGHT.": "BebasNeue",
    "NO EXIT.": "BebasNeue", "LIGHTS OUT.": "BebasNeue", "AFTER HOURS": "BebasNeue",
    "NO SIGNAL.": "Inter_Black", "WET CONCRETE.": "Inter_Black",
    "KEEP MOVING.": "Inter_Black", "SIGNAL LOST.": "Inter_Black",
    "END OF LINE.": "Inter_Black",
    "N° 01 // 02:14 AM": "XanhMono", "CITY EDITION · NIGHT": "XanhMono",
    "02:14": "XanhMono", "THROUGH THE NOISE.": "XanhMono", "02:47": "XanhMono",
    "JUST MOTION.": "XanhMono", "03:09": "XanhMono", "03:22": "XanhMono",
    "03:41 // LIVE": "XanhMono", "N° 01 // CITY EDITION": "XanhMono", "02:14 AM": "XanhMono",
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


def font_resource(nama_enum):
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    r = con.execute("SELECT resource_id FROM aset WHERE kategori='font' AND nama_enum=? AND status_uji='jalan' "
                    "LIMIT 1", (nama_enum,)).fetchone()
    if r is None:
        r = con.execute("SELECT resource_id FROM katalog_live WHERE kategori='font' AND nama=?",
                        (nama_enum,)).fetchone()
    con.close()
    if r is None:
        raise KeyError(f"font/{nama_enum}")
    return str(r["resource_id"])


def live_effect(nama):
    r = live_row("efek_video", nama)
    pj = json.loads(r.get("params") or "{}")
    ap = []
    for p in pj.get("adjust_params", []):
        ap.append({"name": p.get("name"), "value": p.get("value", p.get("default", 1.0)),
                   "default_value": p.get("default", p.get("default_value", 1.0)),
                   "left_value": p.get("left", p.get("left_value", 0.0)),
                   "right_value": p.get("right", p.get("right_value", 0.0)),
                   "is_linked": True, "element_id": "", "value_str": ""})
    return {"effect_id": str(r["id"]), "resource_id": str(r.get("resource_id") or r["id"]),
            "nama": nama, "adjust_params": ap, "apply_target_type": pj.get("apply_target_type", 2)}


def adj_params(params):
    return [{"default_value": p["nilai_default"], "max_value": p["nilai_max"], "min_value": p["nilai_min"],
             "name": p["nama"], "parameterIndex": i, "portIndex": 0, "value": p["nilai_default"]}
            for i, p in enumerate(params)]


def add_clip_v(script, track, path, start, end, *, src_start=0.0, kf_scale=None, kf_x=None, kf_y=None,
               transition=None, transition_dur=None):
    dur = end - start
    seg = cc.VideoSegment(cc.VideoMaterial(str(path)), trange_seconds(start, end=end),
                          source_timerange=trange_seconds(src_start, duration=dur), volume=0.0)
    if kf_scale:
        kit._apply_kfs(seg, "uniform_scale", [(qsec(t, dur), v) for t, v in kf_scale])
    if kf_x:
        kit._apply_kfs(seg, "position_x", [(qsec(t, dur), v) for t, v in kf_x])
    if kf_y:
        kit._apply_kfs(seg, "position_y", [(qsec(t, dur), v) for t, v in kf_y])
    if transition is not None:
        seg.add_transition(transition, duration=transition_dur)
    script.add_segment(seg, track)
    return seg


def add_img(script, track, path, start, end, *, kf_alpha=None):
    seg = cc.VideoSegment(cc.VideoMaterial(str(path)), trange_seconds(start, end=end))
    if kf_alpha:
        kit._apply_kfs(seg, "alpha", kf_alpha)
    script.add_segment(seg, track)
    return seg


def make_flash_pngs():
    FXDIR.mkdir(parents=True, exist_ok=True)
    out = {}
    for nm, rgb in [("red", (255, 40, 76)), ("cyan", (70, 235, 255)), ("white", (255, 255, 255))]:
        p = FXDIR / f"flash_{nm}.png"
        Image.new("RGB", (1080, 1920), rgb).save(p)
        out[nm] = p
    return out


def make_cover(out_path: Path):
    tmp = FXDIR / "cover_bg.jpg"
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-ss", "1.5",
                    "-i", str(BANK / "slot_00.mp4"), "-frames:v", "1",
                    "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920",
                    "-q:v", "2", str(tmp)], check=True)
    cv = Image.open(tmp).convert("RGB")
    ov = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    for y in range(1920):
        a = int(max(0.0, 0.66 - abs(y - 920) / 860.0) * 255)
        if a > 0:
            d.line([(0, y), (1080, y)], fill=(4, 4, 8, a))
    cv = Image.alpha_composite(cv.convert("RGBA"), ov).convert("RGB")
    dr = ImageDraw.Draw(cv)
    # pakai TTF dari cache CapCut (BebasNeue + Inter-Black)
    cache = Path(os.environ["LOCALAPPDATA"]) / "CapCut/User Data/Cache/effect"
    fb = sorted(cache.rglob("BebasNeue-Regular.ttf"))[0]
    fi = sorted(cache.rglob("Inter-Black.ttf"))[0]
    f0 = ImageFont.truetype(str(fi), 28)
    dr.text((540, 690), "N° 01  //  CITY EDITION", font=f0, fill=(255, 58, 88), anchor="mm")
    f1 = ImageFont.truetype(str(fb), 250)
    dr.text((540, 880), "AFTER", font=f1, fill=(255, 255, 255), anchor="mm",
            stroke_width=3, stroke_fill=(0, 0, 0))
    dr.text((540, 1120), "HOURS", font=f1, fill=(255, 46, 77), anchor="mm",
            stroke_width=3, stroke_fill=(0, 0, 0))
    dr.line([(180, 1250), (900, 1250)], fill=(70, 235, 255), width=3)
    f2 = ImageFont.truetype(str(fi), 25)
    dr.text((540, 1300), "02:14 AM  ·  ALL LIGHTS ON", font=f2, fill=(225, 240, 245), anchor="mm")
    cv.save(out_path, quality=94)
    return out_path


def build():
    C = [round(i * BAR, 3) for i in range(25)]
    assert abs(END - 43.20) < 0.001
    assert len(TRANS) == 23

    script = kit.create_draft(NAME)
    kit.add_track(script, cc.TrackType.video, "main", 0)
    kit.add_track(script, cc.TrackType.video, "shade", 1)
    kit.add_track(script, cc.TrackType.video, "fade", 2)
    kit.add_track(script, cc.TrackType.video, "flash", 3)
    for i in range(1, 9):
        kit.add_track(script, cc.TrackType.text, f"t{i}", i)
    for i in range(1, 8):
        kit.add_track(script, cc.TrackType.effect, f"fx{i}", i - 1)
    for i in range(1, 5):
        kit.add_track(script, cc.TrackType.filter, f"grade{i}", i - 1)
    kit.add_track(script, cc.TrackType.audio, "music", 0)
    for i in range(1, 10):
        kit.add_track(script, cc.TrackType.audio, f"sfx{i}", i)

    # ---------------- 24 klip, motion variety ----------------
    src_ins = [1.5, 1.0, 2.0, 3.0, 2.0, 1.5, 3.0, 1.0, 1.0, 2.0, 2.0, 2.0,
               3.0, 2.0, 2.0, 4.0, 2.0, 3.0, 3.0, 8.0, 2.0, 5.0, 7.0, 3.0]
    whip_out = {3, 11}   # outgoing whip pan
    whip_in = {4, 12}    # incoming whip pan
    shake = {7, 15}      # impact shake 8 frame
    punch = {0, 19}      # zoom punch
    for i, src0 in enumerate(src_ins):
        kfs = [(0, 1.04), (BAR, 1.09)]
        kfx = [(0, 0.010 if i % 2 == 0 else -0.010), (BAR, -0.010 if i % 2 == 0 else 0.010)]
        kfy = None
        if i in punch:
            kfs = [(0, 1.02), (0.40, 1.24), (BAR, 1.26)]
        elif i in whip_out:
            kfs = [(0, 1.05), (BAR - 0.20, 1.14), (BAR, 1.25)]
            kfx = [(0, 0.0), (BAR - 0.20, -0.02), (BAR, -0.24)]
        elif i in whip_in:
            kfs = [(0, 1.25), (0.20, 1.12), (BAR, 1.08)]
            kfx = [(0, 0.24), (0.20, 0.02), (BAR, 0.0)]
        elif i in shake:
            kfs = [(0, 1.12), (BAR, 1.06)]
            kfx = [(0, 0.030), (0.034, -0.024), (0.068, 0.018), (0.101, -0.012),
                   (0.135, 0.007), (0.168, 0.0), (BAR, 0.0)]
            kfy = [(0, -0.020), (0.034, 0.016), (0.068, -0.011), (0.101, 0.007),
                   (0.135, -0.004), (0.168, 0.0), (BAR, 0.0)]
        elif i % 3 == 0:
            kfy = [(0, -0.010), (BAR, 0.010)]
        add_clip_v(script, "main", BANK / f"slot_{i:02d}.mp4", C[i], C[i + 1],
                   src_start=src0, kf_scale=kfs, kf_x=kfx, kf_y=kfy,
                   transition=(kit.T("叠化") if i > 0 else None),
                   transition_dur=(TRANS[i - 1][1] * SEC if i > 0 else None))

    # ---------------- overlay: vignette, flash, fade ----------------
    add_img(script, "shade", SHOW3 / "shade_soft.png", 0.0, END)
    black = SHOW1 / "fade_black.png"
    add_img(script, "fade", black, 0.0, 0.30, kf_alpha=[(0, 0.85), (0.30, 0.0)])
    D2F = 1.00
    add_img(script, "fade", black, END - D2F, END, kf_alpha=[(0, 0.0), (0.06, 0.0), (D2F, 1.0)])
    flashes = make_flash_pngs()
    for st, nm, peak in FLASHES:
        dur = 0.34
        add_img(script, "flash", flashes[nm], st, st + dur,
                kf_alpha=[(0, 0.0), (0.033, peak), (0.100, round(peak * 0.55, 3)), (dur, 0.0)])

    # ---------------- teks: editorial staccato ----------------
    def line(track, text, start, end, *, font, size, color, y, intro, outro="信号失真",
             intro_dur=0.30, outro_dur=0.18, spacing=0, loop=None, shadow=kit.SOFT_SHADOW_WIDE):
        return kit.add_text(script, track, text, start, end, font_name=font, size=size, color=color,
                            y=y, shadow=shadow, intro=intro, intro_dur=int(round(intro_dur * SEC)),
                            outro=outro, outro_dur=int(round(outro_dur * SEC)),
                            letter_spacing=spacing, loop=loop)

    F_MONO = config.FONT_SANS

    def tend(k, pad=0.12):
        return round(C[k + 1] - pad, 3)

    # ACT I — neon red / opening
    line("t4", "N° 01 // 02:14 AM", 0.10, tend(0), font=F_MONO, size=3.8, color=RED, y=0.21,
         intro="故障打字机", intro_dur=0.40, spacing=5, outro="渐隐")
    line("t1", "AFTER", 0.05, tend(0), font=config.FONT_SANS_BOLD, size=42, color=WHITE, y=0.09,
         intro="故障闪动", intro_dur=0.35)
    line("t2", "HOURS", 0.30, tend(0), font=config.FONT_SANS_BOLD, size=42, color=RED, y=-0.02,
         intro="色差拖尾", intro_dur=0.40)
    line("t3", "CITY EDITION · NIGHT", 0.75, tend(0), font=F_MONO, size=2.9, color=CREAM, y=-0.12,
         intro="渐显", intro_dur=0.25, spacing=4, outro="渐隐")
    # bar 1 sengaja bersih (visual saja)
    line("t1", "NO SIGNAL.", 3.70, tend(2), font=F_MONO, size=12, color=WHITE, y=0.04,
         intro="冲屏位移", intro_dur=0.30)
    line("t2", "02:14", 3.75, tend(2), font=F_MONO, size=4.2, color=RED, y=0.14,
         intro="闪烁_II", intro_dur=0.25, outro="渐隐", loop="故障抖动")
    line("t1", "ALL LIGHTS ON.", 5.50, tend(3), font=config.FONT_SANS_BOLD, size=24, color=WHITE, y=0.0,
         intro="霓虹流动", intro_dur=0.40, outro="渐隐")

    # ACT II — city after dark
    line("t1", "MOVE.", 7.30, tend(4), font=config.FONT_SANS_BOLD, size=38, color=WHITE, y=0.06,
         intro="放大震动", intro_dur=0.30)
    line("t2", "THROUGH THE NOISE.", 7.45, tend(4), font=F_MONO, size=3.8, color=CYAN, y=-0.05,
         intro="故障打字机", intro_dur=0.35, spacing=3, outro="渐隐")
    line("t1", "WET CONCRETE.", 9.10, tend(5), font=F_MONO, size=12, color=WHITE, y=0.0,
         intro="向上弹入", intro_dur=0.30, outro="渐隐")
    line("t1", "NO CURFEW.", 10.90, tend(6), font=config.FONT_SANS_BOLD, size=30, color=RED, y=0.02,
         intro="故障闪动", intro_dur=0.30)
    line("t2", "02:47", 10.95, tend(6), font=F_MONO, size=4.0, color=WHITE, y=0.14,
         intro="闪烁_II", intro_dur=0.25, outro="渐隐", loop="故障抖动")
    line("t1", "RED LIGHT.", 12.70, tend(7), font=config.FONT_SANS_BOLD, size=34, color=RED, y=0.0,
         intro="电光", intro_dur=0.30)
    line("t1", "KEEP MOVING.", 14.50, tend(8), font=F_MONO, size=13, color=WHITE, y=0.0,
         intro="向上弹入", intro_dur=0.30)
    line("t1", "NO PLANS.", 16.30, tend(9), font=config.FONT_SANS_BOLD, size=32, color=WHITE, y=0.05,
         intro="霓虹流动", intro_dur=0.35, outro="渐隐")
    line("t2", "JUST MOTION.", 16.45, tend(9), font=F_MONO, size=3.8, color=CYAN, y=-0.05,
         intro="渐显", intro_dur=0.25, spacing=3, outro="渐隐")
    line("t1", "STILL AWAKE.", 18.10, tend(10), font=config.FONT_SANS_BOLD, size=30, color=WHITE, y=0.0,
         intro="放大震动", intro_dur=0.30)
    line("t1", "03:09", 19.90, tend(11), font=F_MONO, size=18, color=CYAN, y=0.0,
         intro="故障打字机", intro_dur=0.35, loop="字符闪烁")

    # ACT III — off grid / abstract light
    line("t1", "OFF GRID.", 21.70, tend(12), font=config.FONT_SANS_BOLD, size=38, color=WHITE, y=0.0,
         intro="冲屏位移", intro_dur=0.30)
    line("t1", "SIGNAL LOST.", 23.50, tend(13), font=F_MONO, size=12, color=CYAN, y=0.04,
         intro="故障打字机", intro_dur=0.35, outro="渐隐")
    line("t2", "03:22", 23.55, tend(13), font=F_MONO, size=4.0, color=RED, y=0.14,
         intro="闪烁_II", intro_dur=0.25, outro="渐隐", loop="故障抖动")
    line("t1", "NO DESTINATION.", 25.30, tend(14), font=config.FONT_SANS_BOLD, size=26, color=WHITE, y=0.0,
         intro="向上弹入", intro_dur=0.30, outro="渐隐")
    line("t1", "NO BRAKES.", 27.10, tend(15), font=config.FONT_SANS_BOLD, size=32, color=RED, y=0.0,
         intro="色差拖尾", intro_dur=0.30)
    line("t1", "ALL NIGHT.", 28.90, tend(16), font=config.FONT_SANS_BOLD, size=34, color=WHITE, y=0.0,
         intro="放大震动", intro_dur=0.30, outro="故障")
    line("t1", "03:41 // LIVE", 30.70, tend(17), font=F_MONO, size=4.6, color=CYAN, y=0.0,
         intro="故障打字机", intro_dur=0.35, outro="渐隐", loop="字符闪烁")
    line("t1", "NO EXIT.", 32.50, tend(18), font=config.FONT_SANS_BOLD, size=34, color=WHITE, y=0.0,
         intro="电光", intro_dur=0.30)

    # ACT IV — closing
    line("t1", "END OF LINE.", 34.30, tend(19), font=F_MONO, size=12, color=WHITE, y=0.0,
         intro="向上滑动", intro_dur=0.30, outro="渐隐")
    line("t1", "LIGHTS OUT.", 36.10, tend(20), font=config.FONT_SANS_BOLD, size=32, color=RED, y=0.0,
         intro="霓虹灯闪烁", intro_dur=0.35)
    line("t1", "AFTER HOURS", 37.90, tend(21), font=config.FONT_SANS_BOLD, size=30, color=WHITE, y=0.07,
         intro="向上弹入", intro_dur=0.35, outro="渐隐")
    line("t2", "N° 01 // CITY EDITION", 38.00, tend(21), font=F_MONO, size=3.8, color=RED, y=-0.04,
         intro="故障打字机", intro_dur=0.35, spacing=4, outro="渐隐")
    line("t1", "02:14 AM", 39.70, tend(22), font=F_MONO, size=12, color=CREAM, y=0.0,
         intro="闪烁_II", intro_dur=0.30, outro="渐隐")

    # ---------------- efek video ----------------
    for i, (nm, st, en, src) in enumerate(EFFECTS):
        script.add_effect(cc.VideoSceneEffectType.Betamax, trange_seconds(st, end=en), f"fx{i + 1}")

    # ---------------- filter ----------------
    for i, (nm, st, en, inten) in enumerate(FILTERS):
        script.add_filter(cc.FilterType.冷蓝, trange_seconds(st, end=en), f"grade{i + 1}", intensity=inten)

    # ---------------- musik: mulai tepat di DROP (18,045 dtk) ----------------
    music = cc.AudioSegment(str(MUSIC), trange_seconds(0, duration=END),
                            source_timerange=trange_seconds(MUSIC_OFFSET, duration=END), volume=1.0)
    music.add_fade("0.10s", "1.00s")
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
        script.add_segment(cc.AudioSegment(path, trange_seconds(st, duration=round(d, 2)), volume=vol),
                           f"sfx{i + 1}")
        sfx_plan.append({"asset": a, "path": path, "start": st, "dur": round(d, 2), "nama": nama})

    script.save()
    p = Path(script.save_path)
    content = json.loads(p.read_text(encoding="utf-8"))

    # ---- patch transisi ----
    trans = content["materials"]["transitions"]
    assert len(trans) == len(TRANS), len(trans)
    for mat, (nama, dur) in zip(trans, TRANS):
        r = live_row("transisi", nama)
        mat.update({"name": nama, "effect_id": r["id"], "resource_id": r["id"],
                    "is_overlap": True, "duration": int(round(dur * 1_000_000))})

    # ---- patch filter ----
    f_mats = [m for m in content["materials"].get("effects", []) if m.get("type") == "filter"]
    assert len(f_mats) == len(FILTERS), len(f_mats)
    for mat, (nama, st, en, inten) in zip(f_mats, FILTERS):
        fr = live_row("filter", nama)
        mat.update({"name": nama, "effect_id": fr["id"], "resource_id": fr["id"]})

    # ---- patch efek video ----
    effs = [m for m in content["materials"]["video_effects"] if m.get("type") == "video_effect"]
    assert len(effs) == len(EFFECTS), len(effs)
    for mat, (nama, st, en, src) in zip(effs, EFFECTS):
        if src == "vectcut":
            r = row("efek_video", nama)
            mat.update({"name": r["nama_tampil"], "effect_id": r["effect_id"],
                        "resource_id": r["resource_id"], "adjust_params": adj_params(r["params"])})
        else:
            r = live_effect(nama)
            mat.update({"name": r["nama"], "effect_id": r["effect_id"], "resource_id": r["resource_id"],
                        "adjust_params": r["adjust_params"], "apply_target_type": r["apply_target_type"]})

    # ---- patch font ----
    font_rows = {}
    hit = 0
    for t in content["materials"]["texts"]:
        c = json.loads(t["content"])
        txt = c.get("text", "")
        fname = FONT_PATCH.get(txt)
        if fname:
            if fname not in font_rows:
                font_rows[fname] = font_resource(fname)
            c["styles"][0]["font"] = {"id": font_rows[fname], "path": "D:"}
            t["content"] = json.dumps(c, ensure_ascii=False)
            hit += 1
    assert hit == len(FONT_PATCH), (hit, len(FONT_PATCH))

    # ---- patch audio: musik library + SFX sound ----
    def _norm(path):
        return os.path.normcase(os.path.normpath(str(path)))

    music_norm = _norm(MUSIC)
    sfx_paths = {_norm(s["path"]): s for s in sfx_plan}
    music_patched = sfx_patched = 0
    for m in content["materials"].get("audios", []):
        np = _norm(m.get("path") or "")
        if np == music_norm:
            m.update({"type": "music", "name": "Dark Techno Driving Rhythm", "music_id": MUSIC_ID,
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
    cover = make_cover(ROOT / "output" / "after_hours_cover.jpg")
    shutil.copy2(cover, p.parent / "draft_cover.jpg")
    qa = qa_draft(p.parent, expect_music=True)
    meta = {
        "draft": NAME,
        "duration": round(END, 3),
        "theme": "neon-noir / fashion editorial malam kota (BEDA dari city diary, year-end diary & nature escape)",
        "music": f"Dark Techno Driving Rhythm - Delphine Hayes, CapCut library (music_id {MUSIC_ID}), "
                 f"133,3 BPM / bar 1,80 dtk; video dimulai tepat di DROP 18,045 dtk (onset-derived beat grid)",
        "timeline": [{"clip": f"slot_{i:02d}.mp4", "start": C[i], "end": C[i + 1], "src_in": src_ins[i]}
                     for i in range(24)],
        "transitions": [{"nama": n, "durasi": d} for n, d in TRANS],
        "filters": [{"nama": n, "start": st, "end": en, "intensitas": it} for n, st, en, it in FILTERS],
        "effects": [{"nama": n, "start": st, "end": en, "sumber": src} for n, st, en, src in EFFECTS],
        "flashes": [{"waktu": st, "warna": nm, "peak": pk} for st, nm, pk in FLASHES],
        "motion": {"zoom_punch": sorted(punch), "impact_shake": sorted(shake),
                   "whip_pan_out": sorted(whip_out), "whip_pan_in": sorted(whip_in)},
        "texts": len(content["materials"]["texts"]),
        "text_detail": {"fonts": ["BebasNeue", "Inter_Black", "XanhMono"],
                        "animations": ["故障闪动","色差拖尾","霓虹流动","放大震动","冲屏位移","电光",
                                       "故障打字机","字符闪烁","霓虹灯闪烁","信号失真","故障",
                                       "loop: 故障抖动 / 字符闪烁"]},
        "sfx": [{"nama": s["nama"], "start": s["start"], "dur": s["dur"]} for s in sfx_plan],
        "cover": str(cover),
        "qa": qa,
    }
    (ROOT / "output" / "after_hours_meta.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    print("draft saved & patched:", p)
    print("QA:", json.dumps(qa, ensure_ascii=False))
    print("cover:", cover)


if __name__ == "__main__":
    build()
