"""Export bundles (draft JSON + cover + publish notes) for Google Drive / archival."""

from __future__ import annotations

import json
import re
import shutil
import zipfile
from datetime import datetime
from pathlib import Path
from typing import Dict, List

from . import config, media
from .patterns import COMMON_MANUAL_STEPS, BuildResult

_SAFE_RE = re.compile(r'[<>:"/\\|?*]+')


def safe_name(name: str) -> str:
    return _SAFE_RE.sub("_", name).strip().rstrip(".")


def slug(key: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", key.lower()).strip("-")


def export_bundle(result: BuildResult, batch_dir: Path) -> Path:
    info = result.info
    out = batch_dir / safe_name(result.draft_name)
    out.mkdir(parents=True, exist_ok=True)

    draft_dir = Path(result.draft_dir)
    for fname in ("draft_content.json", "draft_meta_info.json"):
        src = draft_dir / fname
        if src.is_file():
            shutil.copy2(src, out / fname)

    media.make_cover(result.cover_source, out / "cover.jpg", info.cover_title, info.cover_subtitle, info.cover_style)

    meta: Dict[str, object] = {
        "pattern_key": info.key,
        "pattern": info.name,
        "market": info.market,
        "draft_name": result.draft_name,
        "draft_folder": str(draft_dir),
        "template_title": info.title,
        "caption": info.caption,
        "hashtags": info.hashtags,
        "duration_seconds": info.duration,
        "slots": info.slots,
        "files": [p.name for p in sorted(out.iterdir()) if p.is_file()] + ["metadata.json", "README.md"],
    }
    (out / "metadata.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")

    lines: List[str] = [
        f"# {result.draft_name}",
        "",
        f"- **Pola:** {info.name} (`{info.key}`)",
        f"- **Pasar:** {'Non-Domestik (internasional)' if info.market == 'non_domestic' else 'Domestik (Indonesia)'}",
        f"- **Durasi / slot:** {info.duration:g} detik · {info.slots} slot",
        f"- **Judul template (kata kunci):** {info.title}",
        f"- **Caption:** {info.caption}",
        f"- **Hashtag:** {' '.join(info.hashtags)}",
        "",
        "## Isi bundle",
        "",
        "- `draft_content.json`, `draft_meta_info.json` — salinan draft hasil generate (format CapCut 10.1).",
        "- `cover.jpg` — cover siap pakai (1080×1920).",
        "- `metadata.json` — data mesin (judul, caption, hashtag, pola).",
        "",
        "## Catatan pola",
        "",
    ]
    lines += [f"- {n}" for n in info.notes]
    lines += ["", "## Checklist manual di CapCut (di luar otomasi)", ""]
    lines += [f"- [ ] {s}" for s in COMMON_MANUAL_STEPS]
    (out / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return out


def write_manifest(batch_dir: Path, batch_id: str, entries: List[Dict[str, object]]) -> Path:
    manifest = {
        "batch": batch_id,
        "generated_at": datetime.now().isoformat(timespec="seconds"),
        "capcut_drafts_dir": str(config.DRAFTS_DIR),
        "entries": entries,
    }
    path = batch_dir / "manifest.json"
    path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    return path


def zip_batch(batch_dir: Path, zip_path: Path) -> Path:
    if zip_path.exists():
        zip_path.unlink()
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for p in sorted(batch_dir.rglob("*")):
            if p.is_file():
                zf.write(p, p.relative_to(batch_dir.parent))
    return zip_path
