"""Bangun `produk/theme-assets.json`: pemetaan 8 tema Creator Lab for CapCut -> aset CapCut pilihan dari aset.db.

Semua nama dipilih dari katalog_live (335 item panen UI) atau aset (status_uji='jalan', pycapcut/vectcut).
Skrip memvalidasi tiap nama ada di DB + mengambil resource_id/effect_id + parameter, lalu menulis JSON + ringkasan MD.
Jalankan: python tools/build_theme_assets.py
"""
import json
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "skill-pack" / "capcut-pro-editor" / "assets" / "capcut-aset-database" / "aset.db"
OUT = ROOT / "produk" / "theme-assets.json"
OUT_MD = ROOT / "produk" / "THEME-ASSETS.md"
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

con = sqlite3.connect(DB)
con.row_factory = sqlite3.Row

KAT_ANIM = {"in": "animasi_teks_masuk", "out": "animasi_teks_keluar", "loop": "animasi_teks_loop"}


def resolve(kat, name):
    """Cari aset di katalog_live dulu, lalu aset (jalan, non-live)."""
    r = con.execute("SELECT * FROM katalog_live WHERE kategori=? AND nama=?", (kat, name)).fetchone()
    if r is not None:
        return {"nama": name, "id": r["resource_id"] or r["effect_id"], "sumber": "katalog_live",
                "durasi_detik": r["durasi_detik"], "params": json.loads(r["params"]) if r["params"] else None,
                "_nama_file": r["nama_file"]}
    r = con.execute("""SELECT * FROM aset WHERE kategori=? AND status_uji='jalan' AND sumber<>'capcut_ui_live'
                       AND (nama_enum=? OR nama_tampil=?) ORDER BY id LIMIT 1""", (kat, name, name)).fetchone()
    if r is not None:
        return {"nama": name, "id": r["resource_id"] or r["effect_id"], "sumber": r["sumber"],
                "durasi_detik": r["durasi_default_detik"], "params": None, "_nama_file": r["nama_tampil"]}
    # fallback: aset pycapcut/vectcut yang belum diuji (dipakai preset top10 dari zip)
    r = con.execute("""SELECT * FROM aset WHERE kategori=? AND sumber<>'capcut_ui_live'
                       AND (nama_enum=? OR nama_tampil=?) ORDER BY id LIMIT 1""", (kat, name, name)).fetchone()
    if r is not None:
        return {"nama": name, "id": r["resource_id"] or r["effect_id"], "sumber": r["sumber"],
                "durasi_detik": r["durasi_default_detik"], "params": None, "_nama_file": r["nama_tampil"]}
    raise SystemExit(f"TIDAK DITEMUKAN di DB: {kat} :: {name}")


def font(name):
    # font: katalog_live (kategori font) memakai nama tampil; aset memakai nama_enum
    r = con.execute("SELECT * FROM katalog_live WHERE kategori='font' AND (nama=? OR nama_file=?)", (name, name)).fetchone()
    if r is not None:
        return {"nama": name, "id": r["resource_id"], "file": r["nama_file"], "sumber": "katalog_live"}
    r = con.execute("""SELECT * FROM aset WHERE kategori='font' AND status_uji='jalan' AND sumber<>'capcut_ui_live'
                       AND (nama_enum=? OR nama_tampil=?) ORDER BY id LIMIT 1""", (name, name)).fetchone()
    if r is not None:
        return {"nama": name, "id": r["resource_id"], "file": r["nama_tampil"], "sumber": r["sumber"]}
    # fallback: font pycapcut/vectcut yang belum diuji (dipakai preset top10 dari zip)
    r = con.execute("""SELECT * FROM aset WHERE kategori='font' AND sumber<>'capcut_ui_live'
                       AND (nama_enum=? OR nama_tampil=?) ORDER BY id LIMIT 1""", (name, name)).fetchone()
    if r is not None:
        return {"nama": name, "id": r["resource_id"], "file": r["nama_tampil"], "sumber": r["sumber"]}
    raise SystemExit(f"FONT TIDAK DITEMUKAN: {name}")


def tr(name, dur=None):
    x = resolve("transisi", name)
    out = {"nama": name, "id": x["id"], "sumber": x["sumber"], "durasi_detik": x["durasi_detik"] or (dur or 0.5)}
    return out


