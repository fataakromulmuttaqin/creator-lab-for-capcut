"""Fase 1 konsolidasi: tambah tabel `katalog_live` di aset.db + ringkasan."""
import shutil
import sqlite3
import sys
from datetime import datetime

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
DB = r"C:\Project Fata\Capcut Creator\skill-pack\capcut-pro-editor\assets\capcut-aset-database\aset.db"
DB_INST = r"C:\Users\asus_\.config\opencode\skills\capcut-pro-editor\assets\capcut-aset-database\aset.db"

con = sqlite3.connect(DB)
con.execute("""
CREATE TABLE IF NOT EXISTS katalog_live (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    kategori TEXT NOT NULL,
    nama TEXT NOT NULL,
    pro INTEGER DEFAULT 0,
    urutan INTEGER,
    sumber TEXT DEFAULT 'capcut_ui',
    catatan TEXT,
    diambil_at TEXT,
    UNIQUE(kategori, nama)
)""")
con.execute("CREATE INDEX IF NOT EXISTS idx_katalog_live_kat ON katalog_live(kategori, urutan)")
con.commit()
print("katalog_live siap. aset total:", con.execute("SELECT COUNT(*) FROM aset").fetchone()[0])
print("katalog_live rows:", con.execute("SELECT COUNT(*) FROM katalog_live").fetchone()[0])
for r in con.execute("SELECT sumber, COUNT(*) FROM aset GROUP BY sumber"):
    print("  aset", r)
print("status_uji:", con.execute("SELECT status_uji, COUNT(*) FROM aset GROUP BY status_uji").fetchall())
con.close()
try:
    shutil.copy2(DB, DB_INST)
    print("installed DB copy disinkronkan")
except Exception as e:
    print("skip copy installed:", e)
