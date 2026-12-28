"""CLI: build CapCut drafts from the pattern registry and export Drive-ready bundles.

Examples (run from the "Capcut Creator" folder):
    python factory/build.py --list
    python factory/build.py                       # build every pattern (drafts in CapCut + dist bundles)
    python factory/build.py --pattern d_jj_loop   # build one pattern
    python factory/build.py --no-export           # drafts only
"""

from __future__ import annotations

import argparse
import sys
from datetime import datetime
from pathlib import Path
from typing import Dict, List

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from factory import config, export, patterns  # type: ignore
else:
    from . import config, export, patterns


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="CapCut Creator template factory")
    parser.add_argument("--list", action="store_true", help="list available patterns")
    parser.add_argument("--pattern", action="append", default=[], help="pattern key (repeatable); default: all")
    parser.add_argument("--name", default=None, help="override draft name (only with a single --pattern)")
    parser.add_argument("--drafts", default=None, help="CapCut drafts folder (default: localized CapCut path)")
    parser.add_argument("--batch", default=None, help="batch id / folder name under dist/ (default: timestamp)")
    parser.add_argument("--no-export", action="store_true", help="only create drafts, skip dist bundle")
    parser.add_argument("--no-drafts", action="store_true", help="only export bundles from existing drafts")
    args = parser.parse_args(argv)

    if args.list:
        print(f"{'key':<18} {'market':<13} {'dur':>5} {'slots':>5}  name")
        for key, info in patterns.list_patterns():
            print(f"{key:<18} {info.market:<13} {info.duration:>5g} {info.slots:>5}  {info.name}")
        return 0

    keys = args.pattern or [k for k, _ in patterns.list_patterns()]
    if args.name and len(keys) != 1:
        parser.error("--name can only be used with a single --pattern")

    drafts_dir = Path(args.drafts) if args.drafts else None
    batch_id = args.batch or datetime.now().strftime("%Y%m%d-%H%M")
    batch_dir = config.DIST_DIR / batch_id
    entries: List[Dict[str, object]] = []

    for key in keys:
        info = patterns.REGISTRY[key][0]
        name = args.name or info.draft_name
        if args.no_drafts:
            draft_dir = Path(config.DRAFTS_DIR) / name
        else:
            result = patterns.build_pattern(key, drafts_dir=drafts_dir, name=name)
            draft_dir = result.draft_dir
            print(f"[draft] {key:<18} -> {draft_dir}")
        if not args.no_export:
            if args.no_drafts:
                from factory.patterns import BuildResult
                result = BuildResult(info, name, draft_dir, _default_cover(info))
            out = export.export_bundle(result, batch_dir)
            print(f"[bundle] {key:<18} -> {out}")
            entries.append({
                "key": key, "name": name, "market": info.market, "title": info.title,
                "draft_dir": str(draft_dir), "bundle_dir": str(out),
            })

    if not args.no_export:
        export.write_manifest(batch_dir, batch_id, entries)
        zip_path = export.zip_batch(batch_dir, config.DIST_DIR / f"{batch_id}.zip")
        print(f"[manifest] {batch_dir / 'manifest.json'}")
        print(f"[zip]      {zip_path}")
    print(f"done: {len(keys)} pattern(s)")
    return 0


def _default_cover(info):
    """Pick a deterministic placeholder as cover source when --no-drafts is used."""
    from factory import media
    key = info.key
    palette = {
        "nd_daily_vlog": "city", "nd_weekend_story": "city", "nd_coming_soon": "teal",
        "nd_birthday": "pastel_pink", "nd_recap": "dusk", "d_jj_loop": "neon",
        "d_quotes": "rain", "d_birthday_cute": "pastel_pink", "d_jj_motor": "teal",
    }.get(key, "night")
    return media.placeholder(palette, 0, info.cover_title)


if __name__ == "__main__":
    raise SystemExit(main())