def flt(name, intensity):
    x = resolve("filter", name)
    return {"nama": name, "id": x["id"], "sumber": x["sumber"], "intensity_saran": intensity}


def fx(name):
    x = resolve("efek_video", name)
    out = {"nama": name, "id": x["id"], "sumber": x["sumber"]}
    if x.get("params") and x["params"].get("adjust_params"):
        out["params_default"] = {a["name"]: a.get("value", a.get("default")) for a in x["params"]["adjust_params"]}
    return out


def anim(typ, name):
    x = resolve(KAT_ANIM[typ], name)
    return {"nama": name, "id": x["id"], "sumber": x["sumber"], "durasi_detik": x["durasi_detik"] or 0.5}


def sfx(name, pakai):
    x = resolve("efek_suara", name)
    return {"nama": name, "id": x["id"], "sumber": x["sumber"], "durasi_detik": x["durasi_detik"], "pakai": pakai}


MUSIK = {
    "cafe": {"judul": "Aesthetic Music for Café", "music_id": "7369849943040657409", "bpm": 125},
    "vlog": {"judul": "Happy Daily Vlog Traveling Folk Indie Acoustic Inspiring (ActualVibe)",
             "music_id": "7377879412664240140", "bpm": 109.1},
    "piano": {"judul": "Cinematic Piano (Aliaksei Yukhnevich)", "music_id": "7448932770816509962", "bpm": 109.1},
}

