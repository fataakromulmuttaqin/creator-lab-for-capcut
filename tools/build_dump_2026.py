"""Draft `ND-I 2026 DUMP` — versi '2026 DUMP' dari Travel Dump Grid (template-ready).

Struktur sama dengan ND-G Travel Dump 2026 (SHOWCASE 2), hantu diganti tema tahun:
- Babak 1 (0-6,96 dtk): latar hitam + judul "2026" (Anton) / "DUMP" (Montserrat spaced) + placeholder
  "a video by @Your Name"; 14 ubin grid + band foto menutup judul (aset grid dari _showcase2 dipakai ulang).
- Babak 2 (6,96-24,43 dtk): 20 foto full-screen di beat, impact shake, zoom punch, whip pan + Woosh,
  light leak, Film Frame, filter 温柔 15%.
- Closing di 2 beat terakhir: "that was 2026." (Pacifico) + "SEE YOU IN 2027".
- Musik: CapCut library "Happy Daily Vlog Traveling Folk Indie Acoustic Inspiring - ActualVibe".
"""
import json
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

import pycapcut as cc  # noqa: E402
from pycapcut import ClipSettings, SEC, trange_seconds  # noqa: E402
from factory import config, kit  # noqa: E402

DB = ROOT / "skill-pack" / "capcut-pro-editor" / "assets" / "capcut-aset-database" / "aset.db"
NAME = "ND-I 2026 DUMP"
BANK = ROOT / "assets_bank" / "nd_daily_vlog_city"
SHOW = ROOT / "assets_bank" / "_showcase2"
SHOW1 = ROOT / "assets_bank" / "_showcase"
MUSIC = ROOT / "assets_bank" / "_music" / "capcut_travel_folk_7377879412664240140.mp3"
BEAT = ROOT / "assets_bank" / "_music" / "capcut_travel_folk_7377879412664240140.beat"
CREAM = (0.95, 0.93, 0.88)
FPS = 30


def qsec(t, dur):
    fr = int(round(t * FPS))
    maxfr = max(0, int(round(dur * FPS)) - 1)
    return max(0, min(fr, maxfr)) / FPS


def qkf(points, dur):
    return [(qsec(t, dur), v) for t, v in points] if points else points


def row(kat, nama):
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    r = con.execute("SELECT * FROM aset WHERE kategori=? AND nama_enum=? AND sumber='vectcutapi-capcut'", (kat, nama)).fetchone()
    d = dict(r)
    d["params"] = [dict(x) for x in con.execute(
        "SELECT nama, nilai_default, nilai_min, nilai_max FROM param_aset WHERE aset_id=? ORDER BY rowid", (d["id"],))]
    con.close()
    return d


def adj_params(params):
    return [{"default_value": p["nilai_default"], "max_value": p["nilai_max"], "min_value": p["nilai_min"],
             "name": p["nama"], "parameterIndex": i, "portIndex": 0, "value": p["nilai_default"]}
            for i, p in enumerate(params)]


def add_photo(script, track, photo_path, start, end, *, kf_scale=None, kf_x=None, kf_y=None, scale=1.0,
              transition=None, transition_dur=None):
    dur = end - start
    seg = cc.VideoSegment(cc.VideoMaterial(str(photo_path)), trange_seconds(start, end=end), volume=0.0,
                          clip_settings=ClipSettings(scale_x=scale, scale_y=scale))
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
    if kf_alpha:
        kit._apply_kfs(seg, "alpha", qkf(kf_alpha, dur))
    script.add_segment(seg, track)
    return seg


