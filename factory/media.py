"""Placeholder media generation, asset-bank resolution and cover rendering."""

from __future__ import annotations

import hashlib
import subprocess
import tempfile
from pathlib import Path
from typing import Optional, Tuple

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

from . import config

W, H = config.WIDTH, config.HEIGHT

# Three-stop vertical gradient palettes (top, middle, bottom)
PALETTES = {
    "morning": ("#3a2a1f", "#c97b3d", "#f4d9a6"),
    "city": ("#0e2233", "#2a5f7a", "#9fc6d8"),
    "work": ("#1c2229", "#3d4d5c", "#a8b6c2"),
    "detail": ("#2a1c16", "#6e4a33", "#d9b38c"),
    "golden": ("#40202a", "#d9772e", "#ffd28a"),
    "dusk": ("#1a1238", "#5b3a8e", "#e39bb5"),
    "night": ("#070b18", "#14264d", "#3b5fa8"),
    "ending": ("#101a2e", "#3a4a7a", "#f0a56b"),
    "teal": ("#062226", "#12565f", "#f2a65a"),
    "pastel_pink": ("#f6d5e0", "#f3b6c8", "#fbeef2"),
    "pastel_lav": ("#dcd0f5", "#b9a7e6", "#f4effc"),
    "pastel_mint": ("#cdeedd", "#a7dcc7", "#f3fbf7"),
    "rain": ("#0d1620", "#1f3a4d", "#5b7d8f"),
    "night_street": ("#0b0d17", "#1e2440", "#6a4a8c"),
    "dark_room": ("#120d12", "#2a1d2e", "#5c4257"),
    "neon": ("#0a0618", "#3a1466", "#ff3fa4"),
    "teaser": ("#08080c", "#1c1a24", "#3a3347"),
    "hero_red": ("#1a0505", "#7a1414", "#ff6a3d"),
    "black": ("#050507", "#121218", "#2a2a33"),
}

_SYS_FONTS = Path("C:/Windows/Fonts")


def _font(name: str, size: int) -> ImageFont.FreeTypeFont:
    for candidate in (name, "segoeui.ttf", "arial.ttf"):
        path = _SYS_FONTS / candidate
        if path.is_file():
            return ImageFont.truetype(str(path), size)
    return ImageFont.load_default()


def _hex(c: str) -> Tuple[int, int, int]:
    return int(c[1:3], 16), int(c[3:5], 16), int(c[5:7], 16)


def _gradient(colors: Tuple[str, str, str], w: int = W, h: int = H) -> np.ndarray:
    top, mid, bot = (np.array(_hex(c), dtype=np.float32) for c in colors)
    t = np.linspace(0.0, 1.0, h, dtype=np.float32)[:, None, None]
    upper = t < 0.5
    f = np.where(upper, t * 2.0, (t - 0.5) * 2.0)
    arr = np.where(upper, top + (mid - top) * f, mid + (bot - mid) * f)
    return np.broadcast_to(arr, (h, w, 3)).astype(np.float32).copy()


def placeholder(palette: str, index: int, label: str = "") -> Path:
    """Return path to a cached 1080x1920 placeholder image for a slot."""
    config.PLACEHOLDER_DIR.mkdir(parents=True, exist_ok=True)
    key = hashlib.md5(f"{palette}|{index}|{label}".encode("utf-8")).hexdigest()[:8]
    out = config.PLACEHOLDER_DIR / f"{palette}_{index:02d}_{key}.png"
    if out.is_file():
        return out

    colors = PALETTES.get(palette, PALETTES["night"])
    rng = np.random.default_rng(index * 97 + sum(map(ord, palette)))
    arr = _gradient(colors)

    # soft bokeh blobs
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    for _ in range(4):
        cx, cy = int(rng.integers(0, W)), int(rng.integers(int(H * 0.08), int(H * 0.72)))
        r = int(rng.integers(140, 360))
        alpha = int(rng.integers(24, 64))
        gd.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(255, 245, 225, alpha))
    glow = glow.filter(ImageFilter.GaussianBlur(120))

    # vignette + fine grain
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    nx = (xx - W / 2) / (W / 2)
    ny = (yy - H / 2) / (H / 2)
    vignette = 1.0 - 0.28 * np.clip((nx ** 2 + ny ** 2) * 0.55, 0, 1)
    noise = rng.normal(0.0, 4.5, (H, W, 1)).astype(np.float32)
    arr = np.clip((arr + noise) * vignette[..., None], 0, 255).astype(np.uint8)
    img = Image.fromarray(arr, "RGB").convert("RGBA")
    img.alpha_composite(glow)

    draw = ImageDraw.Draw(img, "RGBA")
    # thin editorial frame + slot markers
    draw.rounded_rectangle((44, 44, W - 44, H - 44), radius=40, outline=(255, 255, 255, 70), width=2)
    small = _font("segoeuib.ttf", 28)
    draw.text((88, 92), f"{palette.upper()}  ·  SLOT {index:02d}", font=small, fill=(255, 255, 255, 130))
    if label:
        draw.text((88, 134), label.upper()[:42], font=_font("segoeuib.ttf", 40), fill=(255, 255, 255, 200))
    big = _font("segoeuib.ttf", 190)
    bw = draw.textbbox((0, 0), f"{index:02d}", font=big)
    draw.text((W - 96 - (bw[2] - bw[0]), H - 118 - (bw[3] - bw[1])), f"{index:02d}", font=big, fill=(255, 255, 255, 46))
    img.convert("RGB").save(out, "PNG")
    return out


