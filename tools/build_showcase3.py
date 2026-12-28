"""Bangun draft showcase 3 `ND-H Note to Myself 2027 (SHOWCASE 3)` — kinetic typography quote reel.

Variasi ketiga (beda dari Recap Kredit Film & Travel Dump Grid):
- 2 klip sinematik sunset (sunset drive -> arch sunset) dengan Dissolve VectCut di b13 (7,64 dtk).
- Kinetic typography: 11 baris kata muncul di beat dengan animasi TextIntro berbeda
  (渐显, 向上弹入, 放大, 向上滑动), kata hero "YOURSELF." & "START AGAIN." font Anton kuning.
- Overlay vignette gelap (PNG RGBA) + fade-in dari hitam & fade-out ke hitam (overlay alpha keyframe).
- Efek VectCut Grain full + filter pyCapCut 冷蓝 14%.
- Musik: CapCut library "Cinematic Piano - Aliaksei Yukhnevich" (intro sepi 0-4 dtk -> swell 4,36 dtk,
  pas dengan urutan kata; beat 0,55 dtk, downbeat tiap 4 beat).
"""
import json
import sqlite3
import sys
from pathlib import Path

import numpy as np
from PIL import Image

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
NAME = "ND-H Note to Myself 2027 (SHOWCASE 3)"
BANK = ROOT / "assets_bank" / "nd_daily_vlog_city"
SHOW3 = ROOT / "assets_bank" / "_showcase3"
SHOW1 = ROOT / "assets_bank" / "_showcase"
MUSIC = ROOT / "assets_bank" / "_music" / "capcut_cinematic_piano_7448932770816509962.mp3"
BEAT = ROOT / "assets_bank" / "_music" / "capcut_cinematic_piano_7448932770816509962.beat"
CREAM = (0.95, 0.93, 0.88)
FPS = 30


def _us(s):
    return int(round(s * SEC))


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


def shade_soft():
    SHOW3.mkdir(parents=True, exist_ok=True)
    out = SHOW3 / "shade_soft.png"
    H, W = 1920, 1080
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    nx = (xx - W / 2) / (W / 2)
    ny = (yy - H / 2) / (H / 2)
    r = np.sqrt(nx * nx + ny * ny) / 1.4142  # 0 center .. 1 corner
    vig = np.clip((r - 0.25) / 0.75, 0, 1) ** 1.6
    alpha = np.clip(0.24 + 0.46 * vig, 0, 1)
    rgba = np.zeros((H, W, 4), dtype=np.uint8)
    rgba[..., 0:3] = (4, 5, 9)
    rgba[..., 3] = (alpha * 255).astype(np.uint8)
    Image.fromarray(rgba, "RGBA").save(out)
    return out


def add_clip_v(script, track, path, start, end, *, src_start=0.0, volume=0.0, kf_scale=None, transition=None,
               transition_dur=None):
    dur = end - start
    mat = cc.VideoMaterial(str(path))
    src = trange_seconds(src_start, duration=dur) if src_start is not None else None
    seg = cc.VideoSegment(mat, trange_seconds(start, end=end), source_timerange=src, volume=volume)
    kit._apply_kfs(seg, "uniform_scale", kf_scale)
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


