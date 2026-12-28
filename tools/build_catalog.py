"""Validate style_catalog against pycapcut.metadata and write ASSET_CATALOG.md + factory/asset_catalog.json."""
import json
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass
sys.path.insert(0, str(ROOT))

from factory import patterns, style_catalog  # noqa: E402
from pycapcut.metadata import (  # noqa: E402
    AudioSceneEffectType, FilterType, FontType, GroupAnimationType, IntroType, OutroType,
    TextIntro, TextLoopAnim, TextOutro, ToneEffectType, TransitionType,
    VideoCharacterEffectType, VideoSceneEffectType,
)

ENUMS = {
    "transitions": TransitionType,
    "filters": FilterType,
    "video_effects": VideoSceneEffectType,
    "video_intro": IntroType,
    "video_outro": OutroType,
    "group_animations": GroupAnimationType,
    "text_intro": TextIntro,
    "text_outro": TextOutro,
    "text_loop": TextLoopAnim,
    "audio_scene": AudioSceneEffectType,
    "tone": ToneEffectType,
    "fonts": FontType,
}

errors = []


def check(kind: str, name: str, where: str) -> None:
    enum = ENUMS[kind]
    if name not in enum.__members__:
        errors.append(f"{where}: {kind}.{name} NOT FOUND")
        return
    if getattr(enum[name].value, "is_vip", False):
        errors.append(f"{where}: {kind}.{name} is VIP")


# --- validate pools ---------------------------------------------------------
for kind, tags in style_catalog.NON_VIP_POOLS.items():
    if kind == "tone":
        for name in tags:
            check("tone", name, "pool tone")
        continue
    for tag, names in tags.items():
        for name in names:
            check(kind, name, f"pool {kind}/{tag}")

for kind, names in style_catalog.VERIFIED_IN_10_1.items():
    if kind == "video_effects_vip":
        for name in names:
            if name not in VideoSceneEffectType.__members__:
                errors.append(f"verified vip: {name} not found")
            elif not VideoSceneEffectType[name].value.is_vip:
                errors.append(f"verified vip: {name} should be VIP")
        continue
    for name in names:
        enum = ENUMS[kind]
        if name not in enum.__members__:
            errors.append(f"verified {kind}.{name} NOT FOUND")

# --- validate per-pattern packs --------------------------------------------
for key, packs in style_catalog.PATTERN_STYLE_PACKS.items():
    if key not in patterns.REGISTRY:
        errors.append(f"pack key {key} not in pattern registry")
        continue
    for pack in packs:
        where = f"pack {key}/{pack['id']}"
        for name in pack.get("transitions", []):
            check("transitions", name, where)
        for f in pack.get("filters", []):
            check("filters", f["name"], where)
            if not (0 < f["intensity"] <= 100):
                errors.append(f"{where}: bad intensity {f}")
        for field, kind in (("text_intro", "text_intro"), ("text_outro", "text_outro"), ("text_loop", "text_loop"),
                            ("video_intro", "video_intro"), ("video_outro", "video_outro")):
            for name in pack.get(field, []):
                check(kind, name, where)
        for role, names in pack.get("fonts", {}).items():
            for name in names:
                check("fonts", name, where)
        for name in pack.get("effects_ref", []):
            check("video_effects", name, where)

if errors:
    print("VALIDATION ERRORS:")
    for e in errors:
        print(" -", e)
    sys.exit(1)

# --- stats ------------------------------------------------------------------
stats = {}
for kind, enum in ENUMS.items():
    total = len(list(enum))
    nonvip = sum(1 for e in enum if not getattr(e.value, "is_vip", False))
    stats[kind] = {"total": total, "non_vip": nonvip, "vip": total - nonvip}
char_total = len(list(VideoCharacterEffectType))
char_nonvip = sum(1 for e in VideoCharacterEffectType if not e.value.is_vip)
stats["character_effects"] = {"total": char_total, "non_vip": char_nonvip, "vip": char_total - char_nonvip}

# --- JSON -------------------------------------------------------------------
catalog_json = {
    "generated": date.today().isoformat(),
    "source": "pycapcut.metadata (snapshot 2025-08) + uji CapCut Desktop 10.1.0.4336",
    "stats": stats,
    "verified_in_10_1": style_catalog.VERIFIED_IN_10_1,
    "non_vip_pools": style_catalog.NON_VIP_POOLS,
    "pattern_style_packs": style_catalog.PATTERN_STYLE_PACKS,
}
(ROOT / "factory" / "asset_catalog.json").write_text(
    json.dumps(catalog_json, ensure_ascii=False, indent=2), encoding="utf-8")

# --- Markdown ---------------------------------------------------------------
L = []
L.append("# Katalog Aset Non-VIP — CapCut Creator Factory")
L.append("")
L.append(f"Digenerate otomatis oleh `tools/build_catalog.py` ({date.today().isoformat()}) dari `pycapcut.metadata` "
         "(snapshot katalog 25-08) + hasil uji CapCut Desktop 10.1.0.4336. Semua nama di bawah sudah divalidasi "
         "ada di enum pyCapCut dan **bukan VIP/Pro**, jadi aman untuk template yang bisa dipakai user gratis.")
