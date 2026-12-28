"""QA cepat file MP4 hasil ekspor CapCut.

Pakai:
    python tools/qa_mp4.py "path\\video.mp4" [--sheet "evidence\\19_qa.jpg"]

Yang dilakukan:
- ffprobe: durasi, ukuran, bitrate, video (codec, resolusi, fps), audio (codec, channel, sample rate)
- ffmpeg volumedetect: mean/max volume (dB)
- membuat contact sheet QA: frame awal/tengah/akhir, potongan pojok kiri bawah
  (tempat watermark CapCut biasa muncul), dan frame 2 detik terakhir (end-card)
- aturan wajib: hasil akhir harus BEBAS watermark CapCut (pojok kiri bawah & end-card)
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

FONT = Path(r"C:\Windows\Fonts\segoeuib.ttf")


def probe(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(path)],
        capture_output=True, text=True, check=True).stdout
    data = json.loads(out)
    fmt = data["format"]
    v = next((s for s in data["streams"] if s["codec_type"] == "video"), {})
    a = next((s for s in data["streams"] if s["codec_type"] == "audio"), {})
    return {
        "duration": float(fmt.get("duration", 0)),
        "size": int(fmt.get("size", 0)),
        "bitrate": int(fmt.get("bit_rate", 0)),
        "vcodec": v.get("codec_name"),
        "width": v.get("width"),
        "height": v.get("height"),
        "fps": v.get("r_frame_rate"),
        "acodec": a.get("codec_name"),
        "channels": a.get("channels"),
        "sample_rate": a.get("sample_rate"),
    }


def loudness(path):
    p = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", "volumedetect", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    mean = re.search(r"mean_volume:\s*([-\d.]+)\s*dB", p.stderr)
    mx = re.search(r"max_volume:\s*([-\d.]+)\s*dB", p.stderr)
    return (mean.group(1) if mean else "?"), (mx.group(1) if mx else "?")


def grab(path, t, out_png):
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-ss", f"{max(t, 0):.3f}",
                    "-i", str(path), "-frames:v", "1", str(out_png)], check=True)
    return out_png


def build_sheet(path, info, sheet_path, tmp_dir):
    dur = info["duration"]
    tmp_dir.mkdir(parents=True, exist_ok=True)
    W, H = info["width"] or 1080, info["height"] or 1920

    # titik sampel sepanjang video + detik terakhir
    full_ts = [min(0.4, dur * 0.05), dur * 0.25, dur * 0.5, dur * 0.75, max(dur - 1.0, 0)]
    end_ts = [max(dur - 2.0, 0), max(dur - 1.2, 0), max(dur - 0.6, 0), max(dur - 0.15, 0)]
    corner_ts = [dur * 0.1, dur * 0.3, dur * 0.5, dur * 0.7, max(dur - 2.5, 0)]

    tw, th = 216, 384
    pad_top = 28
    cols = len(full_ts)
    cw, ch = 240, 372
    font = ImageFont.truetype(str(FONT), 15)
    sheet_w = cols * cw
    row1_h = ch + pad_top
    corner_w, corner_h = 240, 150
    row2_h = corner_h + pad_top
    row3_h = ch + pad_top
    sheet = Image.new("RGB", (sheet_w, row1_h + row2_h + row3_h), (12, 12, 16))
    d = ImageDraw.Draw(sheet)

    def tile(png, box_w, box_h, x, y, label):
        im = Image.open(png).convert("RGB")
        im = im.resize((box_w, box_h), Image.LANCZOS)
        sheet.paste(im, (x, y))
        d.text((x + 3, y - 21), label, font=font, fill=(255, 235, 80))

    for i, t in enumerate(full_ts):
        png = grab(path, t, tmp_dir / f"full_{i}.png")
        tile(png, cw - 4, ch - 4, i * cw + 2, 22, f"t={t:.2f}s")

    # pojok kiri bawah (zona watermark CapCut): 45% lebar x 18% tinggi
    cbox = (0, int(H * 0.82), int(W * 0.45), H)
    for i, t in enumerate(corner_ts):
        png = grab(path, t, tmp_dir / f"corner_{i}.png")
        im = Image.open(png).convert("RGB").crop(cbox).resize((corner_w - 6, corner_h - 6), Image.LANCZOS)
        x, y = i * cw + 3, row1_h + 22
        sheet.paste(im, (x, y))
        d.text((x + 3, row1_h + 1), f"pojok kiri-bawah t={t:.2f}s", font=font, fill=(255, 235, 80))

    # detik-detik terakhir (end-card)
    for i, t in enumerate(end_ts):
        png = grab(path, t, tmp_dir / f"end_{i}.png")
        tile(png, cw - 4, ch - 4, i * cw + 2, row1_h + row2_h + 22, f"akhir t={t:.2f}s")

    sheet_path.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(sheet_path, "JPEG", quality=88)
    return sheet_path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--sheet", default=None)
    args = ap.parse_args()
    path = Path(args.video)
    if not path.is_file():
        sys.exit(f"tidak ada file: {path}")
    info = probe(path)
    mean, mx = loudness(path)
    print(f"file      : {path}")
    print(f"durasi    : {info['duration']:.3f} s")
    print(f"ukuran    : {info['size'] / 1_048_576:.2f} MB | bitrate {info['bitrate'] / 1000:.0f} kbps")
    print(f"video     : {info['vcodec']} {info['width']}x{info['height']} @ {info['fps']} fps")
    print(f"audio     : {info['acodec']} {info['channels']}ch {info['sample_rate']} Hz | mean {mean} dB, max {mx} dB")
    sheet = Path(args.sheet) if args.sheet else ROOT / "evidence" / f"qa_{path.stem}.jpg"
    tmp_dir = Path(r"C:\Users\asus_\AppData\Local\Temp\opencode\qa_mp4") / path.stem
    out = build_sheet(path, info, sheet, tmp_dir)
    print(f"sheet QA  : {out}")
    print("CEK WAJIB: pojok kiri bawah tiap frame & detik terakhir harus TANPA logo/watermark CapCut.")
    print("           Jika ada watermark -> ekspor ulang dengan 'Remove watermark' ON, atau crop 4-6% tepi.")


if __name__ == "__main__":
    main()
