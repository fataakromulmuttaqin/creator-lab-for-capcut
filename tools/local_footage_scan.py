"""Build thumbnail contact sheets for the local mixed footage folder (portrait clips only)."""
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

SRC = Path(r"C:\Project Fata\telegram-download-ps-agency\telegram-download-ps-agency\video-ps-agency")
SCAN = Path(r"C:\Project Fata\Capcut Creator\assets_bank\_local_source_scan.json")
OUTDIR = Path(r"C:\Project Fata\Capcut Creator\assets_bank\_local_footage_sheets")
FRAMES = Path(r"C:\Users\asus_\AppData\Local\Temp\opencode\local-footage-frames")
OUTDIR.mkdir(parents=True, exist_ok=True)
FRAMES.mkdir(parents=True, exist_ok=True)

CW, CH = 135, 240
COLS, ROWS = 8, 5
PER_SHEET = COLS * ROWS

metas = json.loads(SCAN.read_text(encoding="utf-8"))
clips = [m for m in metas if "error" not in m and m["h"] > m["w"] and m["duration"] >= 1.5]
clips.sort(key=lambda m: m["name"])
print("portrait clips:", len(clips))


def frame_of(item):
    idx, m = item
    out = FRAMES / f"{idx:04d}.jpg"
    if out.is_file():
        return idx, out
    dur = m["duration"]
    t = min(1.2, max(0.1, dur * 0.3))
    src = SRC / m["name"]
    r = subprocess.run(
        ["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", str(src), "-frames:v", "1",
         "-vf", f"scale={CW}:{CH}:force_original_aspect_ratio=increase,crop={CW}:{CH}", str(out)],
        capture_output=True, text=True)
    if r.returncode != 0 or not out.is_file():
        # retry at 0.1s
        subprocess.run(
            ["ffmpeg", "-y", "-loglevel", "error", "-ss", "0.1", "-i", str(src), "-frames:v", "1",
             "-vf", f"scale={CW}:{CH}:force_original_aspect_ratio=increase,crop={CW}:{CH}", str(out)],
            capture_output=True, text=True)
    return idx, out


with ThreadPoolExecutor(max_workers=12) as ex:
    frames = dict(ex.map(frame_of, enumerate(clips)))
print("frames extracted:", len(frames))

font = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 22)
small = ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 15)
sheets = []
for s in range(0, len(clips), PER_SHEET):
    batch = clips[s:s + PER_SHEET]
    sheet = Image.new("RGB", (COLS * CW, ROWS * CH), (12, 12, 16))
    draw = ImageDraw.Draw(sheet)
    for j, m in enumerate(batch):
        idx = s + j
        col, row = j % COLS, j // COLS
        x, y = col * CW, row * CH
        fp = frames.get(idx)
        if fp and fp.is_file():
            try:
                sheet.paste(Image.open(fp).convert("RGB").resize((CW, CH)), (x, y))
            except Exception:
                pass
        # label
        label = f"#{idx}  {m['duration']:.0f}s"
        tw = draw.textlength(label, font=small)
        draw.rectangle((x, y, x + tw + 10, y + 22), fill=(0, 0, 0))
        draw.text((x + 5, y + 2), label, font=small, fill=(255, 255, 255))
    out = OUTDIR / f"sheet_{s // PER_SHEET + 1:02d}.jpg"
    sheet.save(out, "JPEG", quality=82)
    sheets.append(str(out))

idx_map = {str(i): {"name": m["name"], "dur": m["duration"], "res": f"{m['w']}x{m['h']}", "mb": m["size_mb"]} for i, m in enumerate(clips)}
(OUTDIR / "index_map.json").write_text(json.dumps(idx_map, indent=1), encoding="utf-8")
print("sheets:", len(sheets), "->", OUTDIR)
