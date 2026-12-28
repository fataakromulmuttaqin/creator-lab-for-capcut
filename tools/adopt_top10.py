"""Adopsi 10 style dari zip `capcut-drafts-10-style.zip` (folder hasil ekstrak `capcut-drafts/top10`) menjadi:
- `produk/top10-styles.json`  (resep untuk build_theme_assets.py → theme-assets.json)
- `creator_lab/themes/top10_<slug>.json` (ThemeSpec untuk T1 plan)

Jalankan:  python tools/adopt_top10.py [<folder-top10-hasil-ekstrak>]
"""
from __future__ import annotations

import json
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "skill-pack" / "capcut-pro-editor" / "assets" / "capcut-aset-database" / "aset.db"
OUT_JSON = ROOT / "produk" / "top10-styles.json"
THEMES = ROOT / "creator_lab" / "themes"
MONT = "7415664293070343429"
MUSIK_PIANO = {"judul": "Cinematic Piano", "music_id": "7448932770816509962", "bpm": 109.1}
MUSIK_VLOG = {"judul": "Happy Daily Vlog Traveling Folk Indie Acoustic Inspiring", "music_id": "7377879412664240140", "bpm": 109.1}

NAMES = {
    "will-be-fine": ("Will Be Fine", "warm", MUSIK_PIANO, "piano lembut / ambient"),
    "save-the-moment": ("Save The Moment", "warm", MUSIK_PIANO, "dreamy piano (Cute/Dreamy)"),
    "love-miss-you": ("Love Miss You", "warm", MUSIK_PIANO, "piano romantis/melankolis"),
    "birthday-scroll-frame": ("Birthday Scroll Frame", "warm", MUSIK_PIANO, "music box / cute birthday"),
    "aesthetic-cinema": ("Aesthetic Cinema", "cool", MUSIK_PIANO, "ambient piano gelap (Cinematic)"),
    "travel-moments-script": ("Travel Moments Script", "warm", MUSIK_VLOG, "travel / indie cerah"),
    "cute-couple": ("Cute Couple", "warm", MUSIK_PIANO, "piano romantis hangat"),
    "and-with-that-the-season-ends": ("Season Ends", "neutral", MUSIK_PIANO, "piano emosional akhir tahun"),
    "velocity-photo-beat": ("Velocity Photo Beat", "cool", MUSIK_VLOG, "phonk / beat drop"),
    "monthly-photo-dump-grid": ("Monthly Photo Dump Grid", "neutral", MUSIK_VLOG, "indie cerah"),
}


def _load_maps():
    con = sqlite3.connect(DB)
    by_id = {}
    for r in con.execute("SELECT resource_id, nama_enum, nama_tampil, kategori FROM aset WHERE resource_id<>''"):
        by_id.setdefault(r[0], {"enum": r[1], "tampil": r[2], "kat": r[3]})
    for r in con.execute("SELECT resource_id, nama, nama_file, kategori FROM katalog_live WHERE resource_id<>''"):
        by_id.setdefault(r[0], {"enum": r[1], "tampil": r[1], "kat": r[3]})
    con.close()
    return by_id


def _kf(seg, prop):
    for k in seg.get("common_keyframes", []) or []:
        if k.get("property_type") == prop:
            vals = [p["values"][0] for p in k.get("keyframe_list", [])]
            return vals
    return None


def _pair(vals):
    if not vals:
        return None
    if len(vals) >= 2:
        return [vals[0], vals[-1]]
    return [vals[0], vals[0]]


def _uniq(seq):
    out = []
    for x in seq:
        if x not in out:
            out.append(x)
    return out