def build():
    d = json.loads(BEAT.read_text(encoding="utf-8"))
    b = [t / 1000.0 for t in d["time"]]
    END = b[27]          # 15.28 dtk (downbeat)
    SPLIT = b[13]        # 7.64 dtk (downbeat)
    shade = shade_soft()
    black = SHOW1 / "fade_black.png"

    script = kit.create_draft(NAME)
    kit.add_track(script, cc.TrackType.video, "main", 0)
    kit.add_track(script, cc.TrackType.video, "shade", 1)
    kit.add_track(script, cc.TrackType.video, "fade", 2)
    for i in range(1, 8):
        kit.add_track(script, cc.TrackType.text, f"t{i}", i)
    kit.add_track(script, cc.TrackType.effect, "fx1", 0)
    kit.add_track(script, cc.TrackType.filter, "grade", 0)
    kit.add_track(script, cc.TrackType.audio, "music", 0)

    # ---------------- background: 2 klip sunset + Dissolve ----------------
    add_clip_v(script, "main", BANK / "slot_08.mp4", 0.0, SPLIT, src_start=14.0,
               kf_scale=[(0, 1.04), (SPLIT, 1.09)])
    add_clip_v(script, "main", BANK / "slot_05.mp4", SPLIT, END, src_start=1.5,
               kf_scale=[(0, 1.06), (END - SPLIT, 1.10)], transition=kit.T("叠化"), transition_dur=0.45 * SEC)

    # ---------------- overlay vignette + fade in/out ----------------
    add_img(script, "shade", shade, 0.0, END)
    add_img(script, "fade", black, 0.0, 0.5, kf_alpha=[(0, 1.0), (0.5, 0.0)])
    D2 = 0.7
    add_img(script, "fade", black, END - D2, END, kf_alpha=[(0, 0.0), (qsec(0.06, D2), 0.0), (qsec(D2, D2), 1.0)])

    # ---------------- kinetic typography ----------------
    A_END = 7.62

    def line(track, text, start, end, *, font, size, color, y, intro, intro_dur=0.45, outro=None, outro_dur=0.25,
             spacing=0):
        kw = dict(font_name=font, size=size, color=color, y=y, shadow=kit.SOFT_SHADOW_WIDE, intro=intro,
                  intro_dur=intro_dur * SEC, letter_spacing=spacing)
        if outro:
            kw["outro"] = outro
            kw["outro_dur"] = outro_dur * SEC
        return kit.add_text(script, track, text, start, end, **kw)

    # label atas
    line("t7", "a note for the new year", b[0], END, font=config.FONT_SANS, size=4.4, color=CREAM, y=0.335,
         intro="渐显", intro_dur=0.4, spacing=8)

    # Stanza A (clip sunset drive) — semua end 7.62 dgn outro 渐隐
    line("t1", "this year,", b[0], A_END, font=config.FONT_SANS, size=7.8, color=CREAM, y=0.125, intro="渐显",
         outro="渐隐")
    line("t2", "choose", b[3], A_END, font=config.FONT_SANS, size=11.5, color=kit.WHITE, y=0.02, intro="向上弹入",
         outro="渐隐")
    line("t3", "YOURSELF.", b[5], A_END, font=config.FONT_TITLE_SANS, size=31, color=kit.YELLOW, y=-0.105,
         intro="放大", intro_dur=0.5, outro="渐隐")
    line("t4", "not the version", b[8], A_END, font=config.FONT_SANS, size=7.8, color=kit.WHITE, y=-0.205,
         intro="向上滑动", outro="渐隐")
    line("t5", "they settled for.", b[10], A_END, font=config.FONT_SANS, size=7.8, color=kit.WHITE, y=-0.275,
         intro="渐显", outro="渐隐")

    # Stanza B (clip arch sunset) — mulai b13 (7.64) di beat
    line("t1", "you are allowed", SPLIT, END, font=config.FONT_SANS, size=8.2, color=CREAM, y=0.125,
         intro="向上滑动")
    line("t2", "to outgrow", b[15], END, font=config.FONT_SANS, size=11.5, color=kit.WHITE, y=0.02, intro="放大")
    line("t3", "old rooms,", b[17], END, font=config.FONT_SANS, size=9.2, color=kit.WHITE, y=-0.085, intro="渐显")
    line("t4", "old rules,", b[19], END, font=config.FONT_SANS, size=9.2, color=kit.WHITE, y=-0.155, intro="渐显")
    line("t5", "old versions of you.", b[21], END, font=config.FONT_SANS, size=8.6, color=kit.WHITE, y=-0.228,
         intro="向上滑动")
    line("t6", "START AGAIN.", b[23], END, font=config.FONT_TITLE_SANS, size=25, color=kit.YELLOW, y=-0.325,
         intro="放大", intro_dur=0.5)

    # ---------------- efek, filter, musik ----------------
    script.add_effect(cc.VideoSceneEffectType.Betamax, trange_seconds(0, end=END), "fx1")
    script.add_filter(cc.FilterType.冷蓝, trange_seconds(0, end=END), "grade", intensity=14)
    music = cc.AudioSegment(str(MUSIC), trange_seconds(0, duration=END), volume=0.85)
    music.add_fade("0.3s", "1.5s")
    script.add_segment(music, "music")

    script.save()
    p = Path(script.save_path)
    content = json.loads(p.read_text(encoding="utf-8"))

    # ---- patch transisi Dissolve (VectCut) ----
    trans = content["materials"]["transitions"]
    assert len(trans) == 1, len(trans)
    r = row("transisi", "Dissolve")
    trans[0].update({"name": r["nama_tampil"], "effect_id": r["effect_id"], "resource_id": r["resource_id"],
                     "is_overlap": True, "duration": int(round(r["durasi_default_detik"] * 1_000_000))})

    # ---- patch efek Grain (VectCut) ----
    effs = [m for m in content["materials"]["video_effects"] if m.get("type") == "video_effect"]
    assert len(effs) == 1, len(effs)
    rg = row("efek_video", "Grain")
    effs[0].update({"name": rg["nama_tampil"], "effect_id": rg["effect_id"], "resource_id": rg["resource_id"],
                    "adjust_params": adj_params(rg["params"])})

    p.write_text(json.dumps(content, ensure_ascii=False), encoding="utf-8")
    meta = {"draft": NAME, "duration": round(END, 3), "split": round(SPLIT, 3),
            "music": "Cinematic Piano - Aliaksei Yukhnevich (CapCut library, music_id 7448932770816509962)",
            "bpm": 109.1, "clips": ["slot_08 sunset drive 14.0-21.64", "slot_05 arch sunset 1.5-9.14"],
            "transition": "Dissolve @7.64", "effect": "Grain", "filter": "冷蓝 14%",
            "typography": ["渐显", "向上弹入", "放大", "向上滑动"], "fonts": ["Montserrat-Bold", "Anton", "Pacifico (unused)"]}
    (ROOT / "output" / "showcase3_video_meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    print("draft saved & patched:", p)
    print("SPLIT", round(SPLIT, 3), "END", round(END, 3))


if __name__ == "__main__":
    build()