def slot_asset(theme: str, index: int, palette: str, label: str = "") -> Path:
    """Prefer real footage from ``assets_bank/<theme>/slot_NN.*``; fall back to a placeholder."""
    theme_dir = config.BANK_DIR / theme
    if theme_dir.is_dir():
        for ext in (".mp4", ".mov", ".m4v", ".webm", ".jpg", ".jpeg", ".png"):
            for stem in (f"slot_{index:02d}", f"slot_{index}"):
                candidate = theme_dir / f"{stem}{ext}"
                if candidate.is_file():
                    return candidate
    return placeholder(palette, index, label)


def _frame_from_video(video: Path) -> Optional[Path]:
    """Extract one frame from a video for cover rendering (requires ffmpeg)."""
    out = Path(tempfile.gettempdir()) / f"capcut_cover_frame_{hashlib.md5(str(video).encode()).hexdigest()[:8]}.jpg"
    if out.is_file():
        return out
    try:
        subprocess.run(
            ["ffmpeg", "-y", "-loglevel", "error", "-ss", "0.4", "-i", str(video), "-frames:v", "1", str(out)],
            check=True,
        )
        return out if out.is_file() else None
    except Exception:
        return None


def _fit_font(draw: ImageDraw.ImageDraw, text: str, font_file: str, max_size: int, max_width: int) -> ImageFont.FreeTypeFont:
    size = max_size
    while size > 20:
        f = _font(font_file, size)
        box = draw.textbbox((0, 0), text, font=f)
        if box[2] - box[0] <= max_width:
            return f
        size -= 4
    return _font(font_file, 20)


def make_cover(source: Path, out_path: Path, title: str, subtitle: str = "", style: str = "sans") -> Path:
    """Render a 1080x1920 cover image from a slot image/video + title + subtitle."""
    src_path = source
    if source.suffix.lower() in (".mp4", ".mov", ".m4v", ".webm"):
        frame = _frame_from_video(source)
        if frame is None:
            colors = PALETTES["night"]
            src_path = placeholder("night", 0)
        else:
            src_path = frame
    img = Image.open(src_path).convert("RGB")
    # cover-crop to 1080x1920
    scale = max(W / img.width, H / img.height)
    img = img.resize((int(img.width * scale) + 1, int(img.height * scale) + 1), Image.LANCZOS)
    left = (img.width - W) // 2
    top = (img.height - H) // 2
    img = img.crop((left, top, left + W, top + H)).convert("RGBA")

    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    for y in range(H):
        t = y / H
        if t < 0.38:
            a = int(90 * (1 - t / 0.38))
        else:
            a = int(165 * min(1.0, (t - 0.38) / 0.45))
        od.line([(0, y), (W, y)], fill=(6, 8, 14, a))
    img.alpha_composite(overlay)
    draw = ImageDraw.Draw(img, "RGBA")

    font_file = {
        "serif": "georgiai.ttf",
        "script": "segoesc.ttf",
        "condensed": "impact.ttf",
    }.get(style, "impact.ttf")
    title_text = title if style in ("serif", "script") else title.upper()
    tf = _fit_font(draw, title_text, font_file, 190, 900)
    box = draw.textbbox((0, 0), title_text, font=tf)
    tw, th = box[2] - box[0], box[3] - box[1]
    ty = int(H * 0.44) - th // 2
    draw.text(((W - tw) // 2, ty), title_text, font=tf, fill=(255, 255, 255, 245))
    if subtitle:
        sf = _fit_font(draw, subtitle, "segoeuib.ttf", 52, 820)
        sb = draw.textbbox((0, 0), subtitle, font=sf)
        sw = sb[2] - sb[0]
        draw.text(((W - sw) // 2, ty + th + 42), subtitle, font=sf, fill=(255, 255, 255, 220))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.convert("RGB").save(out_path, "JPEG", quality=88)
    return out_path