def main():
    src = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(
        r"C:\Users\asus_\AppData\Local\Temp\opencode\capcut-top10\capcut-drafts\top10")
    by_id = _load_maps()
    styles = {}
    for d in sorted(p for p in src.iterdir() if p.is_dir()):
        if not d.name[:2].isdigit():
            continue
        num, _, raw = d.name.partition("-")
        slug = raw.replace("-", "_")
        c = json.loads((d / "draft_content.json").read_text(encoding="utf-8"))
        m = c["materials"]
        dur = round(c["duration"] / 1e6, 2)
        track = next(t for t in c["tracks"] if t["type"] == "video" and t["name"] == "utama")
        segs = track["segments"]
        is_grid = any(t.get("name", "").startswith("grid-") for t in c["tracks"])
        n_grid = sum(1 for t in c["tracks"] if t.get("name", "").startswith("grid-"))
        slots = n_grid if is_grid else len(segs)
        slot_detik = round(dur / slots, 2) if slots else 3.0

        # transitions
        trans = _uniq([t.get("name") for t in m.get("transitions", []) if t.get("name")])
        # filter
        flt = next((e for e in m.get("effects", []) if e.get("type") == "filter"), None)
        filter_val = round(float(flt.get("value", 0.6)) * 100) if flt else 15
        # effects
        fx_names = _uniq([e.get("name") for e in m.get("video_effects", []) if e.get("name")])
        # texts
        texts = []
        for t in m.get("texts", []):
            cc = json.loads(t.get("content") or "{}")
            st = (cc.get("styles") or [{}])[0]
            texts.append({"text": cc.get("text", ""), "size": st.get("size"), "fid": (st.get("font") or {}).get("id")})
        judul = next((x for x in texts if (x["size"] or 0) >= 14), None)
        sub = next((x for x in texts if (x["size"] or 0) == 11), None)
        caps = [x["text"] for x in texts if (x["size"] or 0) == 8 and x["text"] != (sub or {}).get("text")]
        if is_grid:
            caps = []
            # utk grid: teks size 8 "16 little moments" = subjudul kecil, bukan caption
        disp = (judul or {}).get("fid") or MONT
        disp_name = (by_id.get(disp) or {}).get("enum") or disp
        # gerak klip (dari main track)
        keys = ("KFTypeScaleX", "KFTypePositionY", "KFTypePositionX", "KFTypeRotation")
        gerak = {}
        for k in keys:
            pairs = []
            for sg in segs[:4]:
                pr = _pair(_kf(sg, k))
                if pr and pr not in pairs:
                    pairs.append(pr)
            if pairs:
                gerak[{"KFTypeScaleX": "scale", "KFTypePositionY": "posy", "KFTypePositionX": "posx",
                       "KFTypeRotation": "rot"}[k]] = pairs[0] if len(pairs) == 1 else pairs
        # animasi teks
        allkf = []
        for t in c["tracks"]:
            if t["type"] != "text":
                continue
            for sg in t["segments"]:
                for k in sg.get("common_keyframes", []) or []:
                    allkf.append(k.get("property_type"))
        if "KFTypeRotation" in allkf:
            anim = "tilt"
        elif "KFTypeScaleX" in allkf:
            anim = "pop"
        elif "KFTypePositionY" in allkf:
            anim = "slide"
        else:
            anim = "fade"

        nama, mood, musik, musik_note = NAMES.get(raw, (raw.replace("-", " ").title(), "warm", MUSIK_PIANO, ""))
        key = "top10_" + slug
        page = f"top10/{num}-{raw}"
        entry = {
            "nama": nama,
            "showcase": f"top10 zip #{num} — {dur} dtk, {slots} foto, {slot_detik} dtk/slot",
            "vibe": f"{nama} — style top10 zip: {judul['text'] if judul else ''} · {slot_detik} dtk/foto · {', '.join(trans) or 'tanpa transisi'} · filter {flt.get('name') if flt else '-'} · musik {musik_note}",
            "contoh_teks": [judul["text"] if judul else "", sub["text"] if sub else ""] + caps[:2],
            "font": {"judul": disp_name, "body": "Montserrat"},
            "transisi": trans,
            "filter": [[flt.get("name"), filter_val]] if flt else [],
            "efek_video": fx_names,
            "animasi_teks": {"in": [], "out": [], "loop": []},
            "sfx": [],
            "musik_saran": musik,
            "top10": {"judul": judul["text"] if judul else "", "sub": sub["text"] if sub else "",
                      "captions": caps, "gerak": gerak, "anim": anim},
        }
        styles[key] = entry
        # ThemeSpec
        spec = {
            "id": key, "nama": nama, "mood": mood, "bpm_default": 110, "duration_beats": 32,
            "slot_detik_default": slot_detik,
            "slots": [{"role": "fullscreen", "count": slots}],
            "media": {"accept": ["photo", "video"], "prefer": "photo"},
            "ordering": "given",
            "cover": {"role": "fullscreen", "title_font": disp_name},
            "text": {"title": judul["text"] if judul else nama, "fields": ["judul", "sub", "captions"]},
            "l2_prompts": {"positive": ["aesthetic lifestyle photo", "warm mood", "soft light", "candid moment"],
                            "negative": ["screenshot of text", "meme", "document", "blurry"]},
            "musik": {"judul": musik["judul"], "music_id": musik["music_id"]},
            "min_total": slots,
        }
        THEMES.mkdir(parents=True, exist_ok=True)
        (THEMES / f"{key}.json").write_text(json.dumps(spec, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"{key:34s} {slots:2d} slot x {slot_detik:<5} dur {dur:<5} | tr {trans} | flt {flt.get('name') if flt else '-'} {filter_val} | fx {fx_names} | font {disp_name} | anim {anim} | caps {len(caps)}")

    OUT_JSON.write_text(json.dumps(styles, ensure_ascii=False, indent=2), encoding="utf-8")
    print("ditulis:", OUT_JSON, "| themes:", len(styles))


if __name__ == "__main__":
    main()
