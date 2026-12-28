"""Fase 3: panen SFX via UI (tab Audio > Sounds effects > search keyword) -> draft_content.json -> aset.db.

Alur: ketik keyword di search box (360,105) -> Enter -> daftar hasil baris (bukan grid):
  baris i (0-based) center y ≈ 148 + 59*i; klik baris -> tombol '+' teal muncul di sisi kanan baris
  (dideteksi find_plus_right area x 540..672) -> klik '+' -> material audio (type='sound', effect_id=ID SFX)
  tertulis ke materials.audios (autosave instan).
"""
import json, os, sys, time
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import capcut_live as L
from harvest_fonts import db_init
from harvest_common import find_plus_right
from win_clip import set_clip

SEARCH = (360, 105)
ROW0_Y = 148
ROW_PITCH = 59

def snap_audios():
    d = L.read_lab()
    return [(a.get("id"), a.get("name"), a.get("effect_id"), a.get("duration")) for a in d["materials"].get("audios", [])]

def save_sfx(con, a):
    kat = "efek_suara"
    name = (a.get("name") or "").strip()
    eid = a.get("effect_id") or a.get("resource_id") or ""
    dur_s = round((a.get("duration") or 0) / 1_000_000, 3) or None
    params = {"effect_id": eid, "resource_id": a.get("resource_id") or "", "duration": a.get("duration"),
              "category_id": a.get("category_id"), "category_name": a.get("category_name"), "app_id": a.get("app_id"),
              "copyright_limit_type": a.get("copyright_limit_type"), "type": a.get("type"),
              "request_id": a.get("request_id")}
    today = date.today().isoformat()
    pj = json.dumps(params, ensure_ascii=False)
    row = con.execute("SELECT id FROM katalog_live WHERE kategori=? AND nama=?", (kat, name)).fetchone()
    if row:
        con.execute("""UPDATE katalog_live SET resource_id=?, effect_id=?, nama_file=?, params=?, status_uji='jalan',
                       diuji_at=?, durasi_detik=COALESCE(?, durasi_detik) WHERE id=?""",
                    (eid, eid, name, pj, today, dur_s, row[0]))
    else:
        mx = con.execute("SELECT COALESCE(MAX(urutan),0) FROM katalog_live WHERE kategori=?", (kat,)).fetchone()[0]
        con.execute("""INSERT INTO katalog_live (kategori, nama, pro, urutan, sumber, catatan, diambil_at,
                       resource_id, effect_id, nama_file, params, status_uji, diuji_at, durasi_detik)
                       VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                    (kat, name, 0, mx + 1, "capcut_ui_sfx", "panen UI Audio > Sounds effects (search)", today,
                     eid, eid, name, pj, "jalan", today, dur_s))
    cur = con.execute("SELECT id FROM aset WHERE kategori=? AND sumber='capcut_ui_live' AND nama_tampil=?", (kat, name))
    r = cur.fetchone()
    if r:
        con.execute("UPDATE aset SET resource_id=?, effect_id=?, durasi_default_detik=COALESCE(?, durasi_default_detik), status_uji='jalan', catatan=? WHERE id=?",
                    (eid, eid, dur_s, f"dipanen via UI Audio>SFX {today}; category={a.get('category_name')}", r[0]))
    else:
        con.execute("""INSERT INTO aset (kategori, nama_enum, nama_tampil, bahasa, is_vip, resource_id, effect_id, md5,
                       durasi_default_detik, sumber, status_uji, catatan) VALUES (?,?,?,?,?,?,?,?,?,?,?,?)""",
                    (kat, name, name, "inggris", 0, eid, eid, "", dur_s, "capcut_ui_live", "jalan",
                     f"dipanen via UI Audio>SFX {today}; category={a.get('category_name')}"))
    con.commit()

def search(keyword):
    L.click(SEARCH[0], SEARCH[1], wait=0.4)
    L.hotkey(0x11, 0x41, wait=0.1)
    set_clip(keyword)
    L.hotkey(0x11, 0x56, wait=0.3)
    L.key(0x0D, wait=1.6)

def do_row(con, kw, i):
    y = ROW0_Y + ROW_PITCH * i
    before = snap_audios()
    L.click(250, y, wait=1.4)
    plus = find_plus_right()
    if plus is None or abs(plus[1] - y) > 42:
        print(f"  [{kw} r{i}] no plus near row (plus={plus})")
        return None
    L.click(plus[0], plus[1], wait=0.8)
    t0 = time.time(); found = None
    while time.time() - t0 < 8.0:
        cur = snap_audios()
        if cur != before:
            d = L.read_lab()
            ids_before = {b[0] for b in before}
            new = [a for a in d["materials"].get("audios", []) if a.get("id") not in ids_before]
            found = new[-1] if new else d["materials"]["audios"][-1]
            break
        time.sleep(0.4)
    if found is None:
        print(f"  [{kw} r{i}] NO CHANGE after + at {plus}")
        return None
    print(f"  [{kw} r{i}] {found.get('name')!r} eid={found.get('effect_id')} dur={round((found.get('duration') or 0)/1e6,2)}s cat={found.get('category_name')}")
    save_sfx(con, found)
    return found

KEYWORDS = ["whoosh", "swoosh", "click", "camera shutter", "ding", "pop", "riser", "impact",
            "glitch", "sparkle", "typing", "bell", "boom", "transition", "notification", "paper"]

def main():
    con = db_init()
    kws = sys.argv[1:] or KEYWORDS
    for kw in kws:
        print("==", kw)
        search(kw)
        for i in range(6):
            try:
                do_row(con, kw, i)
            except Exception as e:
                print("  ERR", kw, i, repr(e))
            time.sleep(0.25)
    n = con.execute("SELECT COUNT(*) FROM katalog_live WHERE kategori='efek_suara'").fetchone()[0]
    print("katalog_live efek_suara:", n)
    con.close()

if __name__ == "__main__":
    main()
