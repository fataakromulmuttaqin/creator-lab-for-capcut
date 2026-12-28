"""Bangun draft showcase 2 `ND-G Travel Dump 2026 (SHOWCASE 2)` — Travel Dump Grid + variasi editing lain.

Pola 'Travel Dump Grid' (bedah video 27 Des 2026) + teknik berbeda dari showcase 1:
- Babak 1 (0-6,96 dtk): latar hitam + judul "TRAVEL" (Anton) / "DUMP" (Montserrat, letter-spacing lebar);
  14 ubin foto grid 3 kolom muncul satu per satu di beat, lalu band foto lebar menutup area judul.
- Babak 2 (6,96-24,43 dtk): 20 foto full-screen berurutan di beat (ritme bar 2-2 / 2-2 / 2-1-1 ...),
  tanpa caption; variasi teknik:
  * Ken Burns tipis semua foto
  * Impact shake (decaying position keyframes) di downbeat b20 (foto arsitektur sunset)
  * Zoom punch (scale 1,0 -> 1,28) di 1-beat photo
  * Whip pan berpasangan (outgoing slide kiri -> incoming dari kanan + Woosh transition) di b28
  * Light leak effect VectCut accent di whip-pan
  * Film Frame effect VectCut full + filter pyCapCut 温柔 15%
  * Closing text: "until next time" (Pacifico) + "SEE YOU ON THE ROAD" di 2 beat terakhir
  * Fade-out via overlay hitam (alpha keyframe)
- Musik: library CapCut "Happy Daily Vlog Traveling Folk Indie Acoustic Inspiring — ActualVibe"
  (music_id 7377879412664240140, 109,09 BPM, beat 0,55 dtk, downbeat b0=0,41 tiap 4 beat).
"""
import json
import sqlite3
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

import pycapcut as cc  # noqa: E402
from pycapcut import ClipSettings, KeyframeProperty, SEC, trange_seconds  # noqa: E402
from factory import config, kit  # noqa: E402

DB = ROOT / "skill-pack" / "capcut-pro-editor" / "assets" / "capcut-aset-database" / "aset.db"
NAME = "ND-G Travel Dump 2026 (SHOWCASE 2)"
BANK = ROOT / "assets_bank" / "nd_daily_vlog_city"
SHOW = ROOT / "assets_bank" / "_showcase2"
SHOW1 = ROOT / "assets_bank" / "_showcase"
MUSIC = ROOT / "assets_bank" / "_music" / "capcut_travel_folk_7377879412664240140.mp3"
BEAT = ROOT / "assets_bank" / "_music" / "capcut_travel_folk_7377879412664240140.beat"
CREAM = (0.95, 0.93, 0.88)
FPS = 30


def _us(sec: float) -> int:
    return int(round(sec * SEC))


def qsec(t: float, dur: float) -> float:
    fr = int(round(t * FPS))
    maxfr = max(0, int(round(dur * FPS)) - 1)
    fr = max(0, min(fr, maxfr))
    return fr / FPS


def qkf(points, dur):
    return [(qsec(t, dur), v) for t, v in points] if points else points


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


def adj_params(params):
    return [{"default_value": p["nilai_default"], "max_value": p["nilai_max"], "min_value": p["nilai_min"],
             "name": p["nama"], "parameterIndex": i, "portIndex": 0, "value": p["nilai_default"]}
            for i, p in enumerate(params)]


def load_beats():
    d = json.loads(BEAT.read_text(encoding="utf-8"))
    return [t / 1000.0 for t in d["time"]]


# ------------------------------------------------------------------ assets ----
POOL = [
    (1, 2.0), (5, 2.0), (8, 8.0), (6, 6.0), (3, 1.5), (7, 2.5), (4, 1.5), (2, 2.5), (0, 1.5),
    (1, 5.0), (5, 5.5), (8, 18.0), (6, 14.0), (3, 4.5), (7, 6.0), (4, 3.5), (2, 6.5), (0, 4.5),
    (1, 8.5), (5, 9.0), (8, 30.0), (6, 24.0), (3, 7.5), (7, 12.0), (2, 11.0), (0, 8.5), (8, 38.0),
]

XS = [25, 375, 725]
YS = [105, 450, 795, 1140, 1485]
TILE = 330
CELL_ORDER = [(0, 0), (0, 2), (1, 1), (4, 0), (4, 2), (3, 1), (0, 1), (2, 0), (2, 2), (1, 0), (1, 2), (4, 1), (3, 0), (3, 2)]