def build():
    b = [t / 1000.0 for t in json.loads(BEAT.read_text(encoding="utf-8"))["time"]]
    GRID_END = b[12]   # 6.96
    END = b[44]        # 24.43
    black = SHOW1 / "fade_black.png"

    script = kit.create_draft(NAME)
    kit.add_track(script, cc.TrackType.video, "main", 0)
    kit.add_track(script, cc.TrackType.video, "tiles", 1)
    kit.add_track(script, cc.TrackType.video, "band", 2)
    kit.add_track(script, cc.TrackType.video, "fade", 3)
    for i, t in enumerate(("t_year", "t_dump", "t_credit", "t_close1", "t_close2"), start=1):
        kit.add_track(script, cc.TrackType.text, t, i)
    kit.add_track(script, cc.TrackType.effect, "fx1", 0)
    kit.add_track(script, cc.TrackType.effect, "fx2", 1)
    kit.add_track(script, cc.TrackType.filter, "grade", 0)
    kit.add_track(script, cc.TrackType.audio, "music", 0)

    # ---- Babak 1: hitam + judul 2026 / DUMP + placeholder + grid tiles ----
    add_img(script, "main", black, 0.0, GRID_END)
    kit.add_text(script, "t_year", "2026", 0.0, GRID_END, font_name=config.FONT_TITLE_SANS, size=34,
                 color=kit.WHITE, y=0.05, shadow=kit.SOFT_SHADOW_WIDE, intro="渐显", outro="渐隐",
                 intro_dur=0.2 * SEC, outro_dur=0.22 * SEC)
    kit.add_text(script, "t_dump", "DUMP", 0.0, GRID_END, font_name=config.FONT_SANS, size=12,
                 color=kit.YELLOW, y=-0.055, shadow=kit.SOFT_SHADOW_WIDE, letter_spacing=14,
                 intro="渐显", outro="渐隐", intro_dur=0.25 * SEC, outro_dur=0.22 * SEC)
    kit.add_text(script, "t_credit", "a video by @Your Name", 0.0, GRID_END, font_name=config.FONT_SANS, size=4.3,
                 color=CREAM, y=-0.115, shadow=kit.SOFT_SHADOW, letter_spacing=3, intro="渐显", outro="渐隐",
                 intro_dur=0.3 * SEC, outro_dur=0.2 * SEC)

    tile_times = [0.10] + [b[i] for i in range(11)] + [b[11], b[11] + 0.28, GRID_END]
    for k in range(14):
        add_img(script, "tiles", SHOW / f"tile_seq_{k:02d}.png", tile_times[k], tile_times[k + 1])
    add_img(script, "band", SHOW / "band.png", b[10], GRID_END)

    # ---- Babak 2: 20 foto full-screen di beat ----
    rhythm = [[2, 2], [2, 2], [2, 1, 1], [2, 1, 1], [2, 1, 1], [2, 2], [1, 1, 2], [2, 2]]
    fs_photos = [15, 16, 0, 17, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 18, 19, 20]
    slots = []
    bi = 12
    for bar in rhythm:
        for c in bar:
            slots.append((bi, c))
            bi += c
    assert bi == 44 and len(slots) == 20

    def ux(px):
        return px / 540.0

    def uy(px):
        return px / 960.0

    for j, (i0, c) in enumerate(slots):
        st, en = b[i0], b[i0 + c]
        dur = en - st
        ph = SHOW / f"photo_{fs_photos[j]:02d}.jpg"
        kw = {}
        if j == 0:
            kw["kf_scale"] = [(0, 1.02), (dur, 1.10)]
            kw["kf_x"] = [(0, 0.012), (dur, -0.012)]
        elif j == 1:
            kw["kf_scale"] = [(0, 1.10), (dur, 1.02)]
            kw["kf_x"] = [(0, -0.012), (dur, 0.012)]
        elif j == 4:
            kw["kf_scale"] = [(0, 1.10), (dur, 1.135)]
            kw["kf_x"] = [(0, ux(8)), (1 / 30, ux(-5)), (3 / 30, ux(3)), (5 / 30, ux(-2)), (8 / 30, 0.0)]
            kw["kf_y"] = [(0, uy(24)), (1 / 30, uy(-15)), (3 / 30, uy(8)), (5 / 30, uy(-4)), (8 / 30, 0.0)]
        elif j == 6:
            kw["kf_scale"] = [(0, 1.0), (dur, 1.28)]
        elif j == 10:
            f_end = int(dur * FPS) - 1
            kw["kf_scale"] = [(0, 1.25), (dur, 1.29)]
            kw["kf_x"] = [(0, 0.0), ((f_end - 6) / FPS, 0.0), ((f_end - 2) / FPS, -0.075), (f_end / FPS, -0.24)]
        elif j == 11:
            f_end = int(dur * FPS) - 1
            kw["kf_scale"] = [(0, 1.25), (dur, 1.27)]
            kw["kf_x"] = [(0, 0.24), (2 / FPS, 0.07), (5 / FPS, 0.0), (f_end / FPS, 0.0)]
            kw["transition"] = kit.T("叠化")
            kw["transition_dur"] = 0.30 * SEC
        elif j == 12:
            kw["kf_scale"] = [(0, 1.26), (dur, 1.02)]
        elif j % 2 == 0:
            kw["kf_scale"] = [(0, 1.03), (dur, 1.085)]
            kw["kf_x"] = [(0, 0.01 if j % 4 == 0 else -0.01), (dur, -0.01 if j % 4 == 0 else 0.01)]
        else:
            kw["kf_scale"] = [(0, 1.085), (dur, 1.03)]
            kw["kf_x"] = [(0, -0.01), (dur, 0.01)]
        add_photo(script, "main", ph, st, en, **kw)

    D2 = 0.68
    add_img(script, "fade", black, END - D2, END, kf_alpha=[(0, 0.0), (qsec(0.06, D2), 0.0), (qsec(D2, D2), 1.0)])

    T_CLOSE = b[40]
    kit.add_text(script, "t_close1", "that was 2026.", T_CLOSE, END, font_name=config.FONT_SANS_BOLD, size=12.5,
                 color=CREAM, y=0.03, shadow=kit.SOFT_SHADOW_WIDE, intro="渐显", intro_dur=0.45 * SEC)
    kit.add_text(script, "t_close2", "SEE YOU IN 2027", T_CLOSE, END, font_name=config.FONT_SANS, size=5.2,
                 color=kit.WHITE, y=-0.07, shadow=kit.SOFT_SHADOW, letter_spacing=10, intro="渐显", intro_dur=0.45 * SEC)

    script.add_effect(cc.VideoSceneEffectType.Betamax, trange_seconds(0, end=END), "fx1")
    script.add_effect(cc.VideoSceneEffectType.Betamax, trange_seconds(15.0, end=15.95), "fx2")
    script.add_filter(cc.FilterType.温柔, trange_seconds(0, end=END), "grade", intensity=15)
    music = cc.AudioSegment(str(MUSIC), trange_seconds(0, duration=END), volume=0.85)
    music.add_fade("0.2s", "1.5s")
    script.add_segment(music, "music")

    script.save()
    p = Path(script.save_path)
    content = json.loads(p.read_text(encoding="utf-8"))

    trans = content["materials"]["transitions"]
    assert len(trans) == 1
    r = row("transisi", "Woosh")
    trans[0].update({"name": r["nama_tampil"], "effect_id": r["effect_id"], "resource_id": r["resource_id"],
                     "is_overlap": True, "duration": 300000})

    effs = [m for m in content["materials"]["video_effects"] if m.get("type") == "video_effect"]
    assert len(effs) == 2
    for mat, r in zip(effs, [row("efek_video", "Film_Frame"), row("efek_video", "Light_leak")]):
        mat.update({"name": r["nama_tampil"], "effect_id": r["effect_id"], "resource_id": r["resource_id"],
                    "adjust_params": adj_params(r["params"])})

    f_pac = row("font", "Pacifico_Regular")
    hit = 0
    for t in content["materials"]["texts"]:
        c = json.loads(t["content"])
        if c.get("text", "") == "that was 2026.":
            c["styles"][0]["font"] = {"id": f_pac["resource_id"], "path": "D:"}
            t["content"] = json.dumps(c, ensure_ascii=False)
            hit += 1
    assert hit == 1

    p.write_text(json.dumps(content, ensure_ascii=False), encoding="utf-8")
    meta = {"draft": NAME, "duration": round(END, 3), "grid_end": round(GRID_END, 3),
            "music": "Happy Daily Vlog Traveling Folk Indie Acoustic Inspiring - ActualVibe (CapCut library, music_id 7377879412664240140)",
            "bpm": 109.09, "title": "2026 / DUMP (kuning) + a video by @Your Name",
            "closing": "that was 2026. (Pacifico) / SEE YOU IN 2027",
            "techniques": ["Travel Dump Grid hook 2026", "placeholder kredit", "impact shake", "zoom punch",
                           "whip pan + Woosh", "Film Frame + Light leak", "filter 温柔 15%"]}
    (ROOT / "output" / "dump2026_video_meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    print("draft saved & patched:", p)


if __name__ == "__main__":
    build()
