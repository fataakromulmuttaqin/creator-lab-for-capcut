"""ND-K Save The Moment — template minimal aesthetic (hasil belajar tab Creator Lab for CapCuttes: 1-5 klip, judul emosional
serif+script, banyak uses) + lagu baru CapCut library 'Aesthetic Music for Café' (125 BPM, 4/4)."""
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
NAME = "ND-K Save The Moment"
BANK = ROOT / "assets_bank" / "nd_daily_vlog_city"
SHOW1 = ROOT / "assets_bank" / "_showcase"
TMP = ROOT / "assets_bank" / "_savethemoment"
MUSIC = ROOT / "assets_bank" / "_music" / "capcut_cafe_aesthetic_7369849943040657409.mp3"
BEAT = ROOT / "assets_bank" / "_music" / "capcut_cafe_aesthetic_7369849943040657409.beat"
PAC_TTF = r"C:\Users\asus_\AppData\Local\CapCut\User Data\Cache\effect\149842155\1416d2ec4431154045a8e6eff0df0a52\Pacifico-Regular.ttf"
PF_BOLD_TTF = r"C:\Users\asus_\AppData\Local\CapCut\User Data\Cache\effect\155387741\7dc783e1cc6be2ca8bd21a837b7bd0cc\PlayfairDisplay-Bold.ttf"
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


def add_clip(script, track, path, st, en, src, kf_scale=None, transition=None, t_dur=None):
    dur = en - st
    seg = cc.VideoSegment(cc.VideoMaterial(str(path)), cc.trange_seconds(st, end=en),
                          source_timerange=cc.trange_seconds(src, duration=dur), volume=0.0)
    if kf_scale:
        kit._apply_kfs(seg, "uniform_scale", [(qsec(t, dur), v) for t, v in kf_scale])
    if transition is not None:
        seg.add_transition(transition, duration=t_dur)
    script.add_segment(seg, track)
    return seg


def gen_cover():
    TMP.mkdir(parents=True, exist_ok=True)
    p = TMP / "frame.jpg"
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-ss", "3.0", "-i", str(BANK / "slot_05.mp4"),
                    "-frames:v", "1", "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920",
                    "-q:v", "2", str(p)], check=True)
    cv = Image.open(p).convert("RGBA")
    ov = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    for y in range(1920):
        a = int(max(0.0, 0.52 - abs(y - 980) / 1050.0) * 255)
        if a > 0:
            d.line([(0, y), (1080, y)], fill=(6, 8, 14, a))
    cv = Image.alpha_composite(cv, ov).convert("RGB")
    dr = ImageDraw.Draw(cv)
    f_script = ImageFont.truetype(PAC_TTF, 118)
    f_serif = ImageFont.truetype(PF_BOLD_TTF, 230)
    dr.text((540, 880), "save the", font=f_script, fill=(245, 238, 226), anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0))
    dr.text((540, 1040), "moment", font=f_serif, fill=(255, 255, 255), anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0))
    out = TMP / "cover.jpg"
    cv.save(out, quality=93)
    return out


