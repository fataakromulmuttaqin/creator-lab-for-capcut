"""CLI query database aset CapCut (6.725 aset).

Contoh (dari folder Capcut Creator):
    python tools/aset.py stats
    python tools/aset.py search transisi --sumber vectcutapi-capcut --limit 30
    python tools/aset.py search font -q caveat
    python tools/aset.py search efek_video --sumber vectcutapi-capcut -q flash
    python tools/aset.py params "Black Flash" --kategori efek_video
    python tools/aset.py mark "transisi:叠化" "filter:冷蓝" --status jalan
"""
import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass
sys.path.insert(0, str(ROOT))

from factory import aset_db  # noqa: E402


def _print_rows(rows, show_params=False, db=None):
    for r in rows:
        vip = "VIP" if r["is_vip"] else "non-VIP"
        extra = []
        if r.get("durasi_default_detik"):
            extra.append(f"{r['durasi_default_detik']:.2f}s")
        if r.get("status_uji") and r["status_uji"] != "belum_diuji":
            extra.append(r["status_uji"])
        print(f"[{r['id']:>5}] {r['kategori']:<20} {r['sumber']:<18} {vip:<7} {r['nama_tampil']}  ({r['nama_enum']})"
              + ("  | " + ", ".join(extra) if extra else ""))
        if show_params:
            for p in aset_db.params(r["id"], db):
                print(f"          param {p['nama']}: default={p['nilai_default']} range={p['nilai_min']}..{p['nilai_max']}")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Query database aset CapCut")
    ap.add_argument("--db", default=None, help="path aset.db (default: salinan di skill-pack)")
    sub = ap.add_subparsers(dest="cmd", required=True)

    sub.add_parser("stats", help="ringkasan jumlah aset")

    sp = sub.add_parser("search", help="cari aset")
    sp.add_argument("kategori", nargs="?", default=None)
    sp.add_argument("--sumber", choices=aset_db.SUMBER, default=None)
    sp.add_argument("--vip", action="store_true", help="hanya VIP")
    sp.add_argument("--semua", action="store_true", help="termasuk VIP (default non-VIP)")
    sp.add_argument("-q", "--query", default=None)
    sp.add_argument("--status", choices=["belum_diuji", "jalan", "gagal"], default=None)
    sp.add_argument("--limit", type=int, default=30)
    sp.add_argument("--params", action="store_true", help="tampilkan parameter efek")

    pp = sub.add_parser("params", help="lihat parameter sebuah aset")
    pp.add_argument("nama")
    pp.add_argument("--kategori", default=None)
    pp.add_argument("--sumber", default=None)

    mp = sub.add_parser("mark", help="tandai aset sudah diuji di CapCut PC")
    mp.add_argument("keys", nargs="+", help="'kategori:nama_enum' atau id numerik")
    mp.add_argument("--status", choices=["jalan", "gagal", "belum_diuji"], default="jalan")
    mp.add_argument("--catatan", default="")

    args = ap.parse_args(argv)
    db = Path(args.db) if args.db else None

    if args.cmd == "stats":
        rows = aset_db.stats(db)
        print(f"{'kategori':<22} {'sumber':<18} {'jml':>5} {'inggris':>7} {'vip':>5} {'jalan':>5} {'gagal':>5}")
        for r in rows:
            print(f"{r['kategori']:<22} {r['sumber']:<18} {r['jumlah']:>5} {r['inggris']:>7} {r['vip']:>5} "
                  f"{r['jalan']:>5} {r['gagal']:>5}")
        return 0

    if args.cmd == "search":
        non_vip = None if args.semua else (False if args.vip else True)
        rows = aset_db.search(args.kategori, args.sumber, non_vip, args.query, args.status, args.limit, db)
        print(f"{len(rows)} hasil")
        _print_rows(rows, show_params=args.params, db=db)
        return 0

    if args.cmd == "params":
        rows = aset_db.find_exact(args.nama, args.kategori, args.sumber, db)
        if not rows:
            print("tidak ditemukan")
            return 1
        _print_rows(rows, show_params=True, db=db)
        return 0

    if args.cmd == "mark":
        n = aset_db.mark_tested(args.keys, args.status, args.catatan, db)
        print(f"{n} baris diupdate -> status_uji={args.status}")
        return 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
