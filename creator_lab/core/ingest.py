"""Ingest: scan folder media, probe metadata (ffprobe/PIL), ekstraksi frame sampel kecil.

- Foto : 1 frame (sisi pendek 336 px), EXIF DateTimeOriginal -> captured_at
- Video: hingga 12 frame (fps = min(2.0, 12/durasi)) lewat ffmpeg pipa rawvideo RGB24,
         creation_time/mtime -> captured_at
- Hash : sha1(1 MB pertama + ukuran file) untuk cache & dedupe
"""
from __future__ import annotations

import hashlib
import json
import os
import subprocess
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

import numpy as np
from PIL import Image, ImageOps

VIDEO_EXT = {".mp4", ".mov", ".mkv", ".webm", ".avi", ".m4v"}
PHOTO_EXT = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}
THUMB_SHORT = 336


@dataclass
class MediaFile:
    path: Path
    kind: str                 # "photo" | "video"
    hash: str
    width: int
    height: int
    duration: float           # detik (foto = 0.0)
    fps: float
    bytes: int
    captured_at: str | None = None
    frames: list = field(default_factory=list, repr=False)
    frame_times: list = field(default_factory=list, repr=False)

    @property
    def name(self) -> str:
        return self.path.name


def cache_dir() -> Path:
    base = os.environ.get("CREATORLAB_CACHE") or os.path.join(
        os.environ.get("LOCALAPPDATA", os.path.expanduser("~")), "Creator Lab for CapCut", "cache")
    p = Path(base)
    p.mkdir(parents=True, exist_ok=True)
    return p


def file_hash(path: Path) -> str:
    h = hashlib.sha1()
    with open(path, "rb") as f:
        h.update(f.read(1024 * 1024))
    h.update(str(path.stat().st_size).encode())
    return h.hexdigest()


def _natural_key(s: str):
    import re
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", s)]


