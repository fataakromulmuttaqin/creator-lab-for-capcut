"""Bangun draft showcase `ND-F Recap 2026 (SHOWCASE)` — recap kredit film beat-synced.

Menggabungkan semua yang sudah dipelajari:
- Pola 'Recap Kredit Film' (bedah video 27 Des 2026): hero klip + judul serif bertahap (Playfair/Pacifico,
  VectCutAPI) -> kartu strobo tahun (2 / 20 / 202 / 2026) -> montage 37 shot + kredit film bergulir kanan.
- Beat-sync dari file .beat CapCut (musik library CapCut 'Cinematic Piano - Aliaksei Yukhnevich'):
  potongan montage tepat di beat (grid pool 0.55 dtk), aksen di downbeat, PUNCAK di akhir (33-35 dtk).
- Transisi VectCutAPI: White Flash (strobe->montage), Light Beam (masuk PUNCAK).
- Efek VectCutAPI: Grain (0-end) + Leak 1 (32.30-33.85 film burn ke PUNCAK).
- Font VectCutAPI: PlayfairDisplay-Bold, Pacifico-Regular. Filter pyCapCut 冷蓝 18%.
- Audio: musik CapCut library lokal + fade in/out (alur audio UI terverifikasi).
- Export MP4 tanpa watermark lewat UI CapCut + QA tools/qa_mp4.py.
"""
import json
import sqlite3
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
from pycapcut import KeyframeProperty, SEC, trange_seconds  # noqa: E402
from factory import config, kit  # noqa: E402

DB = ROOT / "skill-pack" / "capcut-pro-editor" / "assets" / "capcut-aset-database" / "aset.db"
NAME = "ND-F Recap 2026 (SHOWCASE)"
BANK = ROOT / "assets_bank" / "nd_daily_vlog_city"
SHOW = ROOT / "assets_bank" / "_showcase"
MUSIC = ROOT / "assets_bank" / "_music" / "capcut_cinematic_piano_7448932770816509962.mp3"
BEAT = ROOT / "assets_bank" / "_music" / "capcut_cinematic_piano_7448932770816509962.beat"
PLAYFAIR_TTF = Path(r"C:\Users\asus_\AppData\Local\CapCut\User Data\Cache\effect\155387741\7dc783e1cc6be2ca8bd21a837b7bd0cc\PlayfairDisplay-Bold.ttf")

CREAM = (0.94, 0.90, 0.84)
YELLOW = (1.0, 0.86, 0.20)
INK = (0.055, 0.055, 0.065)


def _us(sec: float) -> int:
    return int(round(sec * SEC))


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
    return [{"default_value": p["nilai_default"], "max_value": p["nilai_max"], "min_value": p["nilai_min"],
             "name": p["nama"], "parameterIndex": i, "portIndex": 0, "value": p["nilai_default"]}
            for i, p in enumerate(params)]


def load_beats():
    d = json.loads(BEAT.read_text(encoding="utf-8"))
    return [t / 1000.0 for t in d["time"]], d["value"], d["energy"]