TEMA = {
    "minimal_aesthetic": {
        "nama": "Minimal Aesthetic", "showcase": "ND-K Save The Moment", "musik_saran": MUSIK["cafe"],
        "vibe": "tenang, elegan, serif+script, 4 klip, dissolve lembut, hangat",
        "contoh_teks": ["save the", "moment", "the little things", "are everything."],
        "font": {"judul": "PlayfairDisplay_Bold", "script": "Pacifico_Regular", "body": "Montserrat"},
        "transisi": ["Dissolve", "Grainy Dissolve", "Dot Blur Wipe"],
        "filter": [("Latte Flash", 20), ("Soft Blush", 15)],
        "efek_video": ["Grain", "Bottom Fade"],
        "animasi_teks": {"in": ["Fade-In Reveal"], "out": ["Slow Fade-Out"], "loop": []},
        "sfx": [("Camera shutter sound (analog)(808890)", "per foto masuk"),
                ("Flip the paper", "reveal judul"), ("Paper page turn sound 1 scene change swipe", "ganti slide")],
    },
    "travel_dump": {
        "nama": "Travel Dump", "showcase": "ND-G Travel Dump 2026", "musik_saran": MUSIK["vlog"],
        "vibe": "cerah, energik, grid foto + band judul, beat-sync 109 BPM",
        "contoh_teks": ["TRAVEL DUMP", "2026", "summer escape"],
        "font": {"judul": "BebasNeue", "subjudul": "Montserrat", "aksen": "Poppins_Bold"},
        "transisi": ["Woosh", "Vertical Unfold", "Photo Frame Fan", "Strip Steps", "Panel Wipe"],
        "filter": [("Warm Teal", 15), ("Sunny Breeze", 15), ("Orange Breeze", 12)],
        "efek_video": ["Light_leak", "Leak_1", "Gold_Sparkles", "Film_Frame"],
        "animasi_teks": {"in": ["Fade-In Reveal", "Rolling Slots", "Shiny Dust-I"], "out": ["Slow Fade-Out", "Light Erase"], "loop": ["Glow Wobble"]},
        "sfx": [("swish_whoosh (large)(794558)", "transisi"), ("click (camera shutter sound single)(930981)", "foto masuk"),
                ("Scene Transition", "beat drop"), ("Sparkle and simple scene change", "judul muncul")],
    },
    "dump_2026": {
        "nama": "2026 DUMP", "showcase": "ND-I 2026 DUMP", "musik_saran": MUSIK["vlog"],
        "vibe": "dump kenangan 2026, grid tile & flip cepat, cerah jenuh",
        "contoh_teks": ["2026 DUMP", "my year in moments"],
        "font": {"judul": "Anton", "subjudul": "Montserrat", "aksen": "Inter-SB"},
        "transisi": ["Grid Build", "Tile Cover", "Sequence Flip", "Photo Stack", "Strip Click"],
        "filter": [("Fruity Summer", 15), ("Vivid Flash", 12), ("Sparkling Sea", 15)],
        "efek_video": ["Light_leak", "Bottom Fade", "Leak_1"],
        "animasi_teks": {"in": ["Typewriter", "Rolling Slots", "Jelly Bubbles"], "out": ["Zoom In 2", "Slow Fade-Out"], "loop": ["Bounce Drift"]},
        "sfx": [("click (camera shutter sound single)(930981)", "foto masuk"), ("swish_whoosh (large)(794558)", "transisi"),
                ("Pop (lower) telop sound etc", "teks pop"), ("Transition I7", "ganti blok")],
    },
    "daily_vlog": {
        "nama": "Daily Vlog", "showcase": "ND-A Daily Vlog", "musik_saran": MUSIK["vlog"],
        "vibe": "hangat & personal, caption pukul, ritme santai",
        "contoh_teks": ["my day", "10:24 AM", "little moments"],
        "font": {"judul": "Poppins_Bold", "body": "OpenSans", "aksen": "KaushanScript"},
        "transisi": ["Left", "Wide Stretch", "Corner Wipe", "Digital Tear", "Photo Card Spin"],
        "filter": [("Lazy Weekend", 15), ("Coast Faded", 15), ("Weekend Pop", 12)],
        "efek_video": ["Screen Fall", "Light_leak", "Film_Frame", "Breathing Focus Frame"],
        "animasi_teks": {"in": ["Typewriter", "Text Reveal"], "out": ["Light Erase", "Shiny Shell"], "loop": ["Wavy Shadow"]},
        "sfx": [("Notification ringtone 15", "notifikasi/jam"), ("Click, click sound", "cut kecil"),
                ("Scene Transition 2", "ganti scene"), ("Typing Sound", "teks ngetik")],
    },
    "city_weekend": {
        "nama": "City Weekend", "showcase": "ND-J City Weekend", "musik_saran": MUSIK["vlog"],
        "vibe": "urban, neon, cepat — split/zoom-through/PIP, beat 109 BPM",
        "contoh_teks": ["CITY WEEKEND", "city lights", "saturday night"],
        "font": {"judul": "BebasNeue", "aksen": "Anton", "body": "Inter-SB"},
        "transisi": ["Zoom Strike", "Rave Rays", "Clockwipe Warp", "Smear Sweep", "Fisheye Sweep"],
        "filter": [("Y2K Babe", 15), ("Cold Sky", 15), ("Bold Beach", 12)],
        "efek_video": ["RGB Aura Pulse", "Neon Line Drop", "Color Galaxy", "Phantom Drive"],
        "animasi_teks": {"in": ["Signal Tear", "Pixel Crash", "Static Rub"], "out": ["Wrong Neon-O", "RGB Text Shrink"], "loop": ["Aqua Glitch", "Electric Jitter"]},
        "sfx": [("swish_whoosh (large)(794558)", "whip/transisi"), ("Glitch sound that matches the sound logo(1124041)", "glitch teks"),
                ("Boom: Distorted Bass Drop(1104183)", "drop/impact"), ("Whoosh movie 6(1503715)", "zoom-through")],
    },
    "note_to_myself": {
        "nama": "Note to Myself", "showcase": "ND-H Note to Myself 2027", "musik_saran": MUSIK["piano"],
        "vibe": "reflektif, kinetic typography, serif + script, 15 dtk",
        "contoh_teks": ["note to myself", "2027", "be kind to yourself"],
        "font": {"judul": "Playfair Display", "script": "KaushanScript", "body": "Montserrat"},
        "transisi": ["Dissolve", "Grainy Dissolve", "Water Wobble"],
        "filter": [("Tinsel Memory", 15), ("Golden Teal", 15), ("Muted Blues", 12)],
        "efek_video": ["Grain", "Prism Flare", "Blossom Glow"],
        "animasi_teks": {"in": ["Shiny Dust-I", "Shiny Type-I", "Chalk Jelly", "Script Sway-I"],
                         "out": ["Slow Fade-Out", "Glitter Wipe", "Gold Spark Rise"],
                         "loop": ["Star Twinkle", "Wavy Glow"]},
        "sfx": [("Sparkle Sound Short 2", "teks berkilau"), ("Pop (lower) telop sound etc", "kata muncul"),
                ("Flip the paper", "ganti kalimat"), ("Sparkle wind chime sound(23326)", "penutup")],
    },
    "coming_soon": {
        "nama": "Coming Soon", "showcase": "ND-C Coming Soon", "musik_saran": MUSIK["piano"],
        "vibe": "teaser dramatis, flash & glitch, countdown",
        "contoh_teks": ["COMING SOON", "READY?", "01.01.2027"],
        "font": {"judul": "Anton", "body": "Montserrat", "aksen": "BebasNeue"},
        "transisi": ["White_Flash", "Zoom Strike", "Digital Tear", "Color_Glitch", "Black_Fade"],
        "filter": [("Mono Glitch", 40), ("BW Misalign", 30), ("Dark Forest", 20)],
        "efek_video": ["Pale Static", "Analog Fever", "Stutter Strips", "Scan Loop"],
        "animasi_teks": {"in": ["Projection 2", "3D Space", "Barred Sign", "Approved In 2"],
                         "out": ["Echo Zoom", "Zoom In 2", "Neon Spin Out"],
                         "loop": ["Danger Warning", "Shade Flash", "RGB Text Shift"]},
        "sfx": [("riser cinematic looming(1470984)", "build-up"), ("Boom! (giant impact sound A)(1006765)", "drop"),
                ("Glitch sound that matches the sound logo(1192372)", "teks glitch"), ("Riser A3", "pre-drop")],
    },
    "recap_credit": {
        "nama": "Recap Kredit Film", "showcase": "ND-F Recap 2026 (SHOWCASE)", "musik_saran": MUSIK["piano"],
        "vibe": "film credits bergulir, 1 foto band + kredit, hangat & sinematik",
        "contoh_teks": ["RECAP 2026", "a year in frames", "credit roll"],
        "font": {"judul": "PlayfairDisplay_Bold", "subjudul": "Montserrat", "aksen": "BebasNeue"},
        "transisi": ["Light_Beam", "White_Flash", "Frost Merge", "Vintage Warp"],
        "filter": [("Golden Teal", 15), ("Old School Day", 15), ("Portra 800 Cool", 15), ("冷蓝", 18)],
        "efek_video": ["Film_Frame", "Grain", "Light_leak", "Prism Flare"],
        "animasi_teks": {"in": ["Fade-In Reveal", "Shiny Dust-I", "Luxury Vogue"], "out": ["Slow Fade-Out", "Light Erase"], "loop": ["Star Twinkle", "Glow Wobble"]},
        "sfx": [("riser cinematic looming(1470984)", "build-up"), ("Flip the paper", "kredit mulai"),
                ("Shutter Sound of the Camera", "foto hero"), ("Sparkle (for expressing the beauty of sparkling)(104410)", "judul besar")],
    },
    "neon_glitch": {
        "nama": "Neon Glitch", "showcase": "gaya baru — glitch neon, cut cepat 2,2 dtk", "musik_saran": MUSIK["piano"],
        "vibe": "tegas, neon, glitch — 8 cut cepat 2,2 dtk, font blocky + mono, transisi & efek digital",
        "contoh_teks": ["NEON GLITCH", "after hours", "city lights", "no signal"],
        "font": {"judul": "Bungee-Regular", "subjudul": "XanhMono", "body": "Inter-SB"},
        "transisi": ["Atomic Charge", "Rave Rays", "Digital Tear", "Zoom Strike", "Clockwipe Warp"],
        "filter": [("Mono Glitch", 45), ("Cold Sky", 20), ("Y2K Babe", 25)],
        "efek_video": ["Pale Static", "RGB Aura Pulse", "Neon Line Drop", "Stutter Strips"],
        "animasi_teks": {"in": ["Pixel Crash", "Signal Tear", "Static Rub", "Projection 2"],
                         "out": ["RGB Text Shrink", "Neon Spin Out", "Wrong Neon-O", "Zoom In 2"],
                         "loop": ["RGB Text Shift", "Aqua Glitch", "Shade Flash"]},
        "sfx": [("Glitch sound that matches the sound logo(1124041)", "glitch teks"),
                ("swish_whoosh (large)(794558)", "transisi"),
                ("Boom: Distorted Bass Drop(1104183)", "drop/impact"),
                ("riser cinematic looming(1470984)", "build-up")],
    },
}

