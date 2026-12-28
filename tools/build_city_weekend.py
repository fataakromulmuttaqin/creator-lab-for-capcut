"""ND-J City Weekend — video edit 'keren' (bukan cuma transisi & teks), footage lokal nd_weekend_newyork.

Teknik: opening 4-panel grid zoom-through, split-screen duet, PIP inset, 2x2 grid reprise, whip pan,
impact shake, zoom punch, rapid 1-beat cuts, White Flash x2 + Woosh, Grain + 冷蓝, beat-sync 109,1 BPM,
cover 4-panel + judul (draft_cover.jpg).
"""
import json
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
from pycapcut import ClipSettings, KeyframeProperty, SEC, trange_seconds  # noqa: E402
from factory import config, kit  # noqa: E402

DB = ROOT / "skill-pack" / "capcut-pro-editor" / "assets" / "capcut-aset-database" / "aset.db"
NAME = "ND-J City Weekend"
BANK = ROOT / "assets_bank" / "nd_weekend_newyork"
SHOW1 = ROOT / "assets_bank" / "_showcase"
TMP = ROOT / "assets_bank" / "_cityweekend"
MUSIC = ROOT / "assets_bank" / "_music" / "capcut_travel_folk_7377879412664240140.mp3"
BEAT = ROOT / "assets_bank" / "_music" / "capcut_travel_folk_7377879412664240140.beat"
BEBAS = r"C:\Users\asus_\AppData\Local\CapCut\User Data\Cache\effect\13927703\ee0084abe34f3bca75c44ce2ee61c4e5\BebasNeue-Regular.ttf"
SEGOE = r"C:\Windows\Fonts\segoeuib.ttf"
CREAM = (0.95, 0.93, 0.88)
FPS = 30


def qsec(t, dur):
    fr = int(round(t * FPS))
    maxfr = max(0, int(round(dur * FPS)) - 1)
    return max(0, min(fr, maxfr)) / FPS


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


def clip(script, track, path, st, en, src=0.0, base=None, kf_scale=None, kf_x=None, kf_y=None,
         transition=None, t_dur=None):
    dur = en - st
    cs = base or ClipSettings()
    seg = cc.VideoSegment(cc.VideoMaterial(str(path)), cc.trange_seconds(st, end=en),
                          source_timerange=cc.trange_seconds(src, duration=dur), volume=0.0, clip_settings=cs)
    for prop, pts in (("uniform_scale", kf_scale), ("position_x", kf_x), ("position_y", kf_y)):
        if pts:
            for t, v in pts:
                seg.add_keyframe(getattr(KeyframeProperty, prop), int(round(qsec(t, dur) * SEC)), float(v))
    if transition is not None:
        seg.add_transition(transition, duration=t_dur)
    script.add_segment(seg, track)
    return seg


def fp(k):
    return BANK / f"slot_{k:02d}.mp4"


