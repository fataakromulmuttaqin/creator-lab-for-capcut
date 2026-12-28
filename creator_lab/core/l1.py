"""L1: metrik kualitas teknis (sharpness, exposure, colorfulness, warmth, motion, faces) + hard filter.

Semua metrik dinormalisasi 0..1 (lihat SPESIFIKASI-AutoPick.md §3.2).
"""
from __future__ import annotations

import numpy as np
import cv2

_CASCADE = None


def _get_cascade():
    global _CASCADE
    if _CASCADE is None:
        try:
            _CASCADE = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
        except Exception:
            _CASCADE = False
    return _CASCADE


def _clamp(x, lo=0.0, hi=1.0):
    return float(max(lo, min(hi, x)))


def _frame_metrics(rgb: np.ndarray) -> dict:
    r = rgb[..., 0].astype(np.float32)
    g = rgb[..., 1].astype(np.float32)
    b = rgb[..., 2].astype(np.float32)
    luma = (0.299 * r + 0.587 * g + 0.114 * b) / 255.0
    mean_luma = float(luma.mean())
    clipped = float(((luma < 0.02) | (luma > 0.98)).mean())
    gray8 = (luma * 255).astype(np.uint8)
    lap = cv2.Laplacian(gray8, cv2.CV_64F)
    lapvar = float(lap.var())
    rg = r - g
    yb = 0.5 * (r + g) - b
    cf = float(np.sqrt(rg.std() ** 2 + yb.std() ** 2) + 0.3 * np.sqrt(rg.mean() ** 2 + yb.mean() ** 2))
    hsv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV).astype(np.float32)
    H = hsv[..., 0] * 2.0           # 0..360
    S = hsv[..., 1] / 255.0
    ssum = max(1e-6, float(S.sum()))
    wmask = (H <= 50) | (H >= 330)
    warm = float((S * wmask).sum() / ssum)
    hue_mean = float((H * S).sum() / ssum)
    hist, _, _ = np.histogram2d(H.ravel(), np.clip((S * 4).astype(int), 0, 3).ravel(), bins=[12, 4],
                                range=[[0, 360], [0, 4]])
    hist = hist.astype(np.float32).ravel()
    hn = float(np.linalg.norm(hist)) or 1.0
    hist = hist / hn
    faces = 0.0
    casc = _get_cascade()
    if casc is not False and not casc.empty():
        try:
            det = casc.detectMultiScale(gray8, 1.1, 4, minSize=(24, 24))
            if len(det):
                area = max(int(fw) * int(fh) for (fx, fy, fw, fh) in det)
                faces = min(1.0, area / float(gray8.shape[0] * gray8.shape[1]) / 0.12)
        except Exception:
            pass
    return {"luma": mean_luma, "clipped": clipped, "lapvar": lapvar, "cf": cf, "warm": warm,
            "hue": hue_mean, "hist": hist, "faces": faces, "gray": luma}


def analyze(frames: list[np.ndarray], kind: str) -> dict:
    """Hitung metrik L1 dari daftar frame RGB (foto: 1 frame; video: beberapa sampel)."""
    per = [_frame_metrics(f) for f in frames]
    n = len(per)
    lapvar = float(np.mean([p["lapvar"] for p in per]))
    luma = float(np.mean([p["luma"] for p in per]))
    clipped = float(np.mean([p["clipped"] for p in per]))
    cf = float(np.mean([p["cf"] for p in per]))
    warm = float(np.mean([p["warm"] for p in per]))
    hue = float(np.mean([p["hue"] for p in per]))
    faces = float(max(p["faces"] for p in per))
    hist = np.mean([p["hist"] for p in per], axis=0)
    hn = float(np.linalg.norm(hist)) or 1.0
    hist = hist / hn
    motion_raw = 0.0
    if n > 1:
        motion_raw = float(np.mean([np.mean(np.abs(per[i + 1]["gray"] - per[i]["gray"])) for i in range(n - 1)]))

    sharpness = _clamp(np.sqrt(max(0.0, lapvar) / 1500.0))
    exposure = _clamp(1.0 - abs(luma - 0.5) * 2.0 - clipped)
    colorfulness = _clamp(cf / 100.0)
    darkness = _clamp(1.0 - luma)
    motion = _clamp(motion_raw / 0.15)
    return {
        "sharpness": round(sharpness, 4),
        "exposure": round(exposure, 4),
        "colorfulness": round(colorfulness, 4),
        "warmth": round(warm, 4),
        "darkness": round(darkness, 4),
        "motion": round(motion, 4),
        "faces": round(faces, 4),
        "hue_mean_deg": round(hue, 1),
        "mean_luma": round(luma, 4),
        "motion_raw": round(motion_raw, 5),
        "lapvar": round(lapvar, 1),
        "hist": [round(float(x), 4) for x in hist],
    }


def warmth_alignment(warmth: float, mood: str = "warm") -> float:
    if mood == "cool":
        return _clamp(1.0 - warmth)
    if mood == "neutral":
        return _clamp(1.0 - abs(warmth - 0.5) * 2.0)
    return _clamp(warmth)


def tech_score(m: dict, mood: str = "warm") -> float:
    """0..100 sesuai rumus §3.2 (warmth_alignment mengikuti mood tema)."""
    wa = warmth_alignment(m["warmth"], mood)
    return round(100.0 * (0.38 * m["sharpness"] + 0.27 * m["exposure"] + 0.20 * m["colorfulness"] + 0.15 * wa), 2)


def hard_filter(mf, m: dict | None) -> tuple[str | None, list[str]]:
    """Kembalikan (alasan_tolak | None, flags). Flags: 'low_res' (masih boleh dipakai bila kurang kandidat)."""
    flags: list[str] = []
    if m is None:
        return "gagal didecode (tidak ada frame)", flags
    if mf.kind == "photo":
        if mf.bytes < 200 * 1024 and m["sharpness"] < 0.12:
            return "foto kecil (<200 KB) dan buram (sharpness < 0.12)", flags
    else:
        if mf.duration < 1.0:
            return "video < 1 dtk", flags
        if m["mean_luma"] < 0.08 and m["motion_raw"] < 0.01:
            return "video gelap dan statis (luma < 0.08, motion ~0)", flags
    if min(mf.width, mf.height) < 720:
        flags.append("low_res")
    return None, flags
