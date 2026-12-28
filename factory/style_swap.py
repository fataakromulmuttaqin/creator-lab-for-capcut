"""Create visual style variants of generated drafts using ``style_catalog`` style packs.

Yang ditukar (tanpa mengubah susunan timeline / media / teks):
  - material transisi  -> diganti sesuai pool ``transitions`` pack (durasi & is_overlap ikut default)
  - material filter    -> diganti sesuai pool ``filters`` pack (nama + intensitas)
  - animasi teks       -> in/out/loop diganti dari pool ``text_intro`` / ``text_outro`` / ``text_loop``
  - animasi video      -> in/out diganti dari pool ``video_intro`` / ``video_outro`` (jika ada)
"""

from __future__ import annotations

import json
import random
import shutil
from pathlib import Path
from typing import Any, Dict, List, Optional

from pycapcut.draft_folder import _refresh_cloned_draft
from pycapcut.metadata import FilterType, IntroType, OutroType, TextIntro, TextLoopAnim, TextOutro, TransitionType

from . import config, style_catalog


class StyleSwapError(Exception):
    pass


def list_packs() -> List[Dict[str, str]]:
    out = []
    for key, packs in style_catalog.PATTERN_STYLE_PACKS.items():
        for pack in packs:
            out.append({"pattern": key, "id": pack["id"], "ref": f"{key}:{pack['id']}", "label": pack["label"],
                        "desc": pack["desc"]})
    return out


def get_pack(pack_key: str, pack_id: str) -> Dict[str, Any]:
    packs = style_catalog.PATTERN_STYLE_PACKS.get(pack_key, [])
    for pack in packs:
        if pack["id"] == pack_id:
            return pack
    raise StyleSwapError(f"style pack '{pack_key}:{pack_id}' tidak ada")


def pattern_of(pack_key: str) -> str:
    return pack_key


def _swap_transitions(content: Dict[str, Any], names: List[str], rng: random.Random) -> int:
    mats = content["materials"].get("transitions", [])
    if not mats or not names:
        return 0
    changed = 0
    for i, mat in enumerate(mats):
        meta = TransitionType[names[i % len(names)]].value
        old_duration = mat.get("duration") or meta.default_duration
        mat["name"] = meta.name
        mat["effect_id"] = meta.effect_id
        mat["resource_id"] = meta.resource_id
        # pertahankan durasi asli agar pacing timeline tidak berubah
        mat["duration"] = old_duration
        mat["is_overlap"] = meta.is_overlap
        changed += 1
    return changed


def _swap_filters(content: Dict[str, Any], filters: List[Dict[str, Any]], rng: random.Random) -> int:
    targets = [m for m in content["materials"].get("effects", []) if m.get("type") == "filter"]
    if not targets or not filters:
        return 0
    for i, mat in enumerate(targets):
        spec = filters[i % len(filters)]
        meta = FilterType[spec["name"]].value
        mat["name"] = meta.name
        mat["effect_id"] = meta.effect_id
        mat["resource_id"] = meta.resource_id
        mat["value"] = round(float(spec["intensity"]) / 100.0, 4)
    return len(targets)


def _swap_animations(content: Dict[str, Any], pack: Dict[str, Any], rng: random.Random) -> int:
    target = {
        ("text", "in"): ("text_intro", TextIntro),
        ("text", "out"): ("text_outro", TextOutro),
        ("text", "loop"): ("text_loop", TextLoopAnim),
        ("video", "in"): ("video_intro", IntroType),
        ("video", "out"): ("video_outro", OutroType),
    }
    changed = 0
    for holder in content["materials"].get("material_animations", []):
        for anim in holder.get("animations", []):
            kind = "text" if anim.get("material_type") == "sticker" else "video"
            entry = target.get((kind, anim.get("type")))
            if not entry:
                continue
            field, enum = entry
            pool = pack.get(field) or []
            if not pool:
                continue
            meta = enum[rng.choice(pool)].value
            anim["name"] = meta.title
            anim["id"] = meta.effect_id
            anim["resource_id"] = meta.resource_id
            changed += 1
    return changed


def make_variant(base_name: str, pack_ref: str, out_name: Optional[str] = None, *,
                 seed: Optional[Any] = None, drafts_dir: Optional[Path] = None) -> Dict[str, Any]:
    """Salin draft ``base_name`` menjadi ``out_name`` lalu tukar transisi/filter/animasi sesuai style pack."""
    if ":" not in pack_ref:
        raise StyleSwapError("format style pack harus '<pola>:<pack_id>', contoh nd_daily_vlog:retro-film")
    pack_key, pack_id = pack_ref.split(":", 1)
    pack = get_pack(pack_key, pack_id)

    root = Path(drafts_dir or config.DRAFTS_DIR)
    base_dir = root / base_name
    if not base_dir.is_dir():
        raise FileNotFoundError(f"draft dasar '{base_name}' tidak ditemukan di {root}")
    out_name = out_name or f"{base_name} - {pack['label']}"
    out_dir = root / out_name
    if out_dir.exists():
        shutil.rmtree(out_dir)

    shutil.copytree(base_dir, out_dir)
    _refresh_cloned_draft(str(out_dir), out_name, str(root))

    content_path = out_dir / "draft_content.json"
    content = json.loads(content_path.read_text(encoding="utf-8"))
    rng = random.Random(str(seed) if seed is not None else f"{base_name}|{pack_ref}")

    report = {
        "base": base_name,
        "out_name": out_name,
        "out_dir": str(out_dir),
        "pack": pack_ref,
        "pack_label": pack["label"],
        "transitions_swapped": _swap_transitions(content, pack.get("transitions", []), rng),
        "filters_swapped": _swap_filters(content, pack.get("filters", []), rng),
        "animations_swapped": _swap_animations(content, pack, rng),
    }
    dumped = json.dumps(content, ensure_ascii=False)
    content_path.write_text(dumped, encoding="utf-8")
    # CapCut 10.x mirror copy (kalau draft dasar pernah dibuka/disimpan CapCut)
    mirror = out_dir / "Timelines" / content["id"] / "draft_content.json"
    if mirror.is_file():
        mirror.write_text(dumped, encoding="utf-8")
    # meta: sesuaikan nama file/draft
    meta_path = out_dir / "draft_meta_info.json"
    if meta_path.is_file():
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        meta["draft_name"] = out_name
        meta["draft_fold_path"] = str(out_dir).replace("\\", "/")
        meta_path.write_text(json.dumps(meta, ensure_ascii=False), encoding="utf-8")
    return report