L.append("")
L.append("## Ringkasan jumlah aset")
L.append("")
L.append("| Kategori | Enum | Total | Non-VIP | VIP |")
L.append("|---|---|---:|---:|---:|")
labels = [
    ("transitions", "Transisi", "TransitionType"), ("filters", "Filter", "FilterType"),
    ("video_effects", "Efek video", "VideoSceneEffectType"), ("character_effects", "Efek karakter", "VideoCharacterEffectType"),
    ("video_intro", "Animasi masuk video", "IntroType"), ("video_outro", "Animasi keluar video", "OutroType"),
    ("group_animations", "Animasi grup", "GroupAnimationType"),
    ("text_intro", "Animasi masuk teks", "TextIntro"), ("text_outro", "Animasi keluar teks", "TextOutro"),
    ("text_loop", "Animasi loop teks", "TextLoopAnim"),
    ("audio_scene", "Efek audio scene", "AudioSceneEffectType"), ("tone", "Tone/voice", "ToneEffectType"),
    ("fonts", "Font", "FontType"),
]
for k, label, enum_name in labels:
    s = stats[k]
    L.append(f"| {label} | `{enum_name}` | {s['total']} | {s['non_vip']} | {s['vip']} |")
L.append("| Mask / Mix mode | `MaskType` / `MixModeType` | 6 / 10 | 6 / 10 | 0 / 0 |")
L.append("")
L.append("## Pool non-VIP per kategori & suasana")
L.append("")
cat_titles = {
    "transitions": "Transisi", "filters": "Filter", "video_effects": "Efek video", "video_intro": "Animasi masuk video",
    "video_outro": "Animasi keluar video", "group_animations": "Animasi grup", "text_intro": "Animasi masuk teks",
    "text_outro": "Animasi keluar teks", "text_loop": "Animasi loop teks", "audio_scene": "Efek audio",
    "fonts": "Font",
}
for kind in ("transitions", "filters", "video_effects", "video_intro", "video_outro", "group_animations",
             "text_intro", "text_outro", "text_loop", "audio_scene", "fonts"):
    L.append(f"### {cat_titles.get(kind, kind)}")
    L.append("")
    for tag, names in style_catalog.NON_VIP_POOLS[kind].items():
        L.append(f"- **{tag}** ({len(names)}): " + " · ".join(f"`{n}`" for n in names))
    L.append("")
L.append("### Tone / voice")
L.append("")
L.append("- " + " · ".join(f"`{n}`" for n in style_catalog.NON_VIP_POOLS["tone"]))
L.append("")
L.append("## Sudah terverifikasi tampil di CapCut 10.1.0.4336")
L.append("")
for kind, names in style_catalog.VERIFIED_IN_10_1.items():
    L.append(f"- **{kind}**: " + " · ".join(f"`{n}`" for n in names))
L.append("")
L.append("> Nama di luar daftar terverifikasi tetap non-VIP di katalog, tapi belum diuji satu per satu di CapCut 10.1; "
         "cek 1x di aplikasi sebelum dipakai massal. Bubble, fancy text, dan sticker tidak punya katalog di pyCapCut.")
L.append("")
L.append("## Style Pack per pola")
L.append("")
L.append("Style pack = kombinasi pilihan non-VIP untuk satu pola. Dipakai oleh `tools/make_variant.py` untuk membuat "
         "varian visual draft (transisi, filter, animasi teks) dari draft hasil `factory/build.py`.")
L.append("")
pack_keys = [
    ("nd_daily_vlog", "ND-A Daily Vlog"), ("nd_weekend_story", "ND-B Weekend Story"),
    ("nd_coming_soon", "ND-C Coming Soon"), ("nd_birthday", "ND-D Birthday Aesthetic"),
    ("nd_recap", "ND-E January Recap"), ("d_jj_loop", "D-A JJ Loop"), ("d_quotes", "D-B Quotes Galau"),
    ("d_birthday_cute", "D-C Birthday Cute"), ("d_jj_motor", "D-D JJ Motor Cinematic"),
]
for pkey, plabel in pack_keys:
    packs = style_catalog.PATTERN_STYLE_PACKS.get(pkey, [])
    L.append(f"### {plabel} (`{pkey}`)")
    L.append("")
    for pack in packs:
        L.append(f"#### {pack['label']} — `{pkey}:{pack['id']}`")
        L.append("")
        L.append(pack["desc"])
        L.append("")
        if pack.get("transitions"):
            L.append("- **Transisi:** " + " · ".join(f"`{n}`" for n in pack["transitions"]))
        if pack.get("filters"):
            L.append("- **Filter:** " + " · ".join(f"`{f['name']}` {f['intensity']}%" for f in pack["filters"]))
        for fld, lbl in (("text_intro", "Teks masuk"), ("text_outro", "Teks keluar"), ("text_loop", "Teks loop"),
                         ("video_intro", "Video masuk"), ("video_outro", "Video keluar")):
            if pack.get(fld):
                L.append(f"- **{lbl}:** " + " · ".join(f"`{n}`" for n in pack[fld]))
        if pack.get("fonts"):
            L.append("- **Font:** " + "; ".join(f"{role}: " + ", ".join(f"`{n}`" for n in names)
                                                 for role, names in pack["fonts"].items()))
        if pack.get("effects_ref"):
            L.append("- **Efek video (referensi):** " + " · ".join(f"`{n}`" for n in pack["effects_ref"]))
        L.append(f"- _{pack.get('notes', '')}_")
        L.append("")

(ROOT / "ASSET_CATALOG.md").write_text("\n".join(L) + "\n", encoding="utf-8")
pool_count = 0
for tags in style_catalog.NON_VIP_POOLS.values():
    pool_count += len(tags) if isinstance(tags, list) else sum(len(v) for v in tags.values())
print("validated OK; wrote factory/asset_catalog.json and ASSET_CATALOG.md")
print("packs:", sum(len(v) for v in style_catalog.PATTERN_STYLE_PACKS.values()),
      "| non-vip pool names:", pool_count)
