"""CLI Creator Lab for CapCut: `python -m creator_lab plan --theme travel_dump --dir <folder>`."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .core.plan import build_plan, list_themes


def _print_summary(plan: dict) -> None:
    r = plan["ringkasan"]
    th = plan["theme"]
    print(f"Creator Lab for CapCut plan — {th['nama']} ({th['id']}) · mode L1 · ordering={th['ordering']} · seed={plan['seed']}")
    print(f"Folder: {plan['dir']}")
    print(f"Kandidat lolos {r['kandidat_lolos']} · ditolak {r['ditolak']} · skip {r['skip']} · "
          f"slot terisi {r['slot_terisi']}/{r['slot_dibutuhkan']} · {r['waktu_detik']} dtk")
    print()
    print(f"{'#':>2}  {'role':<11} {'file':<26} {'tipe':<6} {'skor':>6}  alasan")
    for s in plan["slots"]:
        w = ""
        if s.get("best_window"):
            w = f"  window {s['best_window']['start']:.2f}–{s['best_window']['end']:.2f} dtk"
        flag = f" [{s['pool']}]" if s.get("pool") else ""
        print(f"{s['urutan']:>2}  {s['role']:<11} {s['file']:<26} {s['tipe']:<6} {s['skor']['final']:>6.1f}  {s['alasan']}{w}{flag}")
    if plan["warnings"]:
        print("\nWarnings:")
        for w in plan["warnings"]:
            print("  -", w)
    if plan["ditolak"]:
        print("\nDitolak:")
        for d in plan["ditolak"]:
            print(f"  - {d['file']}: {d['alasan']}")
    if plan["skip"]:
        print("\nSkip:")
        for d in plan["skip"]:
            print(f"  - {d['file']}: {d['alasan']}")


def main(argv: list[str] | None = None) -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    ap = argparse.ArgumentParser(prog="creator-lab", description="Creator Lab for CapCut — Template Studio (auto-pick L1, builder draft CapCut, UI lokal)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("themes", help="daftar tema (ThemeSpec JSON)")
    pp = sub.add_parser("plan", help="buat rencana pilihan aset otomatis (L1)")
    pp.add_argument("--theme", required=True)
    pp.add_argument("--dir", required=True, dest="directory")
    pp.add_argument("--seed", type=int, default=42)
    pp.add_argument("--out", default=None, help="tulis plan JSON ke file")
    pp.add_argument("--json", action="store_true", help="cetak plan JSON ke stdout")
    pp.add_argument("--no-cache", action="store_true")
    bp = sub.add_parser("build", help="bangun draft CapCut nyata dari plan JSON (T2)")
    bp.add_argument("--theme", required=True)
    bp.add_argument("--plan", required=True, help="file plan JSON hasil `creator_lab plan --out`")
    bp.add_argument("--name", default=None, help="nama draft di CapCut Projects")
    bp.add_argument("--no-music", action="store_true")
    bp.add_argument("--out-dir", default=None)
    up = sub.add_parser("ui", help="jalankan UI lokal Creator Lab for CapCut (T3) di browser")
    up.add_argument("--port", type=int, default=8765)
    up.add_argument("--no-open", action="store_true")
    args = ap.parse_args(argv)

    if args.cmd == "themes":
        for t in list_themes():
            total = sum(int(s.get("count", 1)) for s in t.get("slots", []))
            print(f"{t['id']:<18} {t.get('nama', ''):<22} slots={total:<3} ordering={t.get('ordering', 'given'):<12} mood={t.get('mood', 'warm')}")
        return 0
    if args.cmd == "plan":
        plan = build_plan(args.theme, args.directory, seed=args.seed, use_cache=not args.no_cache)
        if args.json:
            print(json.dumps(plan, ensure_ascii=False, indent=2))
        else:
            _print_summary(plan)
        if args.out:
            Path(args.out).write_text(json.dumps(plan, ensure_ascii=False, indent=2), encoding="utf-8")
            print("plan ditulis:", args.out)
        return 0
    if args.cmd == "build":
        from .core.build import build_from_plan
        res = build_from_plan(args.theme, args.plan, draft_name=args.name, with_music=not args.no_music,
                              out_dir=args.out_dir)
        qa = res["qa"]
        print(f"Draft dibuat: {res['draft']}")
        print(f"  folder   : {res['draft_dir']}")
        print(f"  durasi   : {res['duration']} dtk · musik: {res['music']}")
        print(f"  aset     : font patched={res['font_patched']} · transisi={res['transisi']} · filter={res['filter']} · efek={res['efek']}")
        print(f"  sfx      : {res.get('sfx')} (patched {res.get('sfx_patched', 0)})")
        print(f"  animasi  : {[(a['type'], a['nama']) for a in res.get('animasi', [])]}")
        print(f"  cover    : {res['cover']}")
        print(f"  meta     : {res['meta']}")
        print(f"  QA       : {'OK' if qa['ok'] else 'GAGAL'} {qa['stats']}")
        for pr in qa["problems"]:
            print("    -", pr)
        return 0 if qa["ok"] else 2
    if args.cmd == "ui":
        from .web.server import serve
        serve(args.port, open_browser=not args.no_open)
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
