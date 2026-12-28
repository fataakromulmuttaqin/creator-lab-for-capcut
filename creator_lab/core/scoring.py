"""Scoring: kemiripan warna (diversity), role-fit, dan skor akhir (L1-only / L2)."""
from __future__ import annotations

L1_WEIGHTS = {"theme": 0.0, "tech": 0.6, "div": 0.25, "role": 0.15}
L2_WEIGHTS = {"theme": 0.40, "tech": 0.35, "div": 0.15, "role": 0.10}


def _clamp(x, lo=0.0, hi=1.0):
    return float(max(lo, min(hi, x)))


def hist_similarity(a: list[float], b: list[float]) -> float:
    """Cosine similarity histogram hue-sat (0..1)."""
    if not a or not b:
        return 0.0
    dot = sum(x * y for x, y in zip(a, b))
    na = sum(x * x for x in a) ** 0.5 or 1.0
    nb = sum(y * y for y in b) ** 0.5 or 1.0
    return _clamp(dot / (na * nb))


def diversity_gain(hist: list[float], selected_hists: list[list[float]]) -> float:
    if not selected_hists:
        return 1.0
    return _clamp(1.0 - max(hist_similarity(hist, h) for h in selected_hists))


def role_fit(role: str, m: dict) -> float:
    sharp = m.get("sharpness", 0.0)
    expo = m.get("exposure", 0.0)
    col = m.get("colorfulness", 0.0)
    faces = m.get("faces", 0.0)
    mot = m.get("motion", 0.0)
    if role in ("hero", "cover", "band"):
        return _clamp(0.55 * sharp + 0.25 * faces + 0.20 * (1.0 - min(1.0, abs(mot - 0.3) / 0.6)))
    if role == "grid_tile":
        return _clamp(0.50 * sharp + 0.30 * expo + 0.20 * col)
    return _clamp(0.45 * sharp + 0.30 * expo + 0.25 * col)


def final_score(tech: float, div: float, role: float, theme_fit: float = 0.0,
                weights: dict | None = None, mode: str = "L1") -> float:
    """Skor akhir 0..100. Mode L1: theme_fit tidak dipakai (w_theme=0)."""
    w = weights or (L1_WEIGHTS if mode == "L1" else L2_WEIGHTS)
    return round(100.0 * (w["theme"] * theme_fit + w["tech"] * (tech / 100.0) + w["div"] * div + w["role"] * role), 2)