def gen_assets(beats):
    SHOW.mkdir(parents=True, exist_ok=True)
    photos = []
    for i, (ci, t) in enumerate(POOL):
        out = SHOW / f"photo_{i:02d}.jpg"
        if not out.is_file():
            subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-ss", f"{t}", "-i",
                            str(BANK / f"slot_{ci:02d}.mp4"), "-frames:v", "1",
                            "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920",
                            "-q:v", "2", str(out)], check=True)
        photos.append(out)

    # tile PNG bertahap (RGBA 1080x1920): tile_seq_k = kumulatif tile 0..k (1 track, non-overlap)
    def draw_tile(canvas, k):
        r, c = CELL_ORDER[k]
        ph = Image.open(photos[k]).convert("RGB")
        b = 5
        inner = TILE - 2 * b
        top = (1920 - 1080) // 2
        crop = ph.crop((0, top, 1080, top + 1080)).resize((inner, inner), Image.LANCZOS)
        d = ImageDraw.Draw(canvas)
        d.rectangle([XS[c], YS[r], XS[c] + TILE - 1, YS[r] + TILE - 1], fill=(242, 236, 221, 255))
        canvas.paste(crop, (XS[c] + b, YS[r] + b))

    canvas = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    for k in range(len(CELL_ORDER)):
        draw_tile(canvas, k)
        canvas.save(SHOW / f"tile_seq_{k:02d}.png")

    # band lebar (RGBA) menutup baris tengah (x 25..1055, y 795..1125) dgn foto ke-14
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    ph = Image.open(photos[14]).convert("RGB")
    bw, bh = 1030, 330
    band = ph.crop((0, 700, 1080, 700 + int(1080 * bh / bw))).resize((bw, bh), Image.LANCZOS)
    im.paste(band, (25, 795))
    im.save(SHOW / "band.png")
    return photos


# ------------------------------------------------------------------ build -----
def add_photo(script, track, photo_path, start, end, *, kf_scale=None, kf_x=None, kf_y=None, scale=1.0,
              transition=None, transition_dur=None):
    dur = end - start
    clip = ClipSettings(scale_x=scale, scale_y=scale)
    seg = cc.VideoSegment(cc.VideoMaterial(str(photo_path)), trange_seconds(start, end=end), volume=0.0,
                          clip_settings=clip)
    kit._apply_kfs(seg, "uniform_scale", qkf(kf_scale, dur))
    kit._apply_kfs(seg, "position_x", qkf(kf_x, dur))
    kit._apply_kfs(seg, "position_y", qkf(kf_y, dur))
    if transition is not None:
        seg.add_transition(transition, duration=transition_dur)
    script.add_segment(seg, track)
    return seg


def add_img(script, track, img_path, start, end, *, kf_alpha=None):
    dur = end - start
    seg = cc.VideoSegment(cc.VideoMaterial(str(img_path)), trange_seconds(start, end=end))
    kit._apply_kfs(seg, "alpha", qkf(kf_alpha, dur))
    script.add_segment(seg, track)
    return seg


