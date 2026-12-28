"""Bangun 4 draft uji untuk aset VectCutAPI (catalog CapCut internasional) di folder draft CapCut.

Draft: TT VectCut Transitions / Fonts / Effects / Filters.
Setelah draft dibuat dengan pyCapCut (pakai enum pyCapCut sebagai placeholder), ID/name/effect_id
material ditukar dengan baris dari database aset (sumber vectcutapi-capcut).

Output manifest: assets_bank/_vectcut_test/tests.json
"""
import io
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
from factory import config, media  # noqa: E402

DB = ROOT / "skill-pack" / "capcut-pro-editor" / "assets" / "capcut-aset-database" / "aset.db"
TEST_DIR = config.BANK_DIR / "_vectcut_test"
TEST_DIR.mkdir(parents=True, exist_ok=True)


def db_rows(kategori, nama_enums):
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    out = []
    for ne in nama_enums:
        row = con.execute("SELECT * FROM aset WHERE kategori=? AND nama_enum=? AND sumber='vectcutapi-capcut'",
                          (kategori, ne)).fetchone()
        if row is None:
            raise KeyError(f"{kategori}/{ne} not found")
        d = dict(row)
        d["params"] = [dict(r) for r in con.execute(
            "SELECT nama, nilai_default, nilai_min, nilai_max FROM param_aset WHERE aset_id=? ORDER BY rowid", (d["id"],))]
        out.append(d)
    con.close()
    return out


def _font(size):
    return ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", size)