def _probe_video(path: Path) -> dict:
    cmd = ["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(path)]
    out = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace").stdout
    try:
        j = json.loads(out or "{}")
    except Exception:
        j = {}
    streams = j.get("streams", [])
    v = next((s for s in streams if s.get("codec_type") == "video"), None)
    fmt = j.get("format", {})
    if v is None:
        return {"ok": False}
    w = int(v.get("width") or 0)
    h = int(v.get("height") or 0)
    # rotasi (video HP portrait sering lebar x tinggi ditukar)
    rot = 0
    for sd in v.get("side_data_list", []) or []:
        if "rotation" in sd:
            try:
                rot = int(float(sd["rotation"]))
            except Exception:
                pass
    if abs(rot) % 180 == 90:
        w, h = h, w
    dur = 0.0
    for src in (fmt.get("duration"), v.get("duration")):
        try:
            dur = float(src)
            if dur > 0:
                break
        except Exception:
            continue
    fps = 0.0
    for key in ("avg_frame_rate", "r_frame_rate"):
        try:
            a, b = str(v.get(key) or "0/1").split("/")
            if float(b) > 0 and float(a) > 0:
                fps = float(a) / float(b)
                break
        except Exception:
            continue
    created = (fmt.get("tags") or {}).get("creation_time")
    return {"ok": True, "width": w, "height": h, "duration": dur, "fps": fps, "created": created}


def _target_size(w: int, h: int) -> tuple[int, int]:
    if w <= 0 or h <= 0:
        return THUMB_SHORT, THUMB_SHORT
    if w <= h:
        tw = THUMB_SHORT
        th = max(2, int(round(h * THUMB_SHORT / w / 2)) * 2)
    else:
        th = THUMB_SHORT
        tw = max(2, int(round(w * THUMB_SHORT / h / 2)) * 2)
    return tw, th


def _video_frames(path: Path, w: int, h: int, duration: float) -> tuple[list, list]:
    tw, th = _target_size(w, h)
    dur = max(duration, 0.05)
    n = max(2, min(12, int(round(dur * 2.0)))) if dur > 0 else 2
    fps = min(2.0, max(0.05, n / dur))
    cmd = ["ffmpeg", "-v", "error", "-i", str(path),
           "-vf", f"fps={fps:.6f},scale={tw}:{th}",
           "-frames:v", str(n), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    raw = subprocess.run(cmd, capture_output=True).stdout
    fsz = tw * th * 3
    frames = []
    for i in range(len(raw) // fsz):
        frames.append(np.frombuffer(raw[i * fsz:(i + 1) * fsz], np.uint8).reshape(th, tw, 3).copy())
    times = [round(i / fps, 3) for i in range(len(frames))]
    return frames, times


def _photo_frame(path: Path) -> np.ndarray | None:
    try:
        with Image.open(path) as im:
            im = ImageOps.exif_transpose(im).convert("RGB")
            w, h = im.size
            tw, th = _target_size(w, h)
            im = im.resize((tw, th), Image.LANCZOS)
            return np.asarray(im, dtype=np.uint8)
    except Exception:
        return None


def _photo_meta(path: Path) -> dict:
    w = h = 0
    captured = None
    try:
        with Image.open(path) as im:
            w, h = im.size
            ex = im.getexif() or {}
            dt = ex.get(36867) or ex.get(306)
            if dt:
                try:
                    captured = datetime.strptime(str(dt).strip(), "%Y:%m:%d %H:%M:%S").isoformat()
                except Exception:
                    captured = None
    except Exception:
        pass
    if captured is None:
        try:
            captured = datetime.fromtimestamp(path.stat().st_mtime).isoformat(timespec="seconds")
        except Exception:
            pass
    return {"width": w, "height": h, "captured": captured}


def list_media(directory: str | Path) -> list[tuple[Path, str]]:
    """Daftar file media (non-rekursif), urut natural: [(path, 'photo'|'video')]."""
    d = Path(directory)
    if not d.is_dir():
        raise FileNotFoundError(f"folder tidak ditemukan: {d}")
    out = []
    for p in sorted([p for p in d.iterdir() if p.is_file()], key=lambda p: _natural_key(p.name)):
        ext = p.suffix.lower()
        if ext in PHOTO_EXT:
            out.append((p, "photo"))
        elif ext in VIDEO_EXT:
            out.append((p, "video"))
    return out


def load_media(path: Path, kind: str, with_frames: bool = True) -> MediaFile:
    """Baca metadata satu file (+ frame sampel bila with_frames)."""
    h = file_hash(path)
    size = path.stat().st_size
    if kind == "photo":
        pm = _photo_meta(path)
        mf = MediaFile(path=path, kind="photo", hash=h, width=pm["width"], height=pm["height"],
                       duration=0.0, fps=0.0, bytes=size, captured_at=pm["captured"])
        if with_frames:
            f = _photo_frame(path)
            if f is not None:
                mf.frames = [f]
                mf.frame_times = [0.0]
        return mf
    info = _probe_video(path)
    if not info.get("ok"):
        raise ValueError("ffprobe gagal (bukan video valid?)")
    cap = info.get("created")
    if not cap:
        try:
            cap = datetime.fromtimestamp(path.stat().st_mtime).isoformat(timespec="seconds")
        except Exception:
            cap = None
    mf = MediaFile(path=path, kind="video", hash=h, width=info["width"], height=info["height"],
                   duration=info["duration"], fps=info["fps"], bytes=size, captured_at=cap)
    if with_frames:
        fr, ts = _video_frames(path, info["width"], info["height"], info["duration"])
        mf.frames = fr
        mf.frame_times = ts
    return mf


def scan_dir(directory: str | Path, with_frames: bool = True) -> tuple[list[MediaFile], list[dict]]:
    """Scan folder (non-rekursif). Kembalikan (media_list, skipped)."""
    out: list[MediaFile] = []
    skipped: list[dict] = []
    for p, kind in list_media(directory):
        try:
            out.append(load_media(p, kind, with_frames=with_frames))
        except Exception as e:  # noqa: BLE001
            skipped.append({"file": p.name, "alasan": f"gagal dibaca: {e}"})
    return out, skipped