def build():
    beats = load_beats()
    photos = gen_assets(beats)
    GRID_END = beats[12]      # 6.96
    END = beats[44]           # 24.43
    D_TITLE = GRID_END

    script = kit.create_draft(NAME)
    kit.add_track(script, cc.TrackType.video, "main", 0)
    kit.add_track(script, cc.TrackType.video, "tiles", 1)
    kit.add_track(script, cc.TrackType.video, "band", 2)
    kit.add_track(script, cc.TrackType.video, "fade", 3)
    for i, t in enumerate(("t_travel", "t_dump", "t_close1", "t_close2"), start=1):
        kit.add_track(script, cc.TrackType.text, t, i)
    kit.add_track(script, cc.TrackType.effect, "fx1", 0)
    kit.add_track(script, cc.TrackType.effect, "fx2", 1)
    kit.add_track(script, cc.TrackType.filter, "grade", 0)
    kit.add_track(script, cc.TrackType.audio, "music", 0)

    # ---------------- BABAK 1: latar hitam + judul + grid tiles ----------------
    black = SHOW1 / "fade_black.png"
    add_img(script, "main", black, 0.0, GRID_END)

    kit.add_text(script, "t_travel", "TRAVEL", 0.0, D_TITLE, font_name=config.FONT_TITLE_SANS, size=30,
                 color=kit.WHITE, y=0.045, shadow=kit.SOFT_SHADOW_WIDE, intro="渐显", outro="渐隐",
                 intro_dur=0.2 * SEC, outro_dur=0.22 * SEC)
    kit.add_text(script, "t_dump", "DUMP", 0.0, D_TITLE, font_name=config.FONT_SANS, size=11,
                 color=kit.WHITE, y=-0.065, shadow=kit.SOFT_SHADOW_WIDE, letter_spacing=14,
                 intro="渐显", outro="渐隐", intro_dur=0.25 * SEC, outro_dur=0.22 * SEC)

    tile_times = [0.10] + [beats[i] for i in range(11)] + [beats[11], beats[11] + 0.28, GRID_END]
    assert len(tile_times) == 15
    for k in range(14):
        add_img(script, "tiles", SHOW / f"tile_seq_{k:02d}.png", tile_times[k], tile_times[k + 1])
    add_img(script, "band", SHOW / "band.png", beats[10], GRID_END)

    # ---------------- BABAK 2: 20 foto full-screen di beat ----------------
    rhythm = [[2, 2], [2, 2], [2, 1, 1], [2, 1, 1], [2, 1, 1], [2, 2], [1, 1, 2], [2, 2]]
    fs_photos = [15, 16, 0, 17, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 18, 19, 20]
    slots = []
    bi = 12
    for bar in rhythm:
        for c in bar:
            slots.append((bi, c))
            bi += c
    assert bi == 44 and len(slots) == 20, (bi, len(slots))

    # bantuan px->unit (x: setengah lebar 540, y: setengah tinggi 960)
    def ux(px):
        return px / 540.0

    def uy(px):
        return px / 960.0

    for j, (i0, c) in enumerate(slots):
        st, en = beats[i0], beats[i0 + c]
        dur = en - st
        ph = photos[fs_photos[j]]
        kw = {}
        if j == 0:                      # zoom in pelan
            kw["kf_scale"] = [(0, 1.02), (dur, 1.10)]
            kw["kf_x"] = [(0, 0.012), (dur, -0.012)]
        elif j == 1:                    # zoom out
            kw["kf_scale"] = [(0, 1.10), (dur, 1.02)]
            kw["kf_x"] = [(0, -0.012), (dur, 0.012)]
        elif j == 4:                    # IMPACT SHAKE di downbeat b20 (scale 1.10, decay 8 frame)
            kw["kf_scale"] = [(0, 1.10), (dur, 1.135)]
            kw["kf_x"] = [(0, ux(8)), (1 / 30, ux(-5)), (3 / 30, ux(3)), (5 / 30, ux(-2)), (8 / 30, 0.0)]
            kw["kf_y"] = [(0, uy(24)), (1 / 30, uy(-15)), (3 / 30, uy(8)), (5 / 30, uy(-4)), (8 / 30, 0.0)]
        elif j == 6:                    # ZOOM PUNCH 1 beat (b23)
            kw["kf_scale"] = [(0, 1.0), (dur, 1.28)]
        elif j == 10:                   # WHIP PAN keluar (slide kiri) di akhir slot (b28..b30)
            # dur ~1.09 s -> frame total 33; mulai slide frame 26
            f_end = int(dur * FPS) - 1
            kw["kf_scale"] = [(0, 1.25), (dur, 1.29)]
            kw["kf_x"] = [(0, 0.0), ((f_end - 6) / FPS, 0.0), ((f_end - 2) / FPS, -0.075), (f_end / FPS, -0.24)]
        elif j == 11:                   # WHIP PAN masuk (dari kanan) + Woosh transition
            f_end = int(dur * FPS) - 1
            kw["kf_scale"] = [(0, 1.25), (dur, 1.27)]
            kw["kf_x"] = [(0, 0.24), (2 / FPS, 0.07), (5 / FPS, 0.0), (f_end / FPS, 0.0)]
            kw["transition"] = kit.T("叠化")
            kw["transition_dur"] = 0.30 * SEC
        elif j == 12:                   # zoom punch-out cepat 1 beat (b31)
            kw["kf_scale"] = [(0, 1.26), (dur, 1.02)]
        elif j % 2 == 0:
            kw["kf_scale"] = [(0, 1.03), (dur, 1.085)]
            kw["kf_x"] = [(0, 0.01 if j % 4 == 0 else -0.01), (dur, -0.01 if j % 4 == 0 else 0.01)]
        else:
            kw["kf_scale"] = [(0, 1.085), (dur, 1.03)]
            kw["kf_x"] = [(0, -0.01), (dur, 0.01)]
        add_photo(script, "main", ph, st, en, **kw)

    # fade-out overlay hitam (0.68 dtk terakhir)
    D2 = 0.68
    add_img(script, "fade", black, END - D2, END, kf_alpha=[(0, 0.0), (qsec(0.06, D2), 0.0), (qsec(D2, D2), 1.0)])

    # teks penutup di 2 beat terakhir (mulai b40 = 22.23)
    T_CLOSE = beats[40]
    kit.add_text(script, "t_close1", "until next time", T_CLOSE, END, font_name=config.FONT_SANS_BOLD, size=12.5,
                 color=CREAM, y=0.03, shadow=kit.SOFT_SHADOW_WIDE, intro="渐显", intro_dur=0.45 * SEC)
    kit.add_text(script, "t_close2", "SEE YOU ON THE ROAD", T_CLOSE, END, font_name=config.FONT_SANS, size=5.2,
                 color=kit.WHITE, y=-0.07, shadow=kit.SOFT_SHADOW, letter_spacing=10, intro="渐显",
                 intro_dur=0.45 * SEC)

    # ---------------- efek, filter, musik ----------------
    script.add_effect(cc.VideoSceneEffectType.Betamax, trange_seconds(0, end=END), "fx1")
    script.add_effect(cc.VideoSceneEffectType.Betamax, trange_seconds(15.0, end=15.95), "fx2")
    script.add_filter(cc.FilterType.温柔, trange_seconds(0, end=END), "grade", intensity=15)
    music = cc.AudioSegment(str(MUSIC), trange_seconds(0, duration=END), volume=0.85)
    music.add_fade("0.2s", "1.5s")
    script.add_segment(music, "music")

    script.save()
    p = Path(script.save_path)
    content = json.loads(p.read_text(encoding="utf-8"))

    # ---- patch VectCut: transisi (Woosh) ----
    trans = content["materials"]["transitions"]
    assert len(trans) == 1, len(trans)
    r = row("transisi", "Woosh")
    trans[0].update({"name": r["nama_tampil"], "effect_id": r["effect_id"], "resource_id": r["resource_id"],
                     "is_overlap": True, "duration": 300000})

    # ---- patch VectCut: efek (Film Frame full + Light leak accent) ----
    effs = [m for m in content["materials"]["video_effects"] if m.get("type") == "video_effect"]
    assert len(effs) == 2, len(effs)
    for mat, r in zip(effs, [row("efek_video", "Film_Frame"), row("efek_video", "Light_leak")]):
        mat.update({"name": r["nama_tampil"], "effect_id": r["effect_id"], "resource_id": r["resource_id"],
                    "adjust_params": adj_params(r["params"])})

    # ---- patch VectCut font: "until next time" -> Pacifico ----
    f_pac = row("font", "Pacifico_Regular")
    hit = 0
    for t in content["materials"]["texts"]:
        c = json.loads(t["content"])
        if c.get("text", "") == "until next time":
            c["styles"][0]["font"] = {"id": f_pac["resource_id"], "path": "D:"}
            t["content"] = json.dumps(c, ensure_ascii=False)
            hit += 1
    assert hit == 1, hit

    p.write_text(json.dumps(content, ensure_ascii=False), encoding="utf-8")
    meta = {"draft": NAME, "duration": round(END, 3), "grid_end": round(GRID_END, 3),
            "music": "Happy Daily Vlog Traveling Folk Indie Acoustic Inspiring - ActualVibe (CapCut library, music_id 7377879412664240140)",
            "bpm": 109.09, "bars": "grid 0-6.96 (3 bar), fullscreen 6.96-24.43 (8 bar, 20 foto)",
            "techniques": ["Travel Dump Grid hook", "beat-synced photo cuts", "impact shake", "zoom punch",
                           "whip pan + Woosh", "Film Frame + Light leak (VectCut)", "Pacifico closing text",
                           "filter 温柔 15%"]}
    (ROOT / "output" / "showcase2_video_meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    print("draft saved & patched:", p)
    print("GRID_END", round(GRID_END, 3), "END", round(END, 3), "slots", len(slots))


if __name__ == "__main__":
    build()
