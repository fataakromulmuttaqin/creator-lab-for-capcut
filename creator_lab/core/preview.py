"""Render pratinjau MP4 ringan via ffmpeg (mendekati hasil CapCut — bukan render resmi CapCut).

Dipakai UI langkah 4: tombol "Render pratinjau" sebelum "Buat Project di CapCut".
- klip/foto sesuai urutan plan (best_window untuk video), 1080x1920@30
- judul 2 baris (PNG overlay dari PIL, font tema)
- musik: dari tema (atau `music_file` pilihan user), fade in/out
- TANPA transisi/filter/efek khas CapCut (approximate; preview cepat)
"""
from __future__ import annotations

import json
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from .assign import expand_slots, slot_seconds
from .build import MUSIC_DIR, MUSIC_FILES, ROOT, _find_ttf, load_theme_assets
from .plan import load_theme

PREVIEW_DIR = ROOT / "output" / "previews"


def _schedule(plan: dict, spec: dict) -> tuple[list[dict], float]:
    entries = plan.get("slots", [])
    slots = expand_slots(spec)
    sched = []
    t = 0.0
    fps = 30
    for e in entries:
        sidx = int(e["slot"]) - 1
        sl = slots[sidx] if 0 <= sidx < len(slots) else {"role": e.get("role")}
        want = slot_seconds(sl, spec)
        dur = want
        if e.get("tipe") == "video" and e.get("durasi"):
            start = float((e.get("best_window") or {}).get("start", 0) or 0)
            avail = max(0.1, float(e["durasi"]) - start - 0.05)
            dur = min(want, avail)
        frames = max(2, int(round(dur * fps)))
        dur = frames / fps
        sched.append({"entry": e, "start": t, "dur": dur})
        t += dur
    return sched, round(t, 3)


def _title_png(assets: dict, line1: str, line2: str, out_png: Path) -> None:
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    f1a = assets["font"]["judul"]
    f2a = assets["font"].get("script") or assets["font"].get("subjudul") or assets["font"].get("aksen") or f1a
    f1p = _find_ttf(f1a.get("file") or f1a.get("nama")) or str(Path(r"C:\Windows\Fonts\segoeuib.ttf"))
    f2p = _find_ttf(f2a.get("file") or f2a.get("nama")) or f1p
    size1 = 150
    f1 = ImageFont.truetype(f1p, size1)
    while size1 > 44 and dr.textlength(line1, font=f1) > 860:
        size1 -= 6
        f1 = ImageFont.truetype(f1p, size1)
    dr.text((540, 900), line1, font=f1, fill=(255, 255, 255, 255), anchor="mm", stroke_width=6, stroke_fill=(0, 0, 0, 255))
    if line2:
        size2 = max(48, int(size1 * 0.46))
        f2 = ImageFont.truetype(f2p, size2)
        while size2 > 30 and dr.textlength(line2, font=f2) > 860:
            size2 -= 4
            f2 = ImageFont.truetype(f2p, size2)
        dr.text((540, 1045), line2, font=f2, fill=(245, 238, 226, 255), anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0, 255))
    im.save(out_png)


def render_preview(theme_id: str, plan, line1: str | None = None, line2: str | None = None,
                   music_file: str | None = None, out_dir: str | Path | None = None) -> dict:
    spec = load_theme(theme_id)
    assets = load_theme_assets()["tema"][theme_id]
    if isinstance(plan, (str, Path)):
        plan = json.loads(Path(plan).read_text(encoding="utf-8"))
    plan_dir = Path(plan["dir"])
    if not plan_dir.is_absolute():
        plan_dir = ROOT / plan_dir
    sched, END = _schedule(plan, spec)
    if not sched:
        raise ValueError("plan tanpa slot")

    teks = assets.get("contoh_teks") or [spec.get("text", {}).get("title", "CREATOR LAB")]
    line1 = line1 if line1 else teks[0]
    line2 = line2 if line2 is not None else (teks[1] if len(teks) > 1 else "")

    out_dir = Path(out_dir) if out_dir else PREVIEW_DIR
    out_dir.mkdir(parents=True, exist_ok=True)
    out_mp4 = out_dir / f"preview_{theme_id}.mp4"

    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error"]
    parts: list[str] = []
    labels: list[str] = []
    for i, s in enumerate(sched):
        e = s["entry"]
        p = plan_dir / e["file"]
        dur = s["dur"]
        if e.get("tipe") == "video":
            ss = float((e.get("best_window") or {}).get("start", 0) or 0)
            cmd += ["-ss", f"{ss:.3f}", "-t", f"{dur:.3f}", "-i", str(p)]
        else:
            cmd += ["-loop", "1", "-t", f"{dur:.3f}", "-i", str(p)]
        parts.append(f"[{i}:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1,format=yuv420p[v{i}]")
        labels.append(f"[v{i}]")
    n = len(sched)

    with tempfile.TemporaryDirectory(prefix="creatorlab_prev_") as td:
        tpng = Path(td) / "title.png"
        _title_png(assets, line1, line2, tpng)
        cmd += ["-i", str(tpng)]
        t_idx = n

        music_path = None
        if music_file:
            cand = MUSIC_DIR / Path(str(music_file)).name
            if cand.exists():
                music_path = cand
        if music_path is None:
            mid = str(assets.get("musik_saran", {}).get("music_id") or "")
            fn = MUSIC_FILES.get(mid)
            if fn and (MUSIC_DIR / fn).exists():
                music_path = MUSIC_DIR / fn
        if music_path is not None:
            cmd += ["-i", str(music_path)]
            parts.append(f"[{n + 1}:a]atrim=0:{END:.3f},afade=t=in:st=0:d=0.25,afade=t=out:st={max(0.0, END - 1.0):.3f}:d=1.0[aout]")

        parts.append("".join(labels) + f"concat=n={n}:v=1:a=0[vc]")
        parts.append(f"[{t_idx}:v]format=rgba[ttl]")
        parts.append(f"[vc][ttl]overlay=0:0:enable='between(t,0.30,{max(0.6, END - 0.30):.2f})'[vo]")
        cmd += ["-filter_complex", ";".join(parts), "-map", "[vo]"]
        if music_path is not None:
            cmd += ["-map", "[aout]", "-c:a", "aac", "-b:a", "128k"]
        cmd += ["-c:v", "libx264", "-preset", "veryfast", "-crf", "26", "-pix_fmt", "yuv420p",
                "-t", f"{END:.3f}", "-movflags", "+faststart", str(out_mp4)]
        r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=600)
        if r.returncode != 0 or not out_mp4.exists():
            raise RuntimeError("ffmpeg preview gagal: " + (r.stderr or "")[-500:])

    return {"path": str(out_mp4), "name": out_mp4.name, "duration": END,
            "size_mb": round(out_mp4.stat().st_size / 1e6, 2)}
