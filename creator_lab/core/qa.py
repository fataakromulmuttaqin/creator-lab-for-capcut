"""QA draft CapCut: cek struktur draft_content.json + cover (adaptasi factory-qa + aturan watermark/cover)."""
from __future__ import annotations

import json
import os
from pathlib import Path


def qa_draft(draft_dir: str | Path, expect_music: bool = True) -> dict:
    d = Path(draft_dir)
    p = d / "draft_content.json"
    problems: list[str] = []
    if not p.exists():
        return {"ok": False, "problems": ["draft_content.json tidak ada"], "stats": {}}
    try:
        c = json.loads(p.read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        return {"ok": False, "problems": [f"draft_content.json tidak bisa dibaca: {e}"], "stats": {}}

    dur = c.get("duration", 0) or 0
    if dur <= 0:
        problems.append("duration 0")
    tracks = c.get("tracks", [])
    if not tracks:
        problems.append("tidak ada track")
    seg_total = 0
    for t in tracks:
        last_end = None
        for seg in t.get("segments", []):
            seg_total += 1
            tr = seg.get("target_timerange", {})
            st = tr.get("start", 0)
            du = tr.get("duration", 0)
            if du <= 0:
                problems.append(f"segmen durasi 0 di track {t.get('name') or t.get('type')}")
            if last_end is not None and st < last_end - 1000:
                problems.append(f"overlap segmen di track {t.get('name') or t.get('type')}")
            last_end = st + du
            for kf in seg.get("common_keyframes", []):
                for k in kf.get("keyframe_list", []):
                    off = k.get("time_offset", 0)
                    if off > du or off < 0:
                        problems.append(f"keyframe di luar rentang ({t.get('name') or t.get('type')}: {off} vs {du})")
    m = c.get("materials", {})
    for mat in m.get("videos", []) + m.get("audios", []):
        path = mat.get("path")
        if path and not os.path.isfile(path):
            problems.append("file media tidak ada: " + str(path))
    texts = m.get("texts", [])
    effects = m.get("effects", [])
    stats = {
        "duration": round(dur / 1e6, 2),
        "tracks": len(tracks),
        "segments": seg_total,
        "transitions": len(m.get("transitions", [])),
        "filters": sum(1 for x in effects if x.get("type") == "filter"),
        "video_effects": len(m.get("video_effects", [])),
        "texts": len(texts),
        "audios": len(m.get("audios", [])),
        "animations": sum(len(a.get("animations", [])) for a in m.get("material_animations", [])),
    }
    if stats["texts"] == 0:
        problems.append("tidak ada teks")
    if expect_music and stats["audios"] == 0:
        problems.append("tidak ada audio")
    cover = d / "draft_cover.jpg"
    if not cover.exists() or cover.stat().st_size < 5000:
        problems.append("draft_cover.jpg tidak ada/kosong")
    return {"ok": not problems, "problems": problems, "stats": stats}
