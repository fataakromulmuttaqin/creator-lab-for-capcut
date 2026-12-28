"""Thin, opinionated helpers on top of pycapcut for building 9:16 template drafts."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Iterable, Optional, Sequence, Tuple, Union

import pycapcut as cc
from pycapcut import ClipSettings, KeyframeProperty, SEC, tim, trange_seconds
from pycapcut.metadata import (
    FilterType, FontType, GroupAnimationType, IntroType, OutroType, TextIntro, TextLoopAnim,
    TextOutro, TransitionType, VideoSceneEffectType,
)

from . import config

Number = Union[int, float]
KfPoints = Sequence[Tuple[Number, float]]

# ---------------------------------------------------------------- presets ----
SOFT_SHADOW = cc.TextShadow(alpha=0.45, color=(0.0, 0.0, 0.0), diffuse=14.0, distance=2.0, angle=-90.0)
SOFT_SHADOW_WIDE = cc.TextShadow(alpha=0.55, color=(0.0, 0.0, 0.0), diffuse=22.0, distance=3.0, angle=-90.0)
CAPTION_SHADOW = cc.TextShadow(alpha=0.50, color=(0.0, 0.0, 0.0), diffuse=10.0, distance=1.5, angle=-90.0)
HARD_BORDER = cc.TextBorder(color=(0.0, 0.0, 0.0), width=55.0)
THIN_BORDER = cc.TextBorder(color=(0.0, 0.0, 0.0), width=25.0)
DARK_BG = cc.TextBackground(color="#000000", alpha=0.30, round_radius=0.4)

WHITE = (1.0, 1.0, 1.0)
CREAM = (0.96, 0.94, 0.90)
YELLOW = (1.0, 0.86, 0.20)
PINK = (1.0, 0.86, 0.91)


def _us(seconds: Number) -> int:
    return int(round(seconds * SEC))


def font(name: str) -> FontType:
    return FontType[name]


# --------------------------------------------------------------- drafts ------
def create_draft(name: str, drafts_dir: Optional[Path] = None):
    """Create a fresh 1080x1920@30 draft inside the CapCut drafts folder."""
    folder = cc.DraftFolder(str(drafts_dir or config.DRAFTS_DIR))
    return folder.create_draft(name, config.WIDTH, config.HEIGHT, fps=config.FPS, allow_replace=True)


def add_track(script, track_type, name: str, relative_index: int = 0):
    script.add_track(track_type, name, relative_index=relative_index)
    return script


# --------------------------------------------------------------- clips -------
def _apply_kfs(seg, prop: str, points: Optional[KfPoints]) -> None:
    if not points:
        return
    kp = getattr(KeyframeProperty, prop)
    for t, value in points:
        seg.add_keyframe(kp, _us(t), float(value))


def add_clip(
    script,
    track: str,
    asset: Union[str, Path, cc.VideoMaterial],
    start: Number,
    end: Number,
    *,
    material: Optional[cc.VideoMaterial] = None,
    scale: float = 1.0,
    x: float = 0.0,
    y: float = 0.0,
    rotation: float = 0.0,
    flip_h: bool = False,
    alpha: float = 1.0,
    kf_scale: Optional[KfPoints] = None,
    kf_x: Optional[KfPoints] = None,
    kf_y: Optional[KfPoints] = None,
    kf_rot: Optional[KfPoints] = None,
    kf_alpha: Optional[KfPoints] = None,
    intro=None,
    outro=None,
    group=None,
    transition=None,
    transition_dur: Optional[Number] = None,
    filters: Iterable[Tuple[FilterType, float]] = (),
    effect: Optional[VideoSceneEffectType] = None,
    effect_params: Optional[Sequence[Optional[float]]] = None,
    background_fill: Optional[Tuple[str, float]] = None,
    animation_dur: Optional[Number] = None,
):
    """Add one video/photo segment to ``track`` with transforms, keyframes and effects."""
    if material is not None:
        mat = material
    elif isinstance(asset, cc.VideoMaterial):
        mat = asset
    else:
        mat = cc.VideoMaterial(str(asset))

    clip = ClipSettings(scale_x=scale, scale_y=scale, transform_x=x, transform_y=y,
                        rotation=rotation, flip_horizontal=flip_h, alpha=alpha)
    seg = cc.VideoSegment(mat, trange_seconds(start, end=end), clip_settings=clip)

    _apply_kfs(seg, "uniform_scale", kf_scale)
    _apply_kfs(seg, "position_x", kf_x)
    _apply_kfs(seg, "position_y", kf_y)
    _apply_kfs(seg, "rotation", kf_rot)
    _apply_kfs(seg, "alpha", kf_alpha)

    for anim in (intro, outro, group):
        if anim is not None:
            kwargs = {}
            if animation_dur is not None and anim not in (group,):
                kwargs["duration"] = animation_dur
            seg.add_animation(anim, **kwargs)
    if transition is not None:
        if transition_dur is not None:
            seg.add_transition(transition, duration=transition_dur)
        else:
            seg.add_transition(transition)
    for flt, intensity in filters:
        seg.add_filter(flt, intensity)
    if effect is not None:
        seg.add_effect(effect, list(effect_params) if effect_params is not None else None)
    if background_fill is not None:
        seg.add_background_filling(*background_fill)

    script.add_segment(seg, track)
    return seg


# --------------------------------------------------------------- texts -------
def add_text(
    script,
    track: str,
    text: str,
    start: Number,
    end: Number,
    *,
    font_name: str = config.FONT_SANS,
    size: float = 5.0,
    color: Tuple[float, float, float] = WHITE,
    align: int = 1,
    x: float = 0.0,
    y: float = 0.0,
    bold: bool = False,
    italic: bool = False,
    underline: bool = False,
    alpha: float = 1.0,
    border: Optional[cc.TextBorder] = None,
    background: Optional[cc.TextBackground] = None,
    shadow: Optional[cc.TextShadow] = None,
    intro: Optional[str] = None,
    outro: Optional[str] = None,
    loop: Optional[str] = None,
    intro_dur: Optional[Number] = None,
    outro_dur: Optional[Number] = None,
    auto_wrapping: bool = False,
    max_line_width: float = 0.86,
    letter_spacing: int = 0,
    line_spacing: int = 0,
    clip_settings: Optional[cc.ClipSettings] = None,
):
    """Add a styled text segment (with optional text animations) to a text track."""
    style = cc.TextStyle(size=size, bold=bold, italic=italic, underline=underline, color=color,
                         alpha=alpha, align=align, letter_spacing=letter_spacing,
                         line_spacing=line_spacing, auto_wrapping=auto_wrapping,
                         max_line_width=max_line_width)
    clip = clip_settings or ClipSettings(transform_x=x, transform_y=y)
    seg = cc.TextSegment(text, trange_seconds(start, end=end), font=font(font_name), style=style,
                         clip_settings=clip, border=border, background=background, shadow=shadow)
    if intro is not None:
        seg.add_animation(TextIntro[intro], duration=intro_dur)
    if outro is not None:
        seg.add_animation(TextOutro[outro], duration=outro_dur)
    if loop is not None:
        seg.add_animation(TextLoopAnim[loop])
    script.add_segment(seg, track)
    return seg


# ---------------------------------------------------------- effect tracks ----
def add_filter_track(script, name: str, flt: FilterType, start: Number, end: Number, intensity: float = 50.0,
                     relative_index: int = 0):
    add_track(script, cc.TrackType.filter, name, relative_index=relative_index)
    script.add_filter(flt, trange_seconds(start, end=end), track_name=name, intensity=intensity)


def add_effect_track(script, name: str, fx: VideoSceneEffectType, start: Number, end: Number,
                     params: Optional[Sequence[Optional[float]]] = None, relative_index: int = 0):
    add_track(script, cc.TrackType.effect, name, relative_index=relative_index)
    script.add_effect(fx, trange_seconds(start, end=end), track_name=name, params=list(params) if params else None)


# -------------------------------------------------------------- anims --------
def T(name: str) -> TransitionType:
    return TransitionType[name]


def F(name: str) -> FilterType:
    return FilterType[name]


def IN(name: str) -> IntroType:
    return IntroType[name]


def OUT(name: str) -> OutroType:
    return OutroType[name]


def G(name: str) -> GroupAnimationType:
    return GroupAnimationType[name]
