"""Bangun draft 'ND-A Daily Vlog (BEST)' — versi terbaik Daily Vlog:

- footage Pexels asli (assets_bank/nd_daily_vlog_city)
- transisi VectCutAPI terverifikasi: Woosh, Dissolve, Light Beam, Dissolve
- efek VectCutAPI terverifikasi: Grain (0-21 dtk) + Leak 1 (accent 17.85-19.40, di klip malam)
- font penutup VectCutAPI PlayfairDisplay-Bold
- filter 冷蓝 (pyCapCut) 18%
- musik: Mixkit "The Journey" (Ahjay Stelino, Mixkit Free License) + fade in/out; audio klip dikecilkan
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
from pycapcut import SEC  # noqa: E402
from factory import config, kit, media  # noqa: E402

DB = ROOT / "skill-pack" / "capcut-pro-editor" / "assets" / "capcut-aset-database" / "aset.db"
DRAFT = "ND-A Daily Vlog (BEST)"
MUSIC = config.BANK_DIR / "_music" / "mixkit_the_journey_79.mp3"
DUR = 21.0


def row(kategori, nama_enum):
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    r = con.execute("SELECT * FROM aset WHERE kategori=? AND nama_enum=? AND sumber='vectcutapi-capcut'",
                    (kategori, nama_enum)).fetchone()
    if r is None:
        raise KeyError(f"{kategori}/{nama_enum} tidak ada di database")
    d = dict(r)
    d["params"] = [dict(x) for x in con.execute(
        "SELECT nama, nilai_default, nilai_min, nilai_max FROM param_aset WHERE aset_id=? ORDER BY rowid", (d["id"],))]
    con.close()
    return d


def adj_params(params):
    out = []
    for i, p in enumerate(params):
        out.append({"default_value": p["nilai_default"], "max_value": p["nilai_max"], "min_value": p["nilai_min"],
                    "name": p["nama"], "parameterIndex": i, "portIndex": 0, "value": p["nilai_default"]})
    return out


def caption(script, track, text, start, end, **kw):
    opts = dict(y=-0.44, x=-0.40, size=6.2, intro="渐显", outro="渐隐")
    opts.update(kw)
    return kit.add_text(script, track, text, start, end, font_name=config.FONT_SANS, color=kit.WHITE,
                        align=1, shadow=kit.CAPTION_SHADOW, intro_dur=0.25 * SEC, outro_dur=0.2 * SEC, **opts)


def build():
    a = [media.slot_asset("nd_daily_vlog_city", i, p, l) for i, (p, l) in enumerate([
        ("city", "OPENING"), ("morning", "COFFEE"), ("work", "ON MY WAY"), ("city", "CITY WALK"),
        ("detail", "LITTLE THINGS"), ("golden", "GOLDEN HOUR"), ("dusk", "DUSK"), ("night", "NIGHT"),
        ("ending", "HOME")])]

    script = cc.DraftFolder(str(config.DRAFTS_DIR)).create_draft(DRAFT, 1080, 1920, allow_replace=True)
    script.add_track(cc.TrackType.video, "main", relative_index=0)
    for i, track in enumerate(("title", "sub", "caption", "close"), start=1):
        script.add_track(cc.TrackType.text, track, relative_index=i)
    script.add_track(cc.TrackType.effect, "fx1", relative_index=0)
    script.add_track(cc.TrackType.effect, "fx2", relative_index=1)
    script.add_track(cc.TrackType.filter, "grade", relative_index=0)
    script.add_track(cc.TrackType.audio, "music")

    clip_vol = 0.22  # kecilkan suara asli klip supaya musik dominan

    # opening hook + title (0.00-2.40)
    s = kit.add_clip(script, "main", a[0], 0.0, 2.4, kf_scale=[(0, 1.15), (0.4, 1.0), (2.4, 1.03)])
    s.volume = clip_vol
    kit.add_text(script, "title", "DAILY VLOG", 0.45, 2.4, font_name=config.FONT_TITLE_CONDENSED, size=38,
                 color=kit.WHITE, y=0.12, shadow=kit.SOFT_SHADOW_WIDE, intro="渐显", outro="渐隐",
                 intro_dur=0.4 * SEC, outro_dur=0.3 * SEC)
    kit.add_text(script, "sub", "moments in life", 0.75, 2.4, font_name=config.FONT_SANS, size=9.6,
                 color=kit.CREAM, y=-0.04, shadow=kit.CAPTION_SHADOW, intro="渐显", outro="渐隐",
                 intro_dur=0.4 * SEC, outro_dur=0.3 * SEC)

    # slot 1 (2.40-4.90) -> Woosh at 4.90
    s = kit.add_clip(script, "main", a[1], 2.4, 4.9, kf_scale=[(0, 1.0), (2.5, 1.06)], kf_x=[(0, 0.0), (2.5, 0.028)],
                     transition=kit.T("抖动"), transition_dur=0.3 * SEC)
    s.volume = clip_vol
    caption(script, "caption", "07:12 am", 2.6, 4.8)

    # slot 2 (4.90-7.40)
    s = kit.add_clip(script, "main", a[2], 4.9, 7.4, kf_scale=[(0, 1.04), (2.5, 1.0)])
    s.volume = clip_vol
    caption(script, "caption", "on my way", 5.1, 7.3)

    # slot 3 (7.40-9.90) -> Dissolve at 9.90 (+ Leak 1 accent)
    s = kit.add_clip(script, "main", a[3], 7.4, 9.9, kf_scale=[(0, 1.0), (1.0, 1.06), (2.5, 1.04)],
                     transition=kit.T("叠化"), transition_dur=0.3 * SEC)
    s.volume = clip_vol

    # slot 4 (9.90-12.40)
    s = kit.add_clip(script, "main", a[4], 9.9, 12.4, kf_scale=[(0, 1.08), (2.5, 1.0)])
    s.volume = clip_vol
    caption(script, "caption", "little things", 10.1, 12.3)

    # slot 5 (12.40-14.90)
    s = kit.add_clip(script, "main", a[5], 12.4, 14.9, kf_scale=[(0, 1.08), (2.5, 1.02)])
    s.volume = clip_vol

    # slot 6 (14.90-17.40) -> Light Beam at 17.40
    s = kit.add_clip(script, "main", a[6], 14.9, 17.4, kf_scale=[(0, 1.0), (2.5, 1.05)],
                     transition=kit.T("叠化"), transition_dur=0.4 * SEC)
    s.volume = clip_vol
    caption(script, "caption", "golden hour", 15.1, 17.3)

    # slot 7 (17.40-19.40) -> Dissolve into closing at 19.40
    s = kit.add_clip(script, "main", a[7], 17.4, 19.4, kf_scale=[(0, 1.0), (2.0, 1.04)],
                     transition=kit.T("叠化"), transition_dur=0.4 * SEC)
    s.volume = clip_vol

    # closing (19.40-21.00) fade to black
    s = kit.add_clip(script, "main", a[8], 19.4, 21.0, kf_scale=[(0, 1.04), (1.6, 1.0)],
                     kf_alpha=[(0, 1.0), (1.2, 1.0), (1.6, 0.0)])
    s.volume = clip_vol
    kit.add_text(script, "close", "thank you for everything", 19.6, 21.0, font_name=config.FONT_SERIF_ITALIC,
                 size=11.5, color=kit.WHITE, y=-0.03, shadow=kit.SOFT_SHADOW, intro="渐显", intro_dur=0.5 * SEC)
    caption(script, "sub", "see you tomorrow", 19.9, 21.0, y=-0.19, size=8.0, intro="渐显", outro=None, x=0.0)

    # efek VectCut (placeholder pyCapCut dulu): Grain full + Leak 1 accent di malam hari
    script.add_effect(cc.VideoSceneEffectType.Betamax, cc.trange_seconds(0, end=DUR), "fx1")
    script.add_effect(cc.VideoSceneEffectType.Betamax, cc.trange_seconds(17.85, end=19.4), "fx2")
    # filter grade pyCapCut
    script.add_filter(cc.FilterType.冷蓝, cc.trange_seconds(0, end=DUR), "grade", intensity=18)

    # musik (Mixkit The Journey)
    music = cc.AudioSegment(str(MUSIC), cc.trange_seconds(0, duration=DUR), volume=0.82)
    music.add_fade("0.35s", "1.4s")
    script.add_segment(music, "music")

    script.save()
    print("draft saved:", script.save_path)

    # ---------- patch ke aset VectCutAPI terverifikasi ----------
    p = Path(script.save_path)
    content = json.loads(p.read_text(encoding="utf-8"))

    # 1) transisi: Woosh, Dissolve, Light Beam, Dissolve
    trans = content["materials"]["transitions"]
    assert len(trans) == 4, len(trans)
    for mat, rowname in zip(trans, ["Woosh", "Dissolve", "Light_Beam", "Dissolve"]):
        r = row("transisi", rowname)
        mat.update({"name": r["nama_tampil"], "effect_id": r["effect_id"], "resource_id": r["resource_id"],
                    "is_overlap": True})

    # 2) efek: Grain + Leak 1
    effs = [m for m in content["materials"]["video_effects"] if m.get("type") == "video_effect"]
    assert len(effs) == 2, len(effs)
    for mat, r in zip(effs, [row("efek_video", "Grain"), row("efek_video", "Leak_1")]):
        mat.update({"name": r["nama_tampil"], "effect_id": r["effect_id"], "resource_id": r["resource_id"],
                    "adjust_params": adj_params(r["params"])})

    # 3) font penutup -> VectCut PlayfairDisplay-Bold
    frow = row("font", "PlayfairDisplay_Bold")
    texts = content["materials"]["texts"]
    hit = 0
    for t in texts:
        c = json.loads(t["content"])
        if c.get("text", "").startswith("thank you for everything"):
            c["styles"][0]["font"] = {"id": frow["resource_id"], "path": "D:"}
            t["content"] = json.dumps(c, ensure_ascii=False)
            hit += 1
    assert hit == 1, hit

    p.write_text(json.dumps(content, ensure_ascii=False), encoding="utf-8")

    # meta/catatan build
    out = ROOT / "output"
    out.mkdir(exist_ok=True)
    meta = {"draft": DRAFT, "duration": DUR, "footage": "assets_bank/nd_daily_vlog_city (Pexels)",
            "transitions": ["Woosh", "Dissolve", "Light Beam", "Dissolve"],
            "effects": ["Grain (0-21s)", "Leak 1 (17.85-19.4s)"], "font_closing": "PlayfairDisplay-Bold (VectCut)",
            "filter": "冷蓝 18%", "music": "Mixkit - The Journey (Ahjay Stelino) - Mixkit Free License"}
    (out / "best_video_meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    print("patched VectCut assets OK")


if __name__ == "__main__":
    build()
