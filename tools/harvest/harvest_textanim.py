"""Fase 3: panen animasi teks via UI (panel kanan Text > Animation: In/Out/Loop) -> draft_content.json -> aset.db.

Berbeda dengan transisi/filter/efek: KARTU ANIMASI LANGSUNG TER-APPLY saat diklik (tanpa tombol +).
Text clip sudah terpilih (diklik via canvas). Grid 7 kolom x 4 baris di panel kanan (x 1240..1920):
  col centers: 1357, 1431, 1506, 1578, 1652, 1728, 1802
  row centers: 252, 340, 427, 512
  tab In/Out/Loop center: (1415|1605|1800, 118)
"""
import json, os, sys, time
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import capcut_live as L
from harvest_fonts import db_init

COLS = [1357, 1431, 1506, 1578, 1652, 1728, 1802]
ROWS = [252, 340, 427, 512]
TABS = {"in": 1415, "out": 1605, "loop": 1800}
KAT = {"in": "animasi_teks_masuk", "out": "animasi_teks_keluar", "loop": "animasi_teks_loop"}

def snap_anims():
    d = L.read_lab()
    out = []
    for ma in d["materials"].get("material_animations", []):
        for a in ma.get("animations", []):
            out.append((a.get("id"), a.get("type"), a.get("name"), a.get("resource_id")))
    return out

def save_anim(con, a):
    typ = a.get("type") or "in"
    kat = KAT.get(typ, "animasi_teks_" + typ)
    name = a.get("name") or ""
    rid = a.get("resource_id") or ""
    dur_s = round((a.get("duration") or 0) / 1_000_000, 3) or None
    params = {"resource_id": rid, "type": typ, "duration": a.get("duration"), "category_id": a.get("category_id"),
              "category_name": a.get("category_name"), "platform": a.get("platform"),
              "source_platform": a.get("source_platform"), "path_example": a.get("path")}
    today = date.today().isoformat()
    pj = json.dumps(params, ensure_ascii=False)
    row = con.execute("SELECT id FROM katalog_live WHERE kategori=? AND nama=?", (kat, name)).fetchone()
    if row:
        con.execute("""UPDATE katalog_live SET resource_id=?, effect_id=?, nama_file=?, params=?, status_uji='jalan',
                       diuji_at=?, durasi_detik=COALESCE(?, durasi_detik) WHERE id=?""",
                    (rid, rid, name, pj, today, dur_s, row[0]))
    else:
        mx = con.execute("SELECT COALESCE(MAX(urutan),0) FROM katalog_live WHERE kategori=?", (kat,)).fetchone()[0]
        con.execute("""INSERT INTO katalog_live (kategori, nama, pro, urutan, sumber, catatan, diambil_at,
                       resource_id, effect_id, nama_file, params, status_uji, diuji_at, durasi_detik)
                       VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                    (kat, name, 0, mx + 1, "capcut_ui_textanim", f"panen UI panel Text > Animation ({typ})", today,
                     rid, rid, name, pj, "jalan", today, dur_s))
    cur = con.execute("SELECT id FROM aset WHERE kategori=? AND sumber='capcut_ui_live' AND nama_tampil=?", (kat, name))
    r = cur.fetchone()
    if r:
        con.execute("UPDATE aset SET resource_id=?, effect_id=?, durasi_default_detik=COALESCE(?, durasi_default_detik), status_uji='jalan', catatan=? WHERE id=?",
                    (rid, rid, dur_s, f"dipanen via UI panel Text>Animation {today}; type={typ}", r[0]))
    else:
        con.execute("""INSERT INTO aset (kategori, nama_enum, nama_tampil, bahasa, is_vip, resource_id, effect_id, md5,
                       durasi_default_detik, sumber, status_uji, catatan) VALUES (?,?,?,?,?,?,?,?,?,?,?,?)""",
                    (kat, name, name, "inggris", 1, rid, rid, "", dur_s, "capcut_ui_live", "jalan",
                     f"dipanen via UI panel Text>Animation {today}; type={typ}"))
    con.commit()

def do_cell(con, tab, col, row, skip_none=True):
    if skip_none and col == 0 and row == 0:
        return None  # 'None' = hapus animasi
    before = snap_anims()
    x, y = COLS[col], ROWS[row]
    L.click(x, y, wait=1.6)
    t0 = time.time(); found = None
    while time.time() - t0 < 6.0:
        cur = snap_anims()
        if cur != before:
            ids_before = {b[0] for b in before}
            d = L.read_lab()
            for ma in d["materials"].get("material_animations", []):
                for a in ma.get("animations", []):
                    if a.get("id") not in ids_before:
                        found = a
            if found is None:
                # replaced in-place (same id): cari yang beda nama/rid
                for ma in d["materials"].get("material_animations", []):
                    for a in ma.get("animations", []):
                        if (a.get("id"), a.get("type"), a.get("name"), a.get("resource_id")) not in before:
                            found = a
            break
        time.sleep(0.4)
    if found is None:
        print(f"  [{tab} {col},{row}] NO CHANGE")
        return None
    print(f"  [{tab} {col},{row}] {found.get('name')!r} rid={found.get('resource_id')} type={found.get('type')} dur={found.get('duration')} cat={found.get('category_name')}")
    save_anim(con, found)
    return found

def main():
    con = db_init()
    args = sys.argv[1:]
    tabs = [a for a in args if a in TABS] or ["in"]
    # pilih tab bila perlu (klik segmented control)
    for tab in tabs:
        L.click(TABS[tab], 118, wait=1.6)
        for r in range(4):
            for c in range(7):
                try:
                    do_cell(con, tab, c, r)
                except Exception as e:
                    print("  ERR", tab, c, r, repr(e))
                time.sleep(0.3)
    for k in ("animasi_teks_masuk", "animasi_teks_keluar", "animasi_teks_loop"):
        print(k, con.execute("SELECT COUNT(*) FROM katalog_live WHERE kategori=?", (k,)).fetchone()[0])
    con.close()

if __name__ == "__main__":
    main()