# ------------------------------------------------------------------ assets ----
def gen_assets(beats):
    SHOW.mkdir(parents=True, exist_ok=True)
    # 1) kartu strobo tahun: PIL render Playfair Bold besar
    specs = [("strobe_2.png", "2", CREAM, INK), ("strobe_20.png", "20", INK, CREAM),
             ("strobe_202.png", "202", CREAM, INK), ("strobe_2026.png", "2026", INK, CREAM)]
    for fn, txt, bg, fg in specs:
        im = Image.new("RGB", (1080, 1920), tuple(int(c * 255) for c in bg))
        d = ImageDraw.Draw(im)
        max_w, max_h = 820, 580
        size = 900
        while size > 60:
            f = ImageFont.truetype(str(PLAYFAIR_TTF), size)
            l, t, r, b = d.textbbox((0, 0), txt, font=f)
            if (r - l) <= max_w and (b - t) <= max_h:
                break
            size -= 10
        d.text((540, 960), txt, font=f, fill=tuple(int(c * 255) for c in fg), anchor="mm")
        im.save(SHOW / fn)

    # 2) gradien gelap sisi kanan (RGBA, transparan di kiri) untuk keterbacaan kredit
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    px = im.load()
    for x in range(1080):
        t = (x - 470) / (1080 - 470)
        if t <= 0:
            continue
        t = min(1.0, t)
        s = t * t * (3 - 2 * t)
        a = int(round((s ** 1.15) * 218))
        for y in range(1920):
            px[x, y] = (4, 5, 8, a)
    im.save(SHOW / "shade_right.png")
    # 2b) kartu hitam opak untuk fade-out penutup
    Image.new("RGB", (1080, 1920), (6, 6, 8)).save(SHOW / "fade_black.png")
    # 3) bingkai kosong kecil (penanda build)
    (SHOW / "asset_manifest.json").write_text(json.dumps({
        "strobe_beats": [round(b, 3) for b in beats[15:20]],
        "strobe_files": [s[0] for s in specs],
        "shade": "shade_right.png",
    }, indent=2), encoding="utf-8")


# ------------------------------------------------------------------ helpers ---
def qsec(t, dur):
    """Kuantisasi waktu keyframe ke batas frame 30fps (harus <= durasi klip)."""
    fr = int(round(t * 30))
    maxfr = max(0, int(round(dur * 30)) - 1)
    fr = max(0, min(fr, maxfr))
    return fr / 30.0


def qkf(points, dur):
    if not points:
        return points
    return [(qsec(t, dur), v) for t, v in points]


def add_shot(script, track, asset_path, start, end, *, src_start=0.0, volume=0.0,
             kf_scale=None, kf_x=None, kf_alpha=None, transition=None, transition_dur=None):
    mat = cc.VideoMaterial(str(asset_path)) if not isinstance(asset_path, cc.VideoMaterial) else asset_path
    dur = end - start
    src = None if src_start is None else trange_seconds(src_start, duration=dur)
    seg = cc.VideoSegment(mat, trange_seconds(start, end=end), source_timerange=src, volume=volume)
    kit._apply_kfs(seg, "uniform_scale", qkf(kf_scale, dur))
    kit._apply_kfs(seg, "position_x", qkf(kf_x, dur))
    kit._apply_kfs(seg, "alpha", qkf(kf_alpha, dur))
    if transition is not None:
        seg.add_transition(transition, duration=transition_dur)
    script.add_segment(seg, track)
    return seg


