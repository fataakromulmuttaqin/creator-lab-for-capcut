"""Fase 3: panen filter via UI (panel Filters) -> draft_content.json -> aset.db.

Grid panel Filters (scroll=top): 5 kolom; kalibrasi 28 Des:
  card_left(c) = 142 + 103*(c-1)   card_top(r) = 151 + 116*(r-1)
  center = (left+40, top+40); tombol '+' = (left+72, top+69)
Filter tersimpan di materials.effects (type='filter') + track 'filter'.
"""
import json, os, sys, time
from datetime import date
from PIL import ImageGrab

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import capcut_live as L
from harvest_fonts import db_init
from harvest_transitions import find_small_dialog, click_dialog_ok, dismiss_open_dialogs
from harvest_common import find_plus_near

def card_xy(col, row):
    left = 142 + 103 * (col - 1)
    top = 151 + 116 * (row - 1)
    return (left + 40, top + 40), (left + 72, top + 69)

def snap_filters():
    data = L.read_lab()
    return [(e.get("id"), e.get("name"), e.get("resource_id"), e.get("value")) for e in data["materials"].get("effects", [])]

def save_filter(con, e):
    kat = "filter"
    name = e.get("name") or ""
    rid = e.get("resource_id") or e.get("effect_id") or ""
    eid = e.get("effect_id") or rid
    val = e.get("value")
    params = {"effect_id": eid, "resource_id": rid, "value": val, "category_id": e.get("category_id"),
              "category_name": e.get("category_name"), "apply_target_type": e.get("apply_target_type"),
              "path_example": e.get("path"), "request_id": e.get("request_id")}
    today = date.today().isoformat()
    pj = json.dumps(params, ensure_ascii=False)
    row = con.execute("SELECT id FROM katalog_live WHERE kategori=? AND nama=?", (kat, name)).fetchone()
    if row:
        con.execute("""UPDATE katalog_live SET resource_id=?, effect_id=?, nama_file=?, params=?, status_uji='jalan',
                       diuji_at=? WHERE id=?""", (rid, eid, name, pj, today, row[0]))
    else:
        mx = con.execute("SELECT COALESCE(MAX(urutan),0) FROM katalog_live WHERE kategori=?", (kat,)).fetchone()[0]
        con.execute("""INSERT INTO katalog_live (kategori, nama, pro, urutan, sumber, catatan, diambil_at,
                       resource_id, effect_id, nama_file, params, status_uji, diuji_at)
                       VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                    (kat, name, 0, mx + 1, "capcut_ui_filters", "panen UI panel Filters (Featured)", today,
                     rid, eid, name, pj, "jalan", today))
    cur = con.execute("SELECT id FROM aset WHERE kategori=? AND sumber='capcut_ui_live' AND nama_tampil=?", (kat, name))
    r = cur.fetchone()
    if r:
        con.execute("UPDATE aset SET resource_id=?, effect_id=?, status_uji='jalan', catatan=? WHERE id=?",
                    (rid, eid, f"dipanen via UI panel Filters {today}; category={e.get('category_name')}; value={val}", r[0]))
    else:
        con.execute("""INSERT INTO aset (kategori, nama_enum, nama_tampil, bahasa, is_vip, resource_id, effect_id, md5,
                       durasi_default_detik, sumber, status_uji, catatan) VALUES (?,?,?,?,?,?,?,?,?,?,?,?)""",
                    (kat, name, name, "inggris", 1, rid, eid, "", None, "capcut_ui_live", "jalan",
                     f"dipanen via UI panel Filters {today}; category={e.get('category_name')}; value={val}"))
    con.commit()

def do_card(con, col, row):
    before = snap_filters()
    (cx, cy), (bx, by) = card_xy(col, row)
    L.click(cx, cy, wait=2.4)
    d1 = find_small_dialog(f"flt_preview_{col}_{row}")
    if d1: click_dialog_ok(d1); before = snap_filters()
    plus = find_plus_near(cx, cy)
    if plus: bx, by = plus[0], plus[1]
    L.click(bx, by, wait=1.0)
    t0 = time.time(); found = None; dlg_seen = False
    while time.time() - t0 < 12.0:
        dlg = find_small_dialog(f"flt_plus_{col}_{row}" if not dlg_seen else None)
        if dlg:
            dlg_seen = True; click_dialog_ok(dlg)
        cur = snap_filters()
        if cur != before:
            data = L.read_lab()
            effs = [e for e in data["materials"].get("effects", []) if e.get("type") == "filter"]
            ids_before = {b[0] for b in before}
            new = [e for e in effs if e.get("id") not in ids_before] or effs[-1:]
            found = new[-1]
            break
        time.sleep(0.45)
    if found is None:
        print(f"  [{col},{row}] NO CHANGE (dlg={dlg_seen})")
        return None
    print(f"  [{col},{row}] {found.get('name')!r} rid={found.get('resource_id')} value={found.get('value')} cat={found.get('category_name')}" + (" [dlg OK]" if dlg_seen else ""))
    save_filter(con, found)
    return found

def main():
    con = db_init()
    dismiss_open_dialogs()
    coords = []
    for arg in sys.argv[1:]:
        c, r = arg.split(",")
        coords.append((int(c), int(r)))
    if not coords:
        coords = [(c, r) for r in (1, 2, 3) for c in (1, 2, 3, 4, 5)]
    for (c, r) in coords:
        try:
            do_card(con, c, r)
        except Exception as e:
            print("  ERR", c, r, repr(e))
        time.sleep(0.4)
    n = con.execute("SELECT COUNT(*) FROM katalog_live WHERE kategori='filter'").fetchone()[0]
    print("katalog_live filter:", n)
    con.close()

if __name__ == "__main__":
    main()