def build():
    b = [t / 1000.0 for t in json.loads(BEAT.read_text(encoding="utf-8"))["time"]]
    END = b[32]  # downbeat 8 bar (~15.4 dtk)
    cover = gen_cover()

    script = kit.create_draft(NAME)
    kit.add_track(script, cc.TrackType.video, "main", 0)
    kit.add_track(script, cc.TrackType.video, "fade", 1)
    kit.add_track(script, cc.TrackType.text, "t1", 1)
    kit.add_track(script, cc.TrackType.text, "t2", 2)
    kit.add_track(script, cc.TrackType.effect, "fx1", 0)
    kit.add_track(script, cc.TrackType.filter, "grade", 0)
    kit.add_track(script, cc.TrackType.audio, "music", 0)

    # 4 klip x 2 bar (8 beat), dissolve lembut di tiap batas (downbeat)
    bars = [(0, 8), (8, 16), (16, 24), (24, 32)]
    clips = [("slot_01.mp4", 2.0, [(0, 1.03), (1, 1.10)]),
             ("slot_04.mp4", 0.8, [(0, 1.10), (1, 1.03)]),
             ("slot_05.mp4", 2.0, [(0, 1.03), (1, 1.10)]),
             ("slot_08.mp4", 10.0, [(0, 1.10), (1, 1.03)])]
    trans_order = []
    for k, (b0, b1) in enumerate(bars):
        st, en = b[b0], b[b1]
        dur = en - st
        fn, src, kf = clips[k]
        ks = [(0, kf[0][1]), (dur, kf[1][1])]
        kw = {}
        if k > 0:
            kw = dict(transition=kit.T("叠化"), t_dur=0.4 * SEC)
            trans_order.append("Dissolve")
        add_clip(script, "main", BANK / fn, st, en, src, kf_scale=ks, **kw)

    D2 = 0.68
    seg = cc.VideoSegment(cc.VideoMaterial(str(SHOW1 / "fade_black.png")), cc.trange_seconds(END - D2, end=END))
    kit._apply_kfs(seg, "alpha", [(0, 0.0), (qsec(0.06, D2), 0.0), (qsec(D2, D2), 1.0)])
    script.add_segment(seg, "fade")

    # ---- teks (serif + script) di beat, 2 track ----
    def T(trk, text, t0, t1, *, font_name, size, color, y, intro="渐显", outro="渐隐", idur=0.45, odur=0.25, spacing=0):
        kw = dict(font_name=font_name, size=size, color=color, y=y, shadow=kit.SOFT_SHADOW_WIDE,
                  intro=intro, intro_dur=idur * SEC, letter_spacing=spacing)
        if outro:
            kw.update(outro=outro, outro_dur=odur * SEC)
        return kit.add_text(script, trk, text, t0, t1, **kw)

    T("t1", "save the", b[2], b[8], font_name=config.FONT_SANS_BOLD, size=14, color=CREAM, y=0.095, idur=0.5)
    T("t2", "moment", b[3], b[8], font_name=config.FONT_SANS_BOLD, size=23, color=kit.WHITE, y=-0.035, idur=0.5)
    T("t1", "the little things", b[8], b[16], font_name=config.FONT_SANS, size=5.4, color=CREAM, y=0.015, spacing=6)
    T("t2", "are everything.", b[12], b[16], font_name=config.FONT_SANS_BOLD, size=15, color=kit.WHITE, y=-0.05, idur=0.5)
    T("t1", "you were here.", b[16], b[24], font_name=config.FONT_SANS_BOLD, size=16.5, color=kit.WHITE, y=0.03, idur=0.5)
    T("t2", "and that's enough.", b[20], b[24], font_name=config.FONT_SANS_BOLD, size=12.5, color=CREAM, y=-0.05, idur=0.5)
    T("t1", "keep this one.", b[24], END, font_name=config.FONT_SANS_BOLD, size=16, color=kit.WHITE, y=0.02, idur=0.5, outro=None)
    T("t2", "a video by @Your Name", b[28], END, font_name=config.FONT_SANS, size=4.3, color=CREAM, y=-0.065, idur=0.4, outro=None, spacing=4)

    script.add_effect(cc.VideoSceneEffectType.Betamax, trange_seconds(0, end=END), "fx1")
    script.add_filter(cc.FilterType.温柔, trange_seconds(0, end=END), "grade", intensity=16)
    music = cc.AudioSegment(str(MUSIC), trange_seconds(0, duration=END), volume=0.85)
    music.add_fade("0.3s", "1.4s")
    script.add_segment(music, "music")

    script.save()
    p = Path(script.save_path)
    content = json.loads(p.read_text(encoding="utf-8"))

    # patch transisi Dissolve (3x)
    trans = content["materials"]["transitions"]
    assert len(trans) == 3, len(trans)
    r = row("transisi", "Dissolve")
    for mat in trans:
        mat.update({"name": r["nama_tampil"], "effect_id": r["effect_id"], "resource_id": r["resource_id"],
                    "is_overlap": True, "duration": 0.4 * 1000000})

    effs = [m for m in content["materials"]["video_effects"] if m.get("type") == "video_effect"]
    assert len(effs) == 1
    rg = row("efek_video", "Grain")
    effs[0].update({"name": rg["nama_tampil"], "effect_id": rg["effect_id"], "resource_id": rg["resource_id"],
                    "adjust_params": adj_params(rg["params"])})

    # patch font: Playfair Bold & Pacifico
    f_pf = row("font", "PlayfairDisplay_Bold")
    f_pac = row("font", "Pacifico_Regular")
    fonts = {"moment": f_pf, "the little things": None, "are everything.": f_pf, "you were here.": f_pf,
             "keep this one.": f_pf, "save the": f_pac, "and that's enough.": f_pac}
    hit = 0
    for t in content["materials"]["texts"]:
        c = json.loads(t["content"])
        txt = c.get("text", "")
        if txt in fonts and fonts[txt] is not None:
            c["styles"][0]["font"] = {"id": fonts[txt]["resource_id"], "path": "D:"}
            t["content"] = json.dumps(c, ensure_ascii=False)
            hit += 1
    assert hit == 6, hit

    p.write_text(json.dumps(content, ensure_ascii=False), encoding="utf-8")
    import shutil
    shutil.copy2(cover, p.parent / "draft_cover.jpg")
    (ROOT / "output").mkdir(exist_ok=True)
    shutil.copy2(cover, ROOT / "output" / "SAVE_THE_MOMENT_NDK_cover.jpg")
    meta = {"draft": NAME, "duration": round(END, 3), "music": "Aesthetic Music for Café (CapCut library, music_id 7369849943040657409, 125 BPM)",
            "clips": ["slot_01 coffee shadow", "slot_04 flatlay book", "slot_05 arch sunset", "slot_08 sunset drive"],
            "style": "minimal aesthetic 4 klip x 2 bar, Dissolve, serif Playfair + script Pacifico, 温柔 16%, Grain",
            "cover": "output/SAVE_THE_MOMENT_NDK_cover.jpg"}
    (ROOT / "output" / "save_the_moment_meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    print("draft saved & patched:", p, "| END", round(END, 3))


if __name__ == "__main__":
    build()
