"""Fase 3: panen transisi via UI (panel Transitions) -> draft_content.json -> aset.db.

Grid panel Transitions (scroll=top): 5 kolom x 4 baris (kalibrasi 28 Des, panel lebar ~670px).
  card_left(c) = 133 + 105*(c-1)   card_top(r) = 148 + 117*(r-1)
  center = (left+44, top+40); tombol '+' = (left+74, top+67)

Catatan: menerapkan transisi mengganti transisi yang ada di junction terpilih (id sama), jadi
perubahan dideteksi dengan membandingkan snapshot list transitions, bukan id baru.
"""
import ctypes, json, os, sqlite3, sys, time
from datetime import date
from PIL import ImageGrab, Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import capcut_live as L
from harvest_fonts import db_init, DB, DB_INST
from harvest_common import find_plus_near

def card_xy(col, row):
    left = 133 + 105 * (col - 1)
    top = 148 + 117 * (row - 1)
    return (left + 44, top + 40), (left + 74, top + 67)

def find_small_dialog(tag=None):
    for w in L.windows():
        r = w[3]; ww, hh = r[2]-r[0], r[3]-r[1]
        if "Qt622QWindowIcon" in w[2] and 150 <= ww <= 600 and 80 <= hh <= 400:
            if tag:
                ImageGrab.grab(bbox=r, all_screens=True).save(rf"C:\Users\asus_\AppData\Local\Temp\opencode\capcut-shots\dlg_{tag}.png")
            return w
    return None

def click_dialog_ok(dlg):
    r = dlg[3]; ww, hh = r[2] - r[0], r[3] - r[1]
    L.click(r[0] + ww * 0.834, r[1] + hh * 0.858, wait=1.2)
    time.sleep(0.5)

def dismiss_open_dialogs():
    for _ in range(4):
        dlg = find_small_dialog("open")
        if dlg is None:
            return 0
        click_dialog_ok(dlg)
        time.sleep(0.4)
    return 1

def snap_trans():
    return [(t.get("id"), t.get("name"), t.get("resource_id"), t.get("duration"))
            for t in L.read_lab()["materials"].get("transitions", [])]

def save_trans(con, t):
    kat = "transisi"
    name = t.get("name") or ""
    rid = t.get("resource_id") or t.get("effect_id") or ""
    eid = t.get("effect_id") or rid
    dur_s = round((t.get("duration") or 0) / 1_000_000, 3) or None
    params = {"effect_id": eid, "resource_id": rid, "duration": t.get("duration"), "is_overlap": t.get("is_overlap"),
              "category_id": t.get("category_id"), "category_name": t.get("category_name"),
              "example_path": t.get("path"), "request_id": t.get("request_id")}
    today = date.today().isoformat()
    pj = json.dumps(params, ensure_ascii=False)
    row = con.execute("SELECT id FROM katalog_live WHERE kategori=? AND nama=?", (kat, name)).fetchone()
    if row:
        con.execute("""UPDATE katalog_live SET resource_id=?, effect_id=?, nama_file=?, params=?, status_uji='jalan',
                       diuji_at=?, durasi_detik=COALESCE(?, durasi_detik) WHERE id=?""",
                    (rid, eid, name, pj, today, dur_s, row[0]))
    else:
        mx = con.execute("SELECT COALESCE(MAX(urutan),0) FROM katalog_live WHERE kategori=?", (kat,)).fetchone()[0]
        con.execute("""INSERT INTO katalog_live (kategori, nama, pro, urutan, sumber, catatan, diambil_at,
                       resource_id, effect_id, nama_file, params, status_uji, diuji_at, durasi_detik)
                       VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                    (kat, name, 0, mx + 1, "capcut_ui_transitions", "panen UI panel Transitions (Trending)", today,
                     rid, eid, name, pj, "jalan", today, dur_s))
    cur = con.execute("SELECT id FROM aset WHERE kategori=? AND sumber='capcut_ui_live' AND nama_tampil=?", (kat, name))
    r = cur.fetchone()
    if r:
        con.execute("UPDATE aset SET resource_id=?, effect_id=?, durasi_default_detik=COALESCE(?, durasi_default_detik), status_uji='jalan', catatan=? WHERE id=?",
                    (rid, eid, dur_s, f"dipanen via UI panel Transitions {today}; category={t.get('category_name')}", r[0]))
    else:
        con.execute("""INSERT INTO aset (kategori, nama_enum, nama_tampil, bahasa, is_vip, resource_id, effect_id, md5,
                       durasi_default_detik, sumber, status_uji, catatan) VALUES (?,?,?,?,?,?,?,?,?,?,?,?)""",
                    (kat, name, name, "inggris", 1, rid, eid, "", dur_s, "capcut_ui_live", "jalan",
                     f"dipanen via UI panel Transitions {today}; category={t.get('category_name')}"))
    con.commit()

def do_card(con, col, row):
    before = snap_trans()
    (cx, cy), (bx, by) = card_xy(col, row)
    L.click(cx, cy, wait=1.8)
    d1 = find_small_dialog(f"preview_{col}_{row}")
    if d1: click_dialog_ok(d1)
    plus = find_plus_near(cx, cy)
    if plus: bx, by = plus[0], plus[1]
    L.click(bx, by, wait=1.0)
    t0 = time.time(); t = None; dlg_seen = False
    while time.time() - t0 < 12.0:
        dlg = find_small_dialog(f"plus_{col}_{row}" if not dlg_seen else None)
        if dlg:
            dlg_seen = True
            click_dialog_ok(dlg)
        cur = snap_trans()
        if cur != before:
            data = L.read_lab()
            trs = data["materials"]["transitions"]
            t = trs[0]
            break
        time.sleep(0.45)
    if t is None:
        print(f"  [{col},{row}] NO CHANGE (dlg={dlg_seen})")
        return None
    print(f"  [{col},{row}] {t.get('name')!r} rid={t.get('resource_id')} dur={t.get('duration')} cat={t.get('category_name')}" + (" [dlg OK]" if dlg_seen else ""))
    save_trans(con, t)
    return t

def main():
    con = db_init()
    dismiss_open_dialogs()
    coords = []
    for arg in sys.argv[1:]:
        c, r = arg.split(",")
        coords.append((int(c), int(r)))
    if not coords:
        coords = [(c, r) for r in (1, 2, 3) for c in (1, 2, 3, 4)]
    for (c, r) in coords:
        try:
            do_card(con, c, r)
        except Exception as e:
            print("  ERR", c, r, repr(e))
        time.sleep(0.4)
    n = con.execute("SELECT COUNT(*) FROM katalog_live WHERE kategori='transisi'").fetchone()[0]
    print("katalog_live transisi:", n)
    con.close()

if __name__ == "__main__":
    main()