# --- 10 style top hasil adopsi zip capcut-drafts-10-style (produk/top10-styles.json) ---
_TOP10 = ROOT / "produk" / "top10-styles.json"
if _TOP10.exists():
    try:
        for _k, _v in json.loads(_TOP10.read_text(encoding="utf-8")).items():
            TEMA.setdefault(_k, _v)
    except Exception as _e:  # noqa: BLE001
        print("gagal memuat top10-styles.json:", _e)


def build():
    out = {"versi": 1, "dibuat": "2026-12-28",
           "sumber": "aset.db — katalog_live (335 item panen UI CapCut Pro) + aset (status_uji=jalan)",
           "catatan_id": "id = resource_id/effect_id CapCut; transisi durasi default 2 dtk (saran pattern 0.4-0.6 dtk); filter intensity_saran 0-100; efek params_default dari adjust_params",
           "musik": MUSIK, "tema": {}}
    for key, t in TEMA.items():
        d = {"nama": t["nama"], "showcase": t["showcase"], "vibe": t["vibe"], "contoh_teks": t["contoh_teks"],
             "musik_saran": t["musik_saran"],
             "font": {k: font(v) for k, v in t["font"].items()},
             "transisi": [tr(n) for n in t["transisi"]],
             "filter": [flt(n, i) for n, i in t["filter"]],
             "efek_video": [fx(n) for n in t["efek_video"]],
             "animasi_teks": {k: [anim(k, n) for n in v] for k, v in t["animasi_teks"].items()},
             "sfx": [sfx(n, p) for n, p in t["sfx"]]}
        if t.get("top10"):
            d["gaya"] = "top10"
            d["top10"] = t["top10"]
        out["tema"][key] = d
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")

    # ringkasan MD
    lines = ["# Pemetaan Aset per Tema — Creator Lab for CapCut (9 tema: 8 MVP + Neon Glitch)", "",
             "Dibuat otomatis oleh `tools/build_theme_assets.py` dari `produk/theme-assets.json` (sumber `aset.db`).", ""]
    for key, d in out["tema"].items():
        lines.append(f"## {d['nama']} (`{key}`) — {d['showcase']}")
        lines.append(f"*{d['vibe']}* · Musik saran: {d['musik_saran']['judul']} ({d['musik_saran']['bpm']} BPM)")
        lines.append("")
        lines.append("- **Font**: " + ", ".join(f"{k}={v['nama']}" for k, v in d["font"].items()))
        lines.append("- **Transisi**: " + ", ".join(x["nama"] for x in d["transisi"]))
        lines.append("- **Filter**: " + ", ".join(f"{x['nama']} {x['intensity_saran']}%" for x in d["filter"]))
        lines.append("- **Efek video**: " + ", ".join(x["nama"] for x in d["efek_video"]))
        an = d["animasi_teks"]
        lines.append("- **Animasi teks**: masuk " + ", ".join(x["nama"] for x in an["in"]) +
                     " | keluar " + ", ".join(x["nama"] for x in an["out"]) +
                     (" | loop " + ", ".join(x["nama"] for x in an["loop"]) if an["loop"] else ""))
        lines.append("- **SFX**: " + ", ".join(f"{x['nama']} ({x['pakai']})" for x in d["sfx"]))
        lines.append("")
    OUT_MD.write_text("\n".join(lines), encoding="utf-8")
    print("ditulis:", OUT, "|", OUT_MD)
    for key, d in out["tema"].items():
        print(f"  {key:18s} font={len(d['font'])} tr={len(d['transisi'])} flt={len(d['filter'])} fx={len(d['efek_video'])} "
              f"anim={sum(len(v) for v in d['animasi_teks'].values())} sfx={len(d['sfx'])}")


if __name__ == "__main__":
    build()
