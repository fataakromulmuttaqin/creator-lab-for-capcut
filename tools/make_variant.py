"""Buat varian visual draft dari style pack (transisi, filter, animasi teks).

Contoh (jalankan dari folder Capcut Creator):
    python tools/make_variant.py --list
    python tools/make_variant.py --base "ND-A Daily Vlog (demo)" --pack nd_daily_vlog:retro-film
    python tools/make_variant.py --base "ND-A Daily Vlog (demo)" --pack nd_daily_vlog:warm-golden --name "ND-A Daily Vlog (golden)"
    python tools/make_variant.py --base "D-A JJ Loop (demo)" --pack d_jj_loop:glitch-rave --seed 7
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

from factory import style_catalog, style_swap  # noqa: E402


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Buat varian visual draft CapCut dari style pack")
    ap.add_argument("--list", action="store_true", help="tampilkan semua style pack")
    ap.add_argument("--base", help="nama draft dasar (yang ada di folder draft CapCut)")
    ap.add_argument("--pack", help="style pack '<pola>:<pack_id>', mis. nd_daily_vlog:retro-film")
    ap.add_argument("--name", default=None, help="nama draft varian (default: '<base> - <label pack>')")
    ap.add_argument("--seed", default=None, help="seed pilihan animasi (default deterministik dari nama)")
    ap.add_argument("--drafts", default=None, help="folder draft CapCut (default: folder CapCut lokal)")
    args = ap.parse_args(argv)

    if args.list:
        print(f"{'ref':<34} {'label':<20} desc")
        for p in style_swap.list_packs():
            print(f"{p['ref']:<34} {p['label']:<20} {p['desc']}")
        return 0

    if not args.base or not args.pack:
        ap.error("--base dan --pack wajib diisi (atau pakai --list)")

    try:
        report = style_swap.make_variant(args.base, args.pack, args.name, seed=args.seed,
                                         drafts_dir=Path(args.drafts) if args.drafts else None)
    except (style_swap.StyleSwapError, FileNotFoundError) as e:
        print("GAGAL:", e)
        return 2

    print(f"varian dibuat : {report['out_name']}")
    print(f"folder        : {report['out_dir']}")
    print(f"style pack    : {report['pack']} ({report['pack_label']})")
    print(f"diganti       : transisi={report['transitions_swapped']} filter={report['filters_swapped']} "
          f"animasi={report['animations_swapped']}")
    print("buka CapCut / kembali ke Home untuk melihat draft varian (mungkin perlu restart).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
