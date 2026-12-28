"""Fase 3: panen resource_id font lewat UI (draft TEMPLA LAB) -> draft_content.json -> aset.db.

Loop: cari nama font di popup daftar font (klik text clip -> Font -> search -> Enter -> klik hasil
pertama) -> CapCut menulis font_resource_id/font_path/fonts[] ke draft_content.json -> simpan ke
katalog_live + aset (sumber='capcut_ui_live', status_uji='jalan').
"""
import ctypes, json, os, sqlite3, sys, time
from datetime import date
from PIL import ImageGrab, Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import capcut_live as L
from win_clip import set_clip

DB = r"C:\Project Fata\Capcut Creator\skill-pack\capcut-pro-editor\assets\capcut-aset-database\aset.db"
DB_INST = r"C:\Users\asus_\.config\opencode\skills\capcut-pro-editor\assets\capcut-aset-database\aset.db"
SHOTS = r"C:\Users\asus_\AppData\Local\Temp\opencode\capcut-shots"
TXT_CLIP = (450, 760)       # text clip di timeline lab
FONT_ROW = (1650, 237)      # baris Font di panel kanan (Text > Basic)
POPUP_RECT = (700, 90, 1246, 730)
SEARCH = (980, 131)
ROW1 = (800, 233)

def popup_win():
    cands = [w for w in L.windows() if "Qt622QWindowIcon" in w[2]
             and 500 < (w[3][2] - w[3][0]) < 700 and 500 < (w[3][3] - w[3][1]) < 800]
    return cands[0] if cands else None

def ensure_popup():
    w = popup_win()
    if w:
        if w[3][0] != POPUP_RECT[0] or w[3][1] != POPUP_RECT[1]:
            L.user32.SetWindowPos(w[0], 0, POPUP_RECT[0], POPUP_RECT[1], 0, 0, 0x0001 | 0x0004)
            time.sleep(0.4)
        return w[0]
    # tutup sisa klik lain: fg editor, klik text clip, klik dropdown Font
    hwnd, _ = L.editor_rect()
    L.fg(hwnd)
    L.click(*TXT_CLIP, wait=1.0)
    L.click(*FONT_ROW, wait=2.0)
    w = popup_win()
    if w:
        L.user32.SetWindowPos(w[0], 0, POPUP_RECT[0], POPUP_RECT[1], 0, 0, 0x0001 | 0x0004)
        time.sleep(0.4)
        return w[0]
    return None

def get_text_font():
    data = L.read_lab()
    tx = data["materials"]["texts"][0]
    fonts = tx.get("fonts") or []
    f0 = fonts[0] if fonts else {}
    return {
        "font_resource_id": tx.get("font_resource_id") or "",
        "font_path": tx.get("font_path") or "",
        "title": f0.get("title") or "",
        "effect_id": f0.get("effect_id") or "",
        "resource_id": f0.get("resource_id") or "",
        "category_name": f0.get("category_name") or "",
        "source_platform": f0.get("source_platform"),
        "request_id": f0.get("request_id") or "",
    }

def norm(s):
    return "".join(ch for ch in (s or "").lower() if ch.isalnum())

def db_init():
    con = sqlite3.connect(DB)
    cols = [r[1] for r in con.execute("PRAGMA table_info(katalog_live)")]
    for c, typ in [("resource_id", "TEXT"), ("effect_id", "TEXT"), ("nama_file", "TEXT"), ("params", "TEXT"),
                   ("status_uji", "TEXT"), ("diuji_at", "TEXT"), ("durasi_detik", "REAL")]:
        if c not in cols:
            con.execute(f"ALTER TABLE katalog_live ADD COLUMN {c} {typ}")
    con.commit()
    return con

def db_save(con, kat_live, nama_live, kategori_aset, nama_enum, nama_tampil, res_id, eff_id, params, catatan,
            durasi=None):
    today = date.today().isoformat()
    pj = json.dumps(params, ensure_ascii=False) if params is not None else None
    con.execute("""UPDATE katalog_live SET resource_id=?, effect_id=?, nama_file=?, params=?, status_uji='jalan',
                   diuji_at=?, durasi_detik=? WHERE kategori=? AND nama=?""",
                (res_id, eff_id, nama_tampil, pj, today, durasi, kat_live, nama_live))
    cur = con.execute("SELECT id FROM aset WHERE kategori=? AND sumber='capcut_ui_live' AND nama_tampil=?",
                      (kategori_aset, nama_tampil))
    r = cur.fetchone()
    if r:
        con.execute("""UPDATE aset SET resource_id=?, effect_id=?, durasi_default_detik=COALESCE(?, durasi_default_detik),
                       status_uji='jalan', catatan=? WHERE id=?""", (res_id, eff_id, durasi, catatan, r[0]))
    else:
        con.execute("""INSERT INTO aset (kategori, nama_enum, nama_tampil, bahasa, is_vip, resource_id, effect_id, md5,
                       durasi_default_detik, sumber, status_uji, catatan) VALUES (?,?,?,?,?,?,?,?,?,?,?,?)""",
                    (kategori_aset, nama_enum, nama_tampil, "latin/inggris", 1, res_id, eff_id, "",
                     durasi, "capcut_ui_live", "jalan", catatan))
    con.commit()

def harvest_font(con, nama):
    pop = ensure_popup()
    if not pop:
        print("  !! popup font tidak muncul"); return False
    # fokus popup
    L.fg(pop)
    L.click(*SEARCH, wait=0.4)
    L.hotkey(0x11, 0x41, wait=0.1)
    set_clip(nama)
    L.hotkey(0x11, 0x56, wait=0.3)
    L.key(0x0D, wait=1.1)
    before = get_text_font()
    L.click(*ROW1, wait=1.3)
    after = get_text_font()
    title = after["title"]
    rid = after["font_resource_id"] or after["resource_id"]
    ok = rid and (title != before["title"] or rid != before["font_resource_id"])
    print(f"  {nama!r} -> title={title!r} rid={rid} path={os.path.basename(after['font_path'])} ok={ok}")
    if not ok:
        # coba baris ke-2 / ke-3 (mis. varian Pro / nama persis)
        for dy in (28, 56, 84):
            L.click(ROW1[0], ROW1[1] + dy, wait=1.2)
            after = get_text_font()
            if after["title"] and after["title"] != before["title"]:
                ok = True
                title = after["title"]; rid = after["font_resource_id"] or after["resource_id"]
                print(f"     -> row+{dy}: title={title!r} rid={rid} ok={ok}")
                break
    if not ok or not rid:
        print("     GAGAL / tidak berubah"); return False
    params = {"title": title, "category_name": after["category_name"], "source_platform": after["source_platform"],
              "font_path": after["font_path"], "request_id": after["request_id"]}
    db_save(con, "font", nama, "font", title, title, rid, after["effect_id"] or rid, params,
            f"dipanen via UI draft TEMPLA LAB {date.today().isoformat()}", None)
    return title

def main():
    con = db_init()
    names = sys.argv[1:]
    if not names:
        names = [r[0] for r in con.execute("SELECT nama FROM katalog_live WHERE kategori='font' AND (resource_id IS NULL OR resource_id='') ORDER BY urutan")]
    print("to harvest:", len(names), names)
    res = {}
    for n in names:
        try:
            t = harvest_font(con, n)
            res[n] = t
        except Exception as e:
            print("  ERR", n, repr(e)); res[n] = None
        time.sleep(0.3)
    print("DONE", json.dumps(res, ensure_ascii=False))
    con.close()

if __name__ == "__main__":
    main()