def gen_cover():
    TMP.mkdir(parents=True, exist_ok=True)
    frames = []
    for k in (0, 1, 2, 3):
        p = TMP / f"cf_{k}.jpg"
        subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-ss", "1.5", "-i", str(fp(k)),
                        "-frames:v", "1", "-vf", "scale=540:960:force_original_aspect_ratio=increase,crop=540:960",
                        "-q:v", "2", str(p)], check=True)
        frames.append(Image.open(p).convert("RGB"))
    cv = Image.new("RGB", (1080, 1920))
    for i, f in enumerate(frames):
        cv.paste(f, ((i % 2) * 540, (i // 2) * 960))
    # gradient gelap tengah
    ov = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    for y in range(1920):
        dist = abs(y - 960) / 960.0
        a = int(max(0.0, 0.72 - dist * 0.9) * 255)
        if a > 0:
            d.line([(0, y), (1080, y)], fill=(4, 6, 12, a))
    cv = Image.alpha_composite(cv.convert("RGBA"), ov).convert("RGB")
    dr = ImageDraw.Draw(cv)
    f1 = ImageFont.truetype(BEBAS, 190)
    dr.text((540, 900), "CITY WEEKEND", font=f1, fill=(255, 255, 255), anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0))
    f2 = ImageFont.truetype(SEGOE, 46)
    dr.text((540, 1045), "N E W   Y O R K", font=f2, fill=(240, 225, 170), anchor="mm")
    out = TMP / "cover.jpg"
    cv.save(out, quality=92)
    return out


def build():
    b = [t / 1000.0 for t in json.loads(BEAT.read_text(encoding="utf-8"))["time"]]
    END = b[44]  # 24.43
    cover = gen_cover()

    script = kit.create_draft(NAME)
    kit.add_track(script, cc.TrackType.video, "main", 0)
    for i, t in enumerate(("q2", "q3", "q4", "fade"), start=1):
        kit.add_track(script, cc.TrackType.video, t, i)
    for i, t in enumerate(("t1", "t2"), start=1):
        kit.add_track(script, cc.TrackType.text, t, i)
    kit.add_track(script, cc.TrackType.effect, "fx1", 0)
    kit.add_track(script, cc.TrackType.filter, "grade", 0)
    kit.add_track(script, cc.TrackType.audio, "music", 0)

    # ===== BABAK 1: 4-panel grid zoom-through (0 -> b4 = 2.60) =====
    quads = [("main", -0.5, -0.5), ("q2", 0.5, -0.5), ("q3", -0.5, 0.5), ("q4", 0.5, 0.5)]
    for k, (trk, sx, sy) in enumerate(quads):
        clip(script, trk, fp(k), 0.0, b[4], src=1.0 + 0.3 * k,
             base=ClipSettings(scale_x=0.5, scale_y=0.5, transform_x=sx, transform_y=sy),
             kf_scale=[(0, 0.5), (2.10, 0.53), (b[4], 1.2)],
             kf_x=[(0, sx), (2.10, sx), (b[4], 0.0)],
             kf_y=[(0, sy), (2.10, sy), (b[4], 0.0)])
    kit.add_text(script, "t1", "CITY WEEKEND", 0.30, 2.45, font_name=config.FONT_TITLE_SANS, size=24,
                 color=kit.WHITE, y=0.035, shadow=kit.SOFT_SHADOW_WIDE, intro="放大", outro="渐隐",
                 intro_dur=0.4 * SEC, outro_dur=0.2 * SEC)
    kit.add_text(script, "t2", "NEW YORK", 0.41, 2.45, font_name=config.FONT_SANS, size=5.0, color=CREAM,
                 y=-0.055, shadow=kit.SOFT_SHADOW, letter_spacing=10, intro="渐显", outro="渐隐",
                 intro_dur=0.35 * SEC, outro_dur=0.2 * SEC)

    # ===== BABAK 2: montage beat (b4 -> b44) =====
    # b4-b8 fullscreen 2x2 beat
    clip(script, "main", fp(4), b[4], b[6], src=1.2, kf_scale=[(0, 1.14), (b[6] - b[4], 1.02)],
         transition=kit.T("叠化"), t_dur=0.3 * SEC)
    clip(script, "main", fp(5), b[6], b[8], src=1.0, kf_scale=[(0, 1.02), (b[8] - b[6], 1.12)])
    # b8-b10 split duet kiri-kanan
    clip(script, "main", fp(6), b[8], b[10], src=1.0,
         base=ClipSettings(scale_x=0.5, scale_y=0.5, transform_x=-0.5),
         kf_scale=[(0, 0.5), (b[10] - b[8], 0.54)])
    clip(script, "q2", fp(7), b[8], b[10], src=1.2,
         base=ClipSettings(scale_x=0.5, scale_y=0.5, transform_x=0.5),
         kf_scale=[(0, 0.54), (b[10] - b[8], 0.5)])
    # b10-b12 zoom punch
    clip(script, "main", fp(8), b[10], b[12], src=1.0, kf_scale=[(0, 1.28), (b[12] - b[10], 1.02)])
    # b12-b16 2-beat: impact shake + zoom in
    clip(script, "main", fp(9), b[12], b[14], src=1.0, kf_scale=[(0, 1.10), (b[14] - b[12], 1.14)],
         kf_x=[(0, 8 / 540), (1 / 30, -5 / 540), (3 / 30, 3 / 540), (5 / 30, -2 / 540), (8 / 30, 0.0)],
         kf_y=[(0, 24 / 960), (1 / 30, -15 / 960), (3 / 30, 8 / 960), (5 / 30, -4 / 960), (8 / 30, 0.0)])
    clip(script, "main", fp(2), b[14], b[16], src=2.0, kf_scale=[(0, 1.02), (b[16] - b[14], 1.12)])
    # b16-b20 4x1-beat rapid
    for j, k in enumerate([0, 3, 5, 8]):
        st, en = b[16 + j], b[17 + j]
        d = en - st
        if j % 2 == 0:
            clip(script, "main", fp(k), st, en, src=1.0 + 0.5 * j, kf_scale=[(0, 1.0), (d, 1.30)])
        else:
            clip(script, "main", fp(k), st, en, src=1.0 + 0.5 * j, kf_scale=[(0, 1.30), (d, 1.02)])
    # b20-b24 PIP inset
    clip(script, "main", fp(4), b[20], b[24], src=5.0, kf_scale=[(0, 1.03), (b[24] - b[20], 1.10)])
    clip(script, "q2", fp(6), b[21], b[24], src=3.0,
         base=ClipSettings(scale_x=0.4, scale_y=0.4, transform_x=0.25, transform_y=0.28),
         kf_scale=[(0, 0.30), (0.25, 0.40), (b[24] - b[21], 0.42)])
    # b24-b27 whip pan berpasangan + Woosh
    f_end = int((b[26] - b[24]) * FPS) - 1
    clip(script, "main", fp(7), b[24], b[26], src=3.0, kf_scale=[(0, 1.25), (b[26] - b[24], 1.29)],
         kf_x=[(0, 0.0), ((f_end - 6) / FPS, 0.0), ((f_end - 2) / FPS, -0.075), (f_end / FPS, -0.24)])
    clip(script, "main", fp(9), b[26], b[27], src=4.0, kf_scale=[(0, 1.25), (b[27] - b[26], 1.27)],
         kf_x=[(0, 0.24), (2 / FPS, 0.07), (5 / FPS, 0.0), ((b[27] - b[26]) - 0.05, 0.0)],
         transition=kit.T("叠化"), t_dur=0.30 * SEC)
    # b27-b28 zoom punch
    clip(script, "main", fp(1), b[27], b[28], src=3.0, kf_scale=[(0, 1.0), (b[28] - b[27], 1.28)])
    # b28-b30 4-panel grid reprise
    for k, (trk, sx, sy) in enumerate(quads):
        kk = [0, 2, 4, 6][k]
        clip(script, trk, fp(kk), b[28], b[30], src=2.0 + 0.4 * k,
             base=ClipSettings(scale_x=0.5, scale_y=0.5, transform_x=sx, transform_y=sy),
             kf_scale=[(0, 0.5), (b[30] - b[28], 0.55)])
    # b30-b32 fullscreen zoom out
    clip(script, "main", fp(8), b[30], b[32], src=4.0, kf_scale=[(0, 1.14), (b[32] - b[30], 1.02)])
    # b32-b40 8x1-beat rapid; clip pertama pakai White Flash
    for j, k in enumerate([3, 6, 9, 1, 4, 7, 0, 5]):
        st, en = b[32 + j], b[33 + j]
        d = en - st
        kw = {}
        if j == 0:
            kw = dict(transition=kit.T("叠化"), t_dur=0.3 * SEC)
        if j % 2 == 0:
            clip(script, "main", fp(k), st, en, src=1.0 + 0.7 * j, kf_scale=[(0, 1.03), (d, 1.24)], **kw)
        else:
            clip(script, "main", fp(k), st, en, src=1.0 + 0.7 * j, kf_scale=[(0, 1.24), (d, 1.03)], **kw)
    # b40-b44 closing 2 beat + fade
    clip(script, "main", fp(2), b[40], b[42], src=5.0, kf_scale=[(0, 1.02), (b[42] - b[40], 1.10)])
    clip(script, "main", fp(9), b[42], END, src=6.0, kf_scale=[(0, 1.10), (END - b[42], 1.03)])
    D2 = 0.68
    seg = cc.VideoSegment(cc.VideoMaterial(str(SHOW1 / "fade_black.png")), cc.trange_seconds(END - D2, end=END))
    kit._apply_kfs(seg, "alpha", [(0, 0.0), (qsec(0.06, D2), 0.0), (qsec(D2, D2), 1.0)])
    script.add_segment(seg, "fade")

    kit.add_text(script, "t1", "until next weekend", b[40], END, font_name=config.FONT_SANS_BOLD, size=12,
                 color=CREAM, y=0.03, shadow=kit.SOFT_SHADOW_WIDE, intro="渐显", intro_dur=0.45 * SEC)
    kit.add_text(script, "t2", "CITY WEEKEND", b[40], END, font_name=config.FONT_SANS, size=5.2, color=kit.WHITE,
                 y=-0.07, shadow=kit.SOFT_SHADOW, letter_spacing=10, intro="渐显", intro_dur=0.45 * SEC)

    script.add_effect(cc.VideoSceneEffectType.Betamax, trange_seconds(0, end=END), "fx1")
    script.add_filter(cc.FilterType.冷蓝, trange_seconds(0, end=END), "grade", intensity=16)
    music = cc.AudioSegment(str(MUSIC), trange_seconds(0, duration=END), volume=0.85)
    music.add_fade("0.2s", "1.5s")
    script.add_segment(music, "music")

    script.save()
    p = Path(script.save_path)
    content = json.loads(p.read_text(encoding="utf-8"))

    # patch transisi: [White_Flash(b4), Woosh(b26), White_Flash(b32)]
    trans = content["materials"]["transitions"]
    assert len(trans) == 3, len(trans)
    for mat, rn, dd in zip(trans, ["White_Flash", "Woosh", "White_Flash"], [300000, 300000, 300000]):
        r = row("transisi", rn)
        mat.update({"name": r["nama_tampil"], "effect_id": r["effect_id"], "resource_id": r["resource_id"],
                    "is_overlap": True, "duration": dd})

    effs = [m for m in content["materials"]["video_effects"] if m.get("type") == "video_effect"]
    assert len(effs) == 1
    rg = row("efek_video", "Grain")
    effs[0].update({"name": rg["nama_tampil"], "effect_id": rg["effect_id"], "resource_id": rg["resource_id"],
                    "adjust_params": adj_params(rg["params"])})

    f_pac = row("font", "Pacifico_Regular")
    hit = 0
    for t in content["materials"]["texts"]:
        c = json.loads(t["content"])
        if c.get("text", "") == "until next weekend":
            c["styles"][0]["font"] = {"id": f_pac["resource_id"], "path": "D:"}
            t["content"] = json.dumps(c, ensure_ascii=False)
            hit += 1
    assert hit == 1

    p.write_text(json.dumps(content, ensure_ascii=False), encoding="utf-8")

    # cover -> draft_cover.jpg + output cover
    import shutil
    shutil.copy2(cover, p.parent / "draft_cover.jpg")
    (ROOT / "output").mkdir(exist_ok=True)
    shutil.copy2(cover, ROOT / "output" / "CITY_WEEKEND_NDJ_cover.jpg")

    meta = {"draft": NAME, "duration": round(END, 3), "music": "Happy Daily Vlog Traveling Folk Indie Acoustic Inspiring - ActualVibe (CapCut library, 109,1 BPM)",
            "footage_dir": r"C:\Project Fata\telegram-download-ps-agency\telegram-download-ps-agency\video-ps-agency",
            "footage_bank": "assets_bank/nd_weekend_newyork (slot_00..09, 720x1280)",
            "techniques": ["4-panel grid zoom-through opening", "split-screen duet", "PIP inset pop",
                           "2x2 grid reprise", "whip pan + Woosh", "impact shake", "zoom punch",
                           "rapid 1-beat cuts", "White Flash x2", "Grain + 冷蓝 16%", "beat-sync 109,1 BPM",
                           "cover 4-panel + judul"]}
    (ROOT / "output" / "city_weekend_meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    print("draft saved & patched:", p)


if __name__ == "__main__":
    build()