def build():
    beats, bval, ben = load_beats()
    gen_assets(beats)
    END = beats[67]           # 37.10 dtk (downbeat)
    T_HERO = beats[15]        # 8.73
    T_MONT = beats[19]        # 10.91
    LEAK = (32.30, 33.85)

    script = kit.create_draft(NAME)
    kit.add_track(script, cc.TrackType.video, "main", 0)
    kit.add_track(script, cc.TrackType.video, "shade", 1)
    kit.add_track(script, cc.TrackType.video, "fade", 2)
    for i, t in enumerate(("t1", "t2", "t3", "t4", "credits"), start=1):
        kit.add_track(script, cc.TrackType.text, t, i)
    kit.add_track(script, cc.TrackType.effect, "fx1", 0)
    kit.add_track(script, cc.TrackType.effect, "fx2", 1)
    kit.add_track(script, cc.TrackType.filter, "grade", 0)
    kit.add_track(script, cc.TrackType.audio, "music", 0)

    # ---------------- BABAK 1: hero + judul serif ----------------
    add_shot(script, "main", BANK / "slot_08.mp4", 0.0, T_HERO, src_start=6.0,
             kf_scale=[(0, 1.02), (T_HERO, 1.105)])
    kit.add_text(script, "t1", "AND WITH THAT,", 0.45, 2.16, font_name=config.FONT_SANS_BOLD, size=10.4,
                 color=CREAM, y=0.0, shadow=kit.SOFT_SHADOW_WIDE, intro="渐显", outro="渐隐",
                 intro_dur=0.35 * SEC, outro_dur=0.25 * SEC)
    kit.add_text(script, "t2", "The", 2.18, 8.24, font_name=config.FONT_SANS_BOLD, size=14.0,
                 color=CREAM, y=0.125, shadow=kit.SOFT_SHADOW_WIDE, intro="渐显", outro="渐隐",
                 intro_dur=0.4 * SEC, outro_dur=0.3 * SEC)
    kit.add_text(script, "t3", "2026 SEASON", 2.18, 8.24, font_name=config.FONT_SANS_BOLD, size=17.0,
                 color=kit.WHITE, y=-0.035, shadow=kit.SOFT_SHADOW_WIDE, intro="渐显", outro="渐隐",
                 intro_dur=0.4 * SEC, outro_dur=0.3 * SEC)
    kit.add_text(script, "t4", "COMES TO AN END", 4.36, 8.24, font_name=config.FONT_SANS_BOLD, size=11.8,
                 color=kit.WHITE, y=-0.185, shadow=kit.SOFT_SHADOW_WIDE, intro="渐显", outro="渐隐",
                 intro_dur=0.4 * SEC, outro_dur=0.3 * SEC)

    # ---------------- BABAK 2: strobo tahun (4 beat) ----------------
    strobe_files = ["strobe_2.png", "strobe_20.png", "strobe_202.png", "strobe_2026.png"]
    for i, fn in enumerate(strobe_files):
        kit.add_clip(script, "main", SHOW / fn, beats[15 + i], beats[16 + i])

    # ---------------- BABAK 3: montage 37 shot di beat + kredit ----------------
    rhythm = [
        [2, 1, 1], [1, 1, 1, 1], [2, 2], [1, 1, 1, 1],
        [1, 2, 1], [1, 1, 1, 1], [2, 1, 1], [1, 1, 1, 1],
        [1, 1, 2], [2, 2], [2, 1, 1], [2, 2],
    ]
    slots = []
    bi = 19
    for bar in rhythm:
        for c in bar:
            slots.append((bi, c))
            bi += c
    assert bi == 67, bi
    assert len(slots) == 37, len(slots)

    cycle = [1, 4, 3, 2, 5, 6, 0, 7, 8]
    final_clips = [0, 7, 6, 5, 4, 1, 8]   # 7 shot terakhir (30..36)
    clip_idx = [cycle[j % 9] if j < 30 else final_clips[j - 30] for j in range(37)]

    # durasi sumber (ffprobe sudah dicek): [10.13, 11.03, 15.29, 9.31, 5.95, 11.56, 36.18, 18.6, 43.99]
    ptr = [1.0, 1.2, 1.5, 1.0, 0.6, 1.2, 4.0, 2.0, 4.0]
    clip_dur = [10.13, 11.03, 15.29, 9.31, 5.95, 11.56, 36.18, 18.6, 43.99]

    transitions_at = {0: 0.3, 32: 0.4}   # shot index -> durasi transisi (detik)
    for j, (i0, c) in enumerate(slots):
        st, en = beats[i0], beats[i0 + c]
        dur = en - st
        k = clip_idx[j]
        s = ptr[k]
        if s + dur > clip_dur[k] - 0.15:
            s = 0.4
        ptr[k] = s + dur + 0.3
        zoom_in = (j % 2 == 0)
        kf_scale = [(0, 1.03), (dur, 1.075)] if zoom_in else [(0, 1.075), (dur, 1.03)]
        dx = 0.012 if (j % 4 < 2) else -0.012
        kf_x = [(0, -dx if zoom_in else dx), (dur, dx if zoom_in else -dx)]
        kw = {}
        if j in transitions_at:
            kw["transition"] = kit.T("叠化")
            kw["transition_dur"] = transitions_at[j] * SEC
        if j == 36:  # shot terakhir: tanpa kf_alpha (KFTypeAlpha di klip ini bikin blank di CapCut 10.1);
            pass     # fade-to-black ditangani klip hitam overlay di track "fade"
        add_shot(script, "main", BANK / f"slot_{k:02d}.mp4", st, en, src_start=s, volume=0.0,
                 kf_scale=kf_scale, kf_x=kf_x, **kw)

    # shade kanan (gradien gelap) di atas video, muncul saat montage
    D = END - T_MONT
    kit.add_clip(script, "shade", SHOW / "shade_right.png", T_MONT, END,
                 kf_alpha=[(0, 0.0), (qsec(0.5, D), 1.0), (qsec(D - 0.9, D), 1.0), (qsec(D, D), 0.0)])

    # fade-out penutup: kartu hitam overlay dengan alpha 0 -> 1 di 0.65 dtk terakhir
    D2 = 0.68
    kit.add_clip(script, "fade", SHOW / "fade_black.png", END - D2, END,
                 kf_alpha=[(0, 0.0), (qsec(0.06, D2), 0.0), (qsec(D2, D2), 1.0)])

    # ---------------- kredit bergulir (1 text block, keyframe position_y) ----------------
    CREDIT_LINES = [
        ("THE END OF 2026", "title"),
        ("", "blank"),
        ("An unforgettable story", "sub"),
        ("", "blank"),
        ("Directed by", "role"), ("@Your Name", "name"),
        ("Starring", "role"), ("Braver than you think", "name"),
        ("Cinematography", "role"), ("Ordinary mornings", "name"),
        ("Original Score", "role"), ("The one that got away", "name"),
        ("Edited & Produced by", "role"), ("Late nights", "name"),
        ("Production Design", "role"), ("A room full of plants", "name"),
        ("Special Effects", "role"), ("Overthinking", "name"),
        ("Color Grading", "role"), ("Golden hour, untouched", "name"),
        ("Sound Design", "role"), ("Rain on the window", "name"),
        ("Executive Producer", "role"), ("Your future self", "name"),
        ("Special Thanks", "role"), ("Everyone who stayed", "name"),
        ("", "blank"),
        ("Next Chapter: 2027", "yellow"),
        ("Thank you, 2026.", "body"),
        ("Welcome, 2027!", "body"),
    ]
    full_text = "\n".join(t for t, _ in CREDIT_LINES)
    seg = kit.add_text(script, "credits", full_text, T_MONT, END, font_name=config.FONT_SANS, size=4.0,
                       color=CREAM, align=1, x=0.525, y=0.0, shadow=kit.SOFT_SHADOW, auto_wrapping=True,
                       max_line_width=0.36, line_spacing=0)
    # CapCut: position_y positif = naik. Mulai di bawah layar (-1.85) -> selesai di atas layar (+1.90)
    seg.add_keyframe(KeyframeProperty.position_y, 0, -1.85)
    seg.add_keyframe(KeyframeProperty.position_y, _us(qsec(D, D)), 1.90)

    # ---------------- efek, filter, musik ----------------
    script.add_effect(cc.VideoSceneEffectType.Betamax, trange_seconds(0, end=END), "fx1")
    script.add_effect(cc.VideoSceneEffectType.Betamax, trange_seconds(LEAK[0], end=LEAK[1]), "fx2")
    script.add_filter(cc.FilterType.冷蓝, trange_seconds(0, end=END), "grade", intensity=18)
    music = cc.AudioSegment(str(MUSIC), trange_seconds(0, duration=END), volume=0.85)
    music.add_fade("0.35s", "1.5s")
    script.add_segment(music, "music")

    script.save()
    p = Path(script.save_path)
    content = json.loads(p.read_text(encoding="utf-8"))

    # ---------------- patch VectCutAPI: transisi ----------------
    trans = content["materials"]["transitions"]
    assert len(trans) == 2, len(trans)
    for mat, rowname in zip(trans, ["White_Flash", "Light_Beam"]):
        r = row("transisi", rowname)
        mat.update({"name": r["nama_tampil"], "effect_id": r["effect_id"], "resource_id": r["resource_id"],
                    "is_overlap": True, "duration": int(round(r["durasi_default_detik"] * 1_000_000))})

    # ---------------- patch VectCutAPI: efek ----------------
    effs = [m for m in content["materials"]["video_effects"] if m.get("type") == "video_effect"]
    assert len(effs) == 2, len(effs)
    for mat, r in zip(effs, [row("efek_video", "Grain"), row("efek_video", "Leak_1")]):
        mat.update({"name": r["nama_tampil"], "effect_id": r["effect_id"], "resource_id": r["resource_id"],
                    "adjust_params": adj_params(r["params"])})

    # ---------------- patch VectCutAPI: font judul ----------------
    f_playfair = row("font", "PlayfairDisplay_Bold")
    f_pacifico = row("font", "Pacifico_Regular")
    title_fonts = {
        "AND WITH THAT,": f_playfair,
        "The": f_pacifico,
        "2026 SEASON": f_playfair,
        "COMES TO AN END": f_playfair,
    }
    hit = 0
    for t in content["materials"]["texts"]:
        c = json.loads(t["content"])
        txt = c.get("text", "")
        if txt in title_fonts:
            f = title_fonts[txt]
            c["styles"][0]["font"] = {"id": f["resource_id"], "path": "D:"}
            t["content"] = json.dumps(c, ensure_ascii=False)
            hit += 1
    assert hit == 4, hit

    # ---------------- patch multi-style kredit ----------------
    def with_solid(st, color):
        st = json.loads(json.dumps(st))
        st["fill"]["content"]["solid"]["color"] = list(color)
        st["fill"]["alpha"] = 1.0
        return st

    for t in content["materials"]["texts"]:
        c = json.loads(t["content"])
        if c.get("text", "").startswith("THE END OF 2026"):
            base = c["styles"][0]
            styles = []
            cur = 0
            for i, (line, kind) in enumerate(CREDIT_LINES):
                ln = len(line) + (1 if i < len(CREDIT_LINES) - 1 else 0)
                if ln <= 0:
                    continue
                if kind == "title":
                    s = with_solid(base, YELLOW); s["size"] = 6.4
                elif kind == "sub":
                    s = with_solid(base, CREAM); s["size"] = 4.3; s["italic"] = True
                elif kind == "role":
                    s = with_solid(base, (0.82, 0.82, 0.85)); s["size"] = 3.4
                elif kind == "name":
                    s = with_solid(base, kit.WHITE); s["size"] = 4.3
                elif kind == "yellow":
                    s = with_solid(base, YELLOW); s["size"] = 4.3
                else:
                    s = with_solid(base, CREAM); s["size"] = 4.1
                s["range"] = [cur, cur + ln]
                styles.append(s)
                cur += ln
            assert cur == len(c["text"]), (cur, len(c["text"]))
            c["styles"] = styles
            t["content"] = json.dumps(c, ensure_ascii=False)
            print("credits styles:", len(styles), "chars", cur)

    p.write_text(json.dumps(content, ensure_ascii=False), encoding="utf-8")

    out = ROOT / "output"
    out.mkdir(exist_ok=True)
    meta = {"draft": NAME, "duration": round(END, 3), "music": "Cinematic Piano - Aliaksei Yukhnevich (CapCut library, music_id 7448932770816509962)",
            "bpm": 109.1, "beats_used": [0, 15, 19, 67], "shoot_shots": 37, "transitions": ["White Flash", "Light Beam"],
            "effects": ["Grain", f"Leak 1 ({LEAK[0]}-{LEAK[1]})"], "fonts": ["PlayfairDisplay-Bold", "Pacifico-Regular"],
            "filter": "冷蓝 18%", "watermark": "none (Pro export)"}
    (out / "showcase_video_meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    print("draft saved & patched:", p)
    print("END:", round(END, 3), "T_HERO:", round(T_HERO, 3), "T_MONT:", round(T_MONT, 3))


if __name__ == "__main__":
    build()
