"""Draft uji `TEMPLA LAB` untuk Fase 3: panen resource_id/parameter aset CapCut live lewat UI.

Isi: 3 klip video 4 dtk (2 junction transisi) + 1 teks. Dipakai sebagai kanvas uji — jangan
dijadikan showcase. Jalankan saat CapCut TERTUTUP.
"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

import pycapcut as cc  # noqa: E402
from factory import config, kit  # noqa: E402

NAME = "TEMPLA LAB"
BANK = ROOT / "assets_bank" / "nd_weekend_newyork"
FPS = 30


def probe_dur(p: Path) -> float:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(p)],
                         capture_output=True, text=True).stdout.strip()
    return float(out) if out else 0.0


def build():
    picks = []
    for f in sorted(BANK.glob("slot_*.mp4")):
        d = probe_dur(f)
        if d >= 5.0:
            picks.append((f, d))
        if len(picks) == 3:
            break
    assert len(picks) == 3, picks
    print("clips:", [(p.name, round(d, 1)) for p, d in picks])

    script = kit.create_draft(NAME)
    kit.add_track(script, cc.TrackType.video, "main", 0)
    kit.add_track(script, cc.TrackType.text, "t1", 0)

    for i, (fp, d) in enumerate(picks):
        st, en = i * 4.0, (i + 1) * 4.0
        seg = cc.VideoSegment(cc.VideoMaterial(str(fp)), cc.trange_seconds(st, end=en),
                              source_timerange=cc.trange_seconds(0, duration=4.0), volume=0.0)
        script.add_segment(seg, "main")

    kit.add_text(script, "t1", "TEMPLA LAB", 0.5, 11.5, font_name=config.FONT_SANS_BOLD, size=11,
                 color=kit.WHITE, y=0.0)

    script.save()
    p = Path(script.save_path)
    print("saved lab draft:", p, "| draft_content.json bytes:", p.stat().st_size)


if __name__ == "__main__":
    build()