def make_bg(path: Path, top, bottom, label="", ring=False):
    if path.is_file():
        return path
    W, H = 1080, 1920
    c1 = tuple(int(top[i:i + 2], 16) for i in (1, 3, 5))
    c2 = tuple(int(bottom[i:i + 2], 16) for i in (1, 3, 5))
    img = Image.new("RGB", (W, H))
    px = img.load()
    for y in range(H):
        t = y / (H - 1)
        col = tuple(int(c1[k] + (c2[k] - c1[k]) * t) for k in range(3))
        for x in range(W):
            px[x, y] = col
    d = ImageDraw.Draw(img)
    if ring:
        for r in range(700, 80, -130):
            d.ellipse((W // 2 - r, H // 2 - r, W // 2 + r, H // 2 + r), outline=(255, 255, 255), width=6)
    if label:
        f = _font(420)
        bb = d.textbbox((0, 0), label, font=f)
        d.text(((W - (bb[2] - bb[0])) // 2, (H - (bb[3] - bb[1])) // 2 - 80), label, font=f, fill=(255, 255, 255))
    img.save(path, "PNG")
    return path


TRANS = ["Black_Fade", "White_Flash", "Dissolve", "Light_Beam", "Woosh", "Shake_3", "Vintage_Screening", "Color_Glitch"]
FONTS = ["Caveat_Regular", "Pacifico_Regular", "PlayfairDisplay_Bold", "Inter_Black", "Bungee_Regular",
         "DMSans_BoldItalic", "Poppins_Bold", "Anson", "Coiny_Regular", "BlackMango_Black"]
FONT_LABELS = ["Caveat", "Pacifico", "Playfair Bold", "Inter Black", "Bungee", "DMSans BoldItalic", "Poppins Bold",
               "Anson", "Coiny", "BlackMango"]
EFFECTS = ["Grain", "BW_VHS", "Film_Frame", "Gold_Sparkles", "Leak_1", "Light_leak", "Color_Glitch", "Mini_Zoom"]
FILTERS = ["_1980", "VHS_III", "低保真", "富士CC_II", "冷蓝", "奶油", "小镇", "仲夏绿光"]

manifest = {"drafts": {}}


def read_json(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def write_json(p, d):
    Path(p).write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")


# ---------------------------------------------------------------- Transitions
def build_transitions():
    name = "TT VectCut Transitions"
    rows = db_rows("transisi", TRANS)
    cols = [("#C0392B", "#7B241C"), ("#2471A3", "#154360"), ("#239B56", "#145A32"), ("#D4AC0D", "#7D6608"),
            ("#8E44AD", "#4A235A"), ("#CA6F1E", "#6E2C00"), ("#17A589", "#0E6251"), ("#CB4335", "#641E16"),
            ("#5D6D7E", "#2C3E50")]
    bgs = [make_bg(TEST_DIR / f"trans_{i:02d}.png", t, b, label=str(i + 1)) for i, (t, b) in enumerate(cols)]
    script = cc.DraftFolder(str(config.DRAFTS_DIR)).create_draft(name, 1080, 1920, allow_replace=True)
    script.add_track(cc.TrackType.video, "main")
    script.add_track(cc.TrackType.text, "label")
    step = 1.8
    for i in range(9):
        seg = cc.VideoSegment(str(bgs[i]), cc.trange_seconds(i * step, end=(i + 1) * step))
        if i < 8:
            seg.add_transition(cc.TransitionType.叠化, duration=f"{rows[i]['durasi_default_detik']:.6f}s")
        script.add_segment(seg, "main")
    for i in range(9):
        txt = f"NEXT: {rows[i]['nama_tampil']}" if i < 8 else "END"
        label = cc.TextSegment(txt, cc.trange_seconds(i * step, end=(i + 1) * step), font=cc.FontType.Montserrat,
                               style=cc.TextStyle(size=9.0, color=(1.0, 1.0, 1.0), align=1),
                               clip_settings=cc.ClipSettings(transform_y=0.58))
        script.add_segment(label, "label")
    script.save()
    p = Path(script.save_path)
    content = read_json(p)
    trans = content["materials"]["transitions"]
    assert len(trans) == 8, len(trans)
    for i, row in enumerate(rows):
        trans[i].update({"name": row["nama_tampil"], "effect_id": row["effect_id"], "resource_id": row["resource_id"],
                         "duration": int(round(row["durasi_default_detik"] * 1_000_000)), "is_overlap": True})
    write_json(p, content)
    manifest["drafts"]["transitions"] = {
        "draft": name, "step": step, "duration": 9 * step,
        "items": [{"idx": i, "label": rows[i]["nama_tampil"], "enum": rows[i]["nama_enum"], "id": rows[i]["id"],
                   "boundary": round((i + 1) * step, 3), "dur": rows[i]["durasi_default_detik"]} for i in range(8)],
    }
    print("built", name, "duration", 9 * step)


# --------------------------------------------------------------------- Fonts
def build_fonts():
    name = "TT VectCut Fonts"
    rows = db_rows("font", FONTS)
    bg = make_bg(TEST_DIR / "bg_font.png", "#101A33", "#1B3A5C", ring=True)
    script = cc.DraftFolder(str(config.DRAFTS_DIR)).create_draft(name, 1080, 1920, allow_replace=True)
    script.add_track(cc.TrackType.video, "main")
    script.add_track(cc.TrackType.text, "text")
    step = 1.8
    script.add_segment(cc.VideoSegment(str(bg), cc.trange_seconds(0, end=len(rows) * step)), "main")
    for i, label in enumerate(FONT_LABELS):
        seg = cc.TextSegment(f"{label}\nHappy Birthday 123", cc.trange_seconds(i * step, end=(i + 1) * step),
                             font=cc.FontType.Montserrat,
                             style=cc.TextStyle(size=11.0, color=(1.0, 1.0, 1.0), align=1),
                             clip_settings=cc.ClipSettings(transform_y=0.0))
        script.add_segment(seg, "text")
    script.save()
    p = Path(script.save_path)
    content = read_json(p)
    texts = content["materials"]["texts"]
    assert len(texts) == len(rows), (len(texts), len(rows))
    for i, row in enumerate(rows):
        c = json.loads(texts[i]["content"])
        c["styles"][0]["font"] = {"id": row["resource_id"], "path": "D:"}
        texts[i]["content"] = json.dumps(c, ensure_ascii=False)
    write_json(p, content)
    manifest["drafts"]["fonts"] = {
        "draft": name, "step": step, "duration": len(rows) * step,
        "items": [{"idx": i, "label": FONT_LABELS[i], "enum": rows[i]["nama_enum"], "id": rows[i]["id"],
                   "center": round(i * step + step / 2, 3)} for i in range(len(rows))],
    }
    print("built", name, "duration", len(rows) * step)


# ------------------------------------------------------------------- Effects
def _adj_params(params):
    out = []
    for i, pm in enumerate(params):
        out.append({"default_value": pm["nilai_default"], "max_value": pm["nilai_max"], "min_value": pm["nilai_min"],
                    "name": pm["nama"], "parameterIndex": i, "portIndex": 0, "value": pm["nilai_default"]})
    return out


def build_effects():
    name = "TT VectCut Effects"
    rows = db_rows("efek_video", EFFECTS)
    bg = make_bg(TEST_DIR / "bg_fx.png", "#B03A2E", "#1F618D")
    script = cc.DraftFolder(str(config.DRAFTS_DIR)).create_draft(name, 1080, 1920, allow_replace=True)
    script.add_track(cc.TrackType.video, "main")
    script.add_track(cc.TrackType.effect, "fx")
    step = 2.0
    script.add_segment(cc.VideoSegment(str(bg), cc.trange_seconds(0, end=len(rows) * step)), "main")
    for i in range(len(rows)):
        script.add_effect(cc.VideoSceneEffectType.Betamax, cc.trange_seconds(i * step, end=(i + 1) * step), "fx")
    script.save()
    p = Path(script.save_path)
    content = read_json(p)
    effs = content["materials"]["video_effects"]
    assert len(effs) == len(rows), (len(effs), len(rows))
    for i, row in enumerate(rows):
        effs[i].update({"name": row["nama_tampil"], "effect_id": row["effect_id"], "resource_id": row["resource_id"],
                        "adjust_params": _adj_params(row["params"])})
    write_json(p, content)
    manifest["drafts"]["effects"] = {
        "draft": name, "step": step, "duration": len(rows) * step,
        "items": [{"idx": i, "label": rows[i]["nama_tampil"], "enum": rows[i]["nama_enum"], "id": rows[i]["id"],
                   "center": round(i * step + step / 2, 3), "n_params": len(row["params"])} for i, row in enumerate(rows)],
    }
    print("built", name, "duration", len(rows) * step)


# ------------------------------------------------------------------- Filters
def build_filters():
    name = "TT VectCut Filters"
    rows = db_rows("filter", FILTERS)
    bg = make_bg(TEST_DIR / "bg_flt.png", "#E67E22", "#2E86C1")
    script = cc.DraftFolder(str(config.DRAFTS_DIR)).create_draft(name, 1080, 1920, allow_replace=True)
    script.add_track(cc.TrackType.video, "main")
    script.add_track(cc.TrackType.filter, "flt")
    step = 2.0
    script.add_segment(cc.VideoSegment(str(bg), cc.trange_seconds(0, end=len(rows) * step)), "main")
    for i in range(len(rows)):
        script.add_filter(cc.FilterType.冷蓝, cc.trange_seconds(i * step, end=(i + 1) * step), "flt", intensity=100)
    script.save()
    p = Path(script.save_path)
    content = read_json(p)
    flts = [m for m in content["materials"]["effects"] if m.get("type") == "filter"]
    assert len(flts) == len(rows), (len(flts), len(rows))
    for i, row in enumerate(rows):
        flts[i].update({"name": row["nama_tampil"], "effect_id": row["effect_id"], "resource_id": row["resource_id"],
                        "value": 1.0})
    write_json(p, content)
    manifest["drafts"]["filters"] = {
        "draft": name, "step": step, "duration": len(rows) * step,
        "items": [{"idx": i, "label": rows[i]["nama_tampil"], "enum": rows[i]["nama_enum"], "id": rows[i]["id"],
                   "center": round(i * step + step / 2, 3)} for i, row in enumerate(rows)],
    }
    print("built", name, "duration", len(rows) * step)


if __name__ == "__main__":
    build_transitions()
    build_fonts()
    build_effects()
    build_filters()
    (TEST_DIR / "tests.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print("manifest:", TEST_DIR / "tests.json")
