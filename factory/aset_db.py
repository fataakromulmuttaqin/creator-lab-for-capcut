"""Query helper untuk database aset CapCut (6.725 aset: pyCapCut/Jianying + VectCutAPI/CapCut internasional).

Database: ``skill-pack/capcut-pro-editor/assets/capcut-aset-database/aset.db``
Tabel: ``aset`` (kategori, nama_enum, nama_tampil, bahasa, is_vip, resource_id, effect_id, md5,
durasi_default_detik, sumber, status_uji, catatan) + ``param_aset`` (parameter efek).
"""

from __future__ import annotations

import os
import sqlite3
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional

from . import config

DEFAULT_DB = config.ROOT / "skill-pack" / "capcut-pro-editor" / "assets" / "capcut-aset-database" / "aset.db"

KATEGORI = [
    "transisi", "filter", "efek_video", "efek_karakter", "font",
    "animasi_masuk", "animasi_keluar", "animasi_grup",
    "animasi_teks_masuk", "animasi_teks_keluar", "animasi_teks_loop",
    "efek_audio", "efek_suara", "efek_suara_karakter", "mask", "mix_mode", "speech_to_song",
]
SUMBER = ["pycapcut-0.0.4", "vectcutapi-capcut"]


def db_path(path: Optional[Path] = None) -> Path:
    p = Path(path or os.environ.get("CAPCUT_ASET_DB", DEFAULT_DB))
    if not p.is_file():
        raise FileNotFoundError(f"database aset tidak ditemukan: {p}")
    return p


def _connect(path: Optional[Path] = None) -> sqlite3.Connection:
    con = sqlite3.connect(db_path(path))
    con.row_factory = sqlite3.Row
    return con


def stats(path: Optional[Path] = None) -> List[Dict[str, Any]]:
    con = _connect(path)
    try:
        rows = con.execute(
            "SELECT kategori, sumber, COUNT(*) AS jumlah, SUM(bahasa='inggris') AS inggris, "
            "SUM(is_vip) AS vip, SUM(status_uji='jalan') AS jalan, SUM(status_uji='gagal') AS gagal "
            "FROM aset GROUP BY kategori, sumber ORDER BY kategori, sumber").fetchall()
        return [dict(r) for r in rows]
    finally:
        con.close()


def search(kategori: Optional[str] = None, sumber: Optional[str] = None,
           non_vip: Optional[bool] = None, query: Optional[str] = None,
           status: Optional[str] = None, limit: int = 50, path: Optional[Path] = None) -> List[Dict[str, Any]]:
    sql = "SELECT * FROM aset WHERE 1=1"
    args: List[Any] = []
    if kategori:
        sql += " AND kategori=?"
        args.append(kategori)
    if sumber:
        sql += " AND sumber=?"
        args.append(sumber)
    if non_vip is True:
        sql += " AND is_vip=0"
    elif non_vip is False:
        sql += " AND is_vip=1"
    if query:
        sql += " AND (nama_tampil LIKE ? OR nama_enum LIKE ?)"
        args += [f"%{query}%", f"%{query}%"]
    if status:
        sql += " AND status_uji=?"
        args.append(status)
    sql += " ORDER BY is_vip, nama_tampil LIMIT ?"
    args.append(int(limit))
    con = _connect(path)
    try:
        return [dict(r) for r in con.execute(sql, args).fetchall()]
    finally:
        con.close()


def params(aset_id: int, path: Optional[Path] = None) -> List[Dict[str, Any]]:
    con = _connect(path)
    try:
        return [dict(r) for r in con.execute(
            "SELECT nama, nilai_default, nilai_min, nilai_max FROM param_aset WHERE aset_id=? ORDER BY rowid",
            (aset_id,)).fetchall()]
    finally:
        con.close()


def find_exact(nama: str, kategori: Optional[str] = None, sumber: Optional[str] = None,
               path: Optional[Path] = None) -> List[Dict[str, Any]]:
    sql = "SELECT * FROM aset WHERE (nama_tampil=? OR nama_enum=?)"
    args: List[Any] = [nama, nama]
    if kategori:
        sql += " AND kategori=?"
        args.append(kategori)
    if sumber:
        sql += " AND sumber=?"
        args.append(sumber)
    sql += " ORDER BY sumber, is_vip"
    con = _connect(path)
    try:
        return [dict(r) for r in con.execute(sql, args).fetchall()]
    finally:
        con.close()


def mark_tested(keys: Iterable[str], status: str = "jalan", note: str = "",
                path: Optional[Path] = None) -> int:
    """Tandai aset yang sudah diuji di CapCut PC. ``keys``: ``'kategori:nama_enum'`` atau id numerik."""
    if status not in ("jalan", "gagal", "belum_diuji"):
        raise ValueError("status harus 'jalan', 'gagal', atau 'belum_diuji'")
    con = _connect(path)
    changed = 0
    try:
        for key in keys:
            key = str(key)
            if key.isdigit():
                cur = con.execute("UPDATE aset SET status_uji=?, catatan=COALESCE(NULLIF(?, ''), catatan) WHERE id=?",
                                  (status, note, int(key)))
            elif ":" in key:
                kat, name = key.split(":", 1)
                cur = con.execute(
                    "UPDATE aset SET status_uji=?, catatan=COALESCE(NULLIF(?, ''), catatan) "
                    "WHERE kategori=? AND nama_enum=? AND sumber='pycapcut-0.0.4'", (status, note, kat, name))
            else:
                cur = con.execute(
                    "UPDATE aset SET status_uji=?, catatan=COALESCE(NULLIF(?, ''), catatan) "
                    "WHERE nama_enum=? AND sumber='pycapcut-0.0.4'", (status, note, key))
            changed += cur.rowcount
        con.commit()
        return changed
    finally:
        con.close()
