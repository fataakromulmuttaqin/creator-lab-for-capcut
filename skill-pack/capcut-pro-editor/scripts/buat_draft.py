#!/usr/bin/env python3
"""Buat draft CapCut dari pola siap pakai (skill capcut-pro-editor).

Contoh:
  python scripts/buat_draft.py --pola daily-vlog --bahan <folder-klip> \
      --judul "DAILY VLOG" --output <folder-draft-capcut> --nama "DAILY VLOG - Kota"

Wrapper ini memanggil factory di workspace CapCut Creator (default
C:\\Project Fata\\Capcut Creator, bisa dioverride lewat env CAPCUT_CREATOR_HOME).
--bahan  : folder berisi klip/foto (diurutkan nama file) -> disalin ke
           assets_bank/<tema>/slot_NN.<ext> lalu draft dibuat memakai bahan itu.
--judul  : judul template (kata kunci upload) untuk catatan/checklist; teks di
           dalam timeline mengikuti pola (bisa diganti manual di CapCut).
--output : folder draft CapCut tujuan (default: folder draft CapCut lokal).
--nama   : nama draft (default: nama bawaan pola).
"""
import argparse
import os
import shutil
import sys
from pathlib import Path

CREATOR_HOME = Path(os.environ.get("CAPCUT_CREATOR_HOME", r"C:\Project Fata\Capcut Creator"))

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

sys.path.insert(0, str(CREATOR_HOME))
from factory import config, patterns  # noqa: E402

# pola (nama skill) -> (key registry, tema assets_bank, catatan)
POLA = {
    "daily-vlog": ("nd_daily_vlog", "nd_daily_vlog_city"),
    "weekend-story": ("nd_weekend_story", "nd_weekend_newyork"),
    "coming-soon": ("nd_coming_soon", "nd_coming_soon"),
    "birthday": ("nd_birthday", "nd_birthday_pastel"),
    "recap": ("nd_recap", "nd_recap"),
    "jj": ("d_jj_loop", "d_jj_foto"),
    "quotes": ("d_quotes", "d_quotes_galau"),
    "birthday-cute": ("d_birthday_cute", "d_birthday_cute"),
    "jj-motor": ("d_jj_motor", "d_jj_motor"),
}
MEDIA_EXT = (".mp4", ".mov", ".m4v", ".webm", ".jpg", ".jpeg", ".png", ".gif")


def import_bahan(bahan: Path, theme: str) -> int:
    files = sorted(p for p in bahan.iterdir() if p.is_file() and p.suffix.lower() in MEDIA_EXT)
    if not files:
        raise SystemExit(f"tidak ada file media di {bahan}")
    out = config.BANK_DIR / theme
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob("slot_*.*"):
        old.unlink()
    for i, src in enumerate(files):
        shutil.copy2(src, out / f"slot_{i:02d}{src.suffix.lower()}")
    return len(files)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Buat draft CapCut dari pola siap pakai")
    ap.add_argument("--pola", required=True, choices=sorted(POLA), help="pola template")
    ap.add_argument("--bahan", default=None, help="folder klip/foto (opsional; kalau kosong pakai assets_bank yang ada)")
    ap.add_argument("--judul", default=None, help="judul template untuk checklist upload")
    ap.add_argument("--output", default=None, help="folder draft CapCut tujuan")
    ap.add_argument("--nama", default=None, help="nama draft")
    args = ap.parse_args(argv)

    key, theme = POLA[args.pola]
    info = patterns.REGISTRY[key][0]
    if args.bahan:
        n = import_bahan(Path(args.bahan), theme)
        print(f"bahan diimpor: {n} file -> assets_bank/{theme}/slot_NN.*")

    drafts_dir = Path(args.output) if args.output else None
    name = args.nama or info.draft_name
    result = patterns.build_pattern(key, drafts_dir=drafts_dir, name=name)
    print(f"draft dibuat : {result.draft_name}")
    print(f"folder       : {result.draft_dir}")
    print(f"pola/pasar   : {info.name} / {info.market} | {info.duration:g} dtk, {info.slots} slot")
    if args.judul:
        print(f"judul upload : {args.judul} (judul kata kunci untuk upload; teks di timeline ikut pola)")
    print("catatan pola :")
    for note in info.notes:
        print("  -", note)
    print("langkah manual berikutnya: buka CapCut Desktop -> cek preview -> musik library commercial -> "
          "copyright check -> upload template (judul, caption, hashtag, monetisasi ON).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
