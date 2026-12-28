"""Timeline patterns for the CapCut Creator template factory (9:16, 1080x1920, 30 fps).

Sources: ``jabaran-detail-editing.md`` in this folder. The timings / captions follow the
production blueprints in that document. Slot footage comes from ``assets_bank/<theme>/slot_NN.*``
when present; otherwise a generated placeholder card is used so the draft can still be opened,
checked and exported in CapCut.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Dict, List, Optional

import pycapcut as cc
from pycapcut import SEC

from . import config, kit, media

WHITE, CREAM, YELLOW, PINK = kit.WHITE, kit.CREAM, kit.YELLOW, kit.PINK


@dataclass
class PatternInfo:
    key: str
    market: str  # "non_domestic" | "domestic"
    name: str
    draft_name: str
    title: str
    caption: str
    hashtags: List[str]
    duration: float
    slots: int
    cover_title: str
    cover_subtitle: str = ""
    cover_style: str = "sans"  # sans | serif | script
    notes: List[str] = field(default_factory=list)


@dataclass
class BuildResult:
    info: PatternInfo
    draft_name: str
    draft_dir: Path
    cover_source: Path


Builder = Callable[[Optional[Path], Optional[str]], BuildResult]
REGISTRY: Dict[str, tuple] = {}

COMMON_MANUAL_STEPS = [
    "Buka draft di CapCut Desktop, cek preview 1x putar penuh.",
    "Pilih musik dari library commercial CapCut (atau sound sesuai pasar), pasang di track audio, atur fade in/out sesuai jabaran pola.",
    "Tandai beat (Irama/Beats) dan geser titik potong bila perlu; pastikan copyright verification passed saat posting.",
    "Ganti placeholder dengan mentahan asli (taruh di assets_bank/<tema>/slot_NN.* lalu rebuild) atau lewat Replace di CapCut.",
    "Cek font tersedia di akun/region, grading antar klip, cover, dan tidak ada typo.",
    "Upload sebagai template: judul kata kunci, caption, hashtag, monetisasi ON, lalu catat di tracker.",
]


def _register(info: PatternInfo, builder: Builder) -> None:
    REGISTRY[info.key] = (info, builder)


def _caption(script, track, text, start, end, *, y=-0.44, x=-0.40, color=WHITE, font_name=None,
             size=6.2, intro="渐显", outro="渐隐", **kw):
    return kit.add_text(script, track, text, start, end, font_name=font_name or config.FONT_SANS,
                        size=size, color=color, align=1, x=x, y=y, shadow=kit.CAPTION_SHADOW,
                        intro=intro, outro=outro, intro_dur=0.25 * SEC, outro_dur=0.2 * SEC, **kw)


def _assets(theme: str, specs):
    return [media.slot_asset(theme, i, palette, label) for i, (palette, label) in enumerate(specs)]


# =====================================================================================
# NON-DOMESTIC
# =====================================================================================

ND_DAILY_VLOG = PatternInfo(
    key="nd_daily_vlog", market="non_domestic", name="Daily Vlog Cinematic",
    draft_name="ND-A Daily Vlog (demo)", title="DAILY VLOG",
    caption="A cinematic daily vlog template with soft film-like transitions.",
    hashtags=["#dailyvlog", "#vlog", "#aesthetic", "#cinematic", "#protemplate"],
    duration=21.0, slots=8, cover_title="DAILY VLOG", cover_subtitle="moments in life", cover_style="sans",
    notes=["8 slot / 21 detik (versi produksi realistis; varian 59 slot memecah bagian isi jadi 0,3-0,5 detik).",
           "Transisi: 抖动 (whip) + 叠化. Efek: filter 冷蓝 tipis di track grade.",
           "Musik: instrumental cinematic/piano BPM 70-95, potong mulai hook, fade out 0,8-1,5 detik."],
)


def _build_nd_daily_vlog(drafts_dir=None, name=None) -> BuildResult:
    script = kit.create_draft(name or ND_DAILY_VLOG.draft_name, drafts_dir)
    kit.add_track(script, cc.TrackType.video, "main", 0)
    for i, track in enumerate(("title", "sub", "caption", "close"), start=1):
        kit.add_track(script, cc.TrackType.text, track, i)

    theme = "nd_daily_vlog_city"
    specs = [("city", "OPENING"), ("morning", "COFFEE"), ("work", "ON MY WAY"), ("city", "CITY WALK"),
             ("detail", "LITTLE THINGS"), ("golden", "GOLDEN HOUR"), ("dusk", "DUSK"), ("night", "NIGHT"),
             ("ending", "HOME")]
    a = _assets(theme, specs)

    # opening hook + title (0.00-2.40)
    kit.add_clip(script, "main", a[0], 0.0, 2.4, kf_scale=[(0, 1.15), (0.4, 1.0), (2.4, 1.03)])
    kit.add_text(script, "title", "DAILY VLOG", 0.45, 2.4, font_name=config.FONT_TITLE_CONDENSED, size=38,
                 color=WHITE, y=0.12, shadow=kit.SOFT_SHADOW_WIDE, intro="渐显", outro="渐隐",
                 intro_dur=0.4 * SEC, outro_dur=0.3 * SEC)
    kit.add_text(script, "sub", "moments in life", 0.75, 2.4, font_name=config.FONT_SANS, size=9.6,
                 color=CREAM, y=-0.04, shadow=kit.CAPTION_SHADOW, intro="渐显", outro="渐隐",
                 intro_dur=0.4 * SEC, outro_dur=0.3 * SEC)

    # slot 1 (2.40-4.90) -> whip transition at 4.90
    kit.add_clip(script, "main", a[1], 2.4, 4.9, kf_scale=[(0, 1.0), (2.5, 1.06)], kf_x=[(0, 0.0), (2.5, 0.028)],
                 transition=kit.T("抖动"), transition_dur=0.3 * SEC)
    _caption(script, "caption", "07:12 am", 2.6, 4.8)

    # slot 2 (4.90-7.40)
    kit.add_clip(script, "main", a[2], 4.9, 7.4, kf_scale=[(0, 1.04), (2.5, 1.0)])
    _caption(script, "caption", "on my way", 5.1, 7.3)

    # slot 3 (7.40-9.90) -> dissolve at 9.90
    kit.add_clip(script, "main", a[3], 7.4, 9.9, kf_scale=[(0, 1.0), (1.0, 1.06), (2.5, 1.04)],
                 transition=kit.T("叠化"), transition_dur=0.3 * SEC)

    # slot 4 (9.90-12.40)
    kit.add_clip(script, "main", a[4], 9.9, 12.4, kf_scale=[(0, 1.08), (2.5, 1.0)])
    _caption(script, "caption", "little things", 10.1, 12.3)

    # slot 5 (12.40-14.90)
    kit.add_clip(script, "main", a[5], 12.4, 14.9, kf_scale=[(0, 1.08), (2.5, 1.02)])

    # slot 6 (14.90-17.40) -> dissolve at 17.40
    kit.add_clip(script, "main", a[6], 14.9, 17.4, kf_scale=[(0, 1.0), (2.5, 1.05)],
                 transition=kit.T("叠化"), transition_dur=0.4 * SEC)
    _caption(script, "caption", "golden hour", 15.1, 17.3)

    # slot 7 (17.40-19.40) -> dissolve into closing at 19.40
    kit.add_clip(script, "main", a[7], 17.4, 19.4, kf_scale=[(0, 1.0), (2.0, 1.04)],
                 transition=kit.T("叠化"), transition_dur=0.4 * SEC)

    # closing (19.40-21.00) with fade to black in the last 0.4s
    kit.add_clip(script, "main", a[8], 19.4, 21.0, kf_scale=[(0, 1.04), (1.6, 1.0)],
                 kf_alpha=[(0, 1.0), (1.2, 1.0), (1.6, 0.0)])
    kit.add_text(script, "close", "thank you for everything", 19.6, 21.0, font_name=config.FONT_SERIF_ITALIC,
                 size=13, color=WHITE, y=-0.03, shadow=kit.SOFT_SHADOW, intro="渐显", intro_dur=0.5 * SEC)
    _caption(script, "sub", "see you tomorrow", 19.9, 21.0, y=-0.19, size=8.0, intro="渐显", outro=None, x=0.0)

    kit.add_filter_track(script, "grade", kit.F("冷蓝"), 0.0, 21.0, intensity=18)
    script.save()
    return BuildResult(ND_DAILY_VLOG, name or ND_DAILY_VLOG.draft_name, Path(script.save_path).parent, a[0])


_register(ND_DAILY_VLOG, _build_nd_daily_vlog)


# -------------------------------------------------------------------------------------
ND_WEEKEND = PatternInfo(
    key="nd_weekend_story", market="non_domestic", name="Weekend Story / Travel",
    draft_name="ND-B Weekend Story (demo)", title="WEEKEND STORY",
    caption="Weekend travel cinematic template — one city, one mood.",
    hashtags=["#weekend", "#travel", "#vlog", "#cinematic", "#citylife"],
    duration=24.0, slots=9, cover_title="WEEKEND STORY", cover_subtitle="weekend in the city", cover_style="serif",
    notes=["24 detik, 9 slot. Satu kota satu tone agar selaras (demo ini mencampur klip kota AS; ganti sesuai tema).",
           "Transisi: 抖动 (whip) + 叠化. Filter 冷蓝 tipis.",
           "Musik: instrumental travel/piano atau indie pop BPM 90-115, potong mulai hook."],
)


def _build_nd_weekend(drafts_dir=None, name=None) -> BuildResult:
    script = kit.create_draft(name or ND_WEEKEND.draft_name, drafts_dir)
    kit.add_track(script, cc.TrackType.video, "main", 0)
    for i, track in enumerate(("title", "sub", "caption", "close"), start=1):
        kit.add_track(script, cc.TrackType.text, track, i)

    theme = "nd_weekend_newyork"
    specs = [("city", "ARRIVE"), ("city", "DAY ONE"), ("work", "CITY WALK"), ("morning", "CAFE"),
             ("detail", "BRIDGE"), ("detail", "DETAILS"), ("golden", "GOLDEN HOUR"), ("night", "CITY LIGHTS"),
             ("dusk", "GOING HOME"), ("ending", "SEE YOU")]
    a = _assets(theme, specs)

    # opening 0-2.0
    kit.add_clip(script, "main", a[0], 0.0, 2.0, kf_scale=[(0, 1.0), (2.0, 1.12)],
                 transition=kit.T("抖动"), transition_dur=0.3 * SEC)
    kit.add_text(script, "title", "WEEKEND STORY", 0.25, 2.0, font_name=config.FONT_TITLE_CONDENSED, size=31,
                 color=WHITE, y=0.12, shadow=kit.SOFT_SHADOW_WIDE, intro="渐显", outro="渐隐",
                 intro_dur=0.4 * SEC, outro_dur=0.3 * SEC)
    kit.add_text(script, "sub", "weekend in the city", 0.5, 2.0, font_name=config.FONT_SANS, size=9.6, color=CREAM,
                 y=-0.04, shadow=kit.CAPTION_SHADOW, intro="渐显", outro="渐隐", intro_dur=0.4 * SEC, outro_dur=0.3 * SEC)

    # slot 1 (2.0-4.5)
    kit.add_clip(script, "main", a[1], 2.0, 4.5, kf_scale=[(0, 1.05), (2.5, 1.0)])
    _caption(script, "caption", "day one", 2.2, 4.4)

    # slot 2 (4.5-7.0) pan right
    kit.add_clip(script, "main", a[2], 4.5, 7.0, kf_scale=[(0, 1.05), (2.5, 1.05)], kf_x=[(0, -0.03), (2.5, 0.03)])

    # slot 3 (7.0-9.5) -> dissolve at 9.5
    kit.add_clip(script, "main", a[3], 7.0, 9.5, kf_scale=[(0, 1.0), (2.5, 1.06)],
                 transition=kit.T("叠化"), transition_dur=0.3 * SEC)
    _caption(script, "caption", "slow morning", 7.2, 9.4)

    # slot 4 (9.5-12.0)
    kit.add_clip(script, "main", a[4], 9.5, 12.0, kf_scale=[(0, 1.06), (2.5, 1.0)])
    _caption(script, "caption", "brooklyn bridge", 9.7, 11.9)

    # slot 5 (12.0-14.5)
    kit.add_clip(script, "main", a[5], 12.0, 14.5, kf_scale=[(0, 1.0), (2.5, 1.05)])

    # slot 6 (14.5-17.0) zoom out -> dissolve at 17.0
    kit.add_clip(script, "main", a[6], 14.5, 17.0, kf_scale=[(0, 1.1), (2.5, 1.0)],
                 transition=kit.T("叠化"), transition_dur=0.3 * SEC)
    _caption(script, "caption", "golden hour in the city", 14.7, 16.9, x=-0.30)

    # slot 7 (17.0-19.5)
    kit.add_clip(script, "main", a[7], 17.0, 19.5, kf_scale=[(0, 1.05), (2.5, 1.0)])
    _caption(script, "caption", "city lights", 17.2, 19.4)

    # slot 8 (19.5-22.0) -> dissolve into closing
    kit.add_clip(script, "main", a[8], 19.5, 22.0, kf_scale=[(0, 1.05), (2.5, 1.0)],
                 transition=kit.T("叠化"), transition_dur=0.4 * SEC)

    # closing 22.0-24.0
    kit.add_clip(script, "main", a[9], 22.0, 24.0, kf_scale=[(0, 1.04), (2.0, 1.0)],
                 kf_alpha=[(0, 1.0), (1.0, 1.0), (2.0, 0.0)])
    kit.add_text(script, "close", "see you monday", 22.2, 24.0, font_name=config.FONT_SERIF_ITALIC, size=15,
                 color=WHITE, y=-0.03, shadow=kit.SOFT_SHADOW, intro="渐显", intro_dur=0.4 * SEC)

    kit.add_filter_track(script, "grade", kit.F("冷蓝"), 0.0, 24.0, intensity=15)
    script.save()
    return BuildResult(ND_WEEKEND, name or ND_WEEKEND.draft_name, Path(script.save_path).parent, a[0])


_register(ND_WEEKEND, _build_nd_weekend)


# -------------------------------------------------------------------------------------
ND_COMING_SOON = PatternInfo(
    key="nd_coming_soon", market="non_domestic", name="Coming Soon / Trailer / Intro",
    draft_name="ND-C Coming Soon (demo)", title="COMING SOON",
    caption="Epic teaser template for launches, announcements and events.",
    hashtags=["#comingsoon", "#trailer", "#teaser", "#intro", "#cinematic"],
    duration=20.0, slots=4, cover_title="COMING SOON", cover_subtitle="stay tuned", cover_style="sans",
    notes=["20 detik, 4 slot. Teaser gelap di awal, hero slow motion, penutup fade to black.",
           "Transisi: 闪白, 推近, 叠化. Font kapital tebal (Anton/Bebas Neue).",
           "Musik: trailer cinematic (riser + hit) dari library commercial; tanpa fade out panjang."],
)


def _build_nd_coming_soon(drafts_dir=None, name=None) -> BuildResult:
    script = kit.create_draft(name or ND_COMING_SOON.draft_name, drafts_dir)
    kit.add_track(script, cc.TrackType.video, "main", 0)
    for i, track in enumerate(("title", "small", "sub"), start=1):
        kit.add_track(script, cc.TrackType.text, track, i)

    theme = "nd_coming_soon"
    specs = [("teaser", "TEASER"), ("black", "TEASER 2"), ("teal", "HERO"), ("detail", "DETAIL"),
             ("hero_red", "CLIMAX"), ("black", "STAY TUNED")]
    a = _assets(theme, specs)

    # teaser 2 x 1.5s
    kit.add_clip(script, "main", a[0], 0.0, 1.5, kf_scale=[(0, 1.0), (1.5, 1.05)],
                 transition=kit.T("闪白"), transition_dur=0.2 * SEC)
    kit.add_text(script, "title", "ARE YOU", 0.2, 1.45, font_name=config.FONT_TITLE_SANS, size=40, color=WHITE,
                 y=0.05, shadow=kit.SOFT_SHADOW_WIDE, intro="放大", outro="渐隐", intro_dur=0.3 * SEC, outro_dur=0.15 * SEC)

    kit.add_clip(script, "main", a[1], 1.5, 3.0, kf_scale=[(0, 1.05), (1.5, 1.0)],
                 transition=kit.T("闪白"), transition_dur=0.25 * SEC)
    kit.add_text(script, "title", "READY?", 1.6, 2.95, font_name=config.FONT_TITLE_SANS, size=46, color=WHITE,
                 y=0.0, shadow=kit.SOFT_SHADOW_WIDE, intro="放大", outro="渐隐", intro_dur=0.25 * SEC, outro_dur=0.15 * SEC)

    # hero 1 (3.0-8.0)
    kit.add_clip(script, "main", a[2], 3.0, 8.0, kf_scale=[(0, 1.0), (5.0, 1.15)],
                 transition=kit.T("推近"), transition_dur=0.3 * SEC)

    # detail (8.0-13.0) with date
    kit.add_clip(script, "main", a[3], 8.0, 13.0, kf_scale=[(0, 1.04), (5.0, 1.0)],
                 transition=kit.T("闪白"), transition_dur=0.3 * SEC)
    kit.add_text(script, "small", "07 . 07 . 2026", 8.3, 12.8, font_name=config.FONT_SANS, size=6.2, color=CREAM,
                 y=-0.36, shadow=kit.CAPTION_SHADOW, intro="渐显", outro="渐隐", intro_dur=0.3 * SEC, outro_dur=0.25 * SEC)

    # climax (13.0-17.0)
    kit.add_clip(script, "main", a[4], 13.0, 17.0, kf_scale=[(0, 1.0), (4.0, 1.08)],
                 transition=kit.T("叠化"), transition_dur=0.4 * SEC)
    kit.add_text(script, "title", "COMING SOON", 13.15, 17.0, font_name=config.FONT_TITLE_SANS, size=28,
                 color=WHITE, y=0.0, shadow=kit.SOFT_SHADOW_WIDE, intro="放大", intro_dur=0.35 * SEC)

    # closing (17.0-20.0)
    kit.add_clip(script, "main", a[5], 17.0, 20.0, kf_scale=[(0, 1.06), (3.0, 1.0)],
                 kf_alpha=[(0, 1.0), (2.4, 1.0), (3.0, 0.0)])
    kit.add_text(script, "small", "stay tuned", 17.2, 20.0, font_name=config.FONT_SANS, size=10.5, color=WHITE,
                 y=-0.03, shadow=kit.CAPTION_SHADOW, intro="渐显", intro_dur=0.4 * SEC)
    kit.add_text(script, "sub", "something big is coming", 17.5, 20.0, font_name=config.FONT_SANS, size=7.6,
                 color=CREAM, y=-0.19, shadow=kit.CAPTION_SHADOW, intro="渐显", intro_dur=0.4 * SEC)

    script.save()
    return BuildResult(ND_COMING_SOON, name or ND_COMING_SOON.draft_name, Path(script.save_path).parent, a[2])


_register(ND_COMING_SOON, _build_nd_coming_soon)


# -------------------------------------------------------------------------------------
ND_BIRTHDAY = PatternInfo(
    key="nd_birthday", market="non_domestic", name="Birthday / Recap Aesthetic — Birthday",
    draft_name="ND-D Birthday Aesthetic (demo)", title="HAPPY BIRTHDAY",
    caption="Soft pastel birthday template — tag your best friend.",
    hashtags=["#birthday", "#happybirthday", "#aesthetic", "#birthdaytemplate", "#bestie"],
    duration=18.0, slots=6, cover_title="HAPPY BIRTHDAY", cover_subtitle="another year", cover_style="script",
    notes=["18 detik, 6 foto. Pastel, dissolve lembut, script + sans (maks 2 font).",
           "Filter 温柔 tipis di track grade.",
           "Musik: music box / piano birthday dari library commercial, fade out 1,5 detik."],
)


def _build_nd_birthday(drafts_dir=None, name=None) -> BuildResult:
    script = kit.create_draft(name or ND_BIRTHDAY.draft_name, drafts_dir)
    kit.add_track(script, cc.TrackType.video, "main", 0)
    for i, track in enumerate(("title", "sub", "caption", "close"), start=1):
        kit.add_track(script, cc.TrackType.text, track, i)

    theme = "nd_birthday_pastel"
    specs = [("pastel_pink", "OPEN"), ("pastel_lav", "ONE"), ("pastel_mint", "TWO"), ("pastel_pink", "THREE"),
             ("pastel_lav", "FOUR"), ("pastel_mint", "FIVE"), ("pastel_pink", "CLOSE")]
    a = _assets(theme, specs)

    kit.add_clip(script, "main", a[0], 0.0, 2.5, kf_scale=[(0, 1.0), (2.5, 1.07)],
                 transition=kit.T("叠化"), transition_dur=0.4 * SEC)
    kit.add_text(script, "title", "happy birthday", 0.3, 2.5, font_name=config.FONT_SCRIPT, size=19, color=WHITE,
                 y=0.07, shadow=kit.SOFT_SHADOW, intro="渐显", outro="渐隐", intro_dur=0.4 * SEC, outro_dur=0.3 * SEC)
    kit.add_text(script, "sub", "nama kamu", 0.6, 2.5, font_name=config.FONT_SANS, size=9.0, color=CREAM,
                 y=-0.06, shadow=kit.CAPTION_SHADOW, intro="渐显", outro="渐隐", intro_dur=0.4 * SEC, outro_dur=0.3 * SEC)

    kit.add_clip(script, "main", a[1], 2.5, 5.0, kf_scale=[(0, 1.05), (2.5, 1.0)])
    _caption(script, "caption", "another year", 2.7, 4.8, y=-0.44)

    kit.add_clip(script, "main", a[2], 5.0, 7.5, kf_scale=[(0, 1.0), (2.5, 1.05)], kf_x=[(0, -0.025), (2.5, 0.025)],
                 transition=kit.T("叠化"), transition_dur=0.4 * SEC)

    kit.add_clip(script, "main", a[3], 7.5, 10.0, kf_scale=[(0, 1.0), (2.5, 1.06)])
    _caption(script, "caption", "make a wish", 7.7, 9.8)

    kit.add_clip(script, "main", a[4], 10.0, 12.5, kf_scale=[(0, 1.08), (2.5, 1.0)])
    _caption(script, "caption", "07 . 07 . 1999", 10.2, 12.3)

    kit.add_clip(script, "main", a[5], 12.5, 15.0, kf_scale=[(0, 1.0), (2.5, 1.05)],
                 transition=kit.T("叠化"), transition_dur=0.4 * SEC)

    kit.add_clip(script, "main", a[6], 15.0, 18.0, kf_scale=[(0, 1.0), (3.0, 1.05)],
                 kf_alpha=[(0, 1.0), (2.5, 1.0), (3.0, 0.0)])
    kit.add_text(script, "close", "happy birthday to you", 15.2, 18.0, font_name=config.FONT_SCRIPT, size=13.5,
                 color=WHITE, y=0.0, shadow=kit.SOFT_SHADOW, intro="渐显", intro_dur=0.4 * SEC)
    _caption(script, "sub", "with love, nama kamu", 15.6, 18.0, y=-0.18, size=8.2, intro="渐显", outro=None, x=0.0)

    kit.add_filter_track(script, "grade", kit.F("温柔"), 0.0, 18.0, intensity=30)
    script.save()
    return BuildResult(ND_BIRTHDAY, name or ND_BIRTHDAY.draft_name, Path(script.save_path).parent, a[0])


_register(ND_BIRTHDAY, _build_nd_birthday)


# -------------------------------------------------------------------------------------
ND_RECAP = PatternInfo(
    key="nd_recap", market="non_domestic", name="Birthday / Recap Aesthetic — Monthly Recap",
    draft_name="ND-E January Recap (demo)", title="JANUARY RECAP",
    caption="Monthly recap template — swap the month and your favourite moments.",
    hashtags=["#recap", "#monthlyrecap", "#january", "#aesthetic", "#memories"],
    duration=24.0, slots=10, cover_title="JANUARY RECAP", cover_subtitle="thank you, january", cover_style="serif",
    notes=["24 detik, 10 klip @2 detik + label tanggal kecil.",
           "Transisi bergantian 抖动 dan 叠化 (2 jenis). Filter 冷蓝 tipis.",
           "Musik: pop Inggris ringan / instrumental nostalgic, potong hook, fade out di penutup."],
)


def _build_nd_recap(drafts_dir=None, name=None) -> BuildResult:
    script = kit.create_draft(name or ND_RECAP.draft_name, drafts_dir)
    kit.add_track(script, cc.TrackType.video, "main", 0)
    for i, track in enumerate(("title", "sub", "caption", "close"), start=1):
        kit.add_track(script, cc.TrackType.text, track, i)

    theme = "nd_recap"
    dates = ["jan 03", "jan 07", "jan 11", "jan 15", "jan 19", "jan 23", "jan 26", "jan 29", "jan 30", "jan 31"]
    palettes = ["city", "morning", "golden", "night", "detail", "dusk", "work", "golden", "night", "ending"]
    specs = [("dusk", "JANUARY")] + [(p, d.upper()) for p, d in zip(palettes, dates)] + [("ending", "FEBRUARY")]
    a = _assets(theme, specs)

    # opening 0-2.0
    kit.add_clip(script, "main", a[0], 0.0, 2.0, kf_scale=[(0, 1.0), (2.0, 1.06)],
                 transition=kit.T("叠化"), transition_dur=0.3 * SEC)
    kit.add_text(script, "title", "JANUARY RECAP", 0.25, 2.0, font_name=config.FONT_TITLE_CONDENSED, size=31,
                 color=WHITE, y=0.10, shadow=kit.SOFT_SHADOW_WIDE, intro="渐显", outro="渐隐",
                 intro_dur=0.35 * SEC, outro_dur=0.25 * SEC)
    kit.add_text(script, "sub", "2026", 0.5, 2.0, font_name=config.FONT_SANS, size=9.0, color=CREAM, y=0.0,
                 shadow=kit.CAPTION_SHADOW, intro="渐显", outro="渐隐", intro_dur=0.35 * SEC, outro_dur=0.25 * SEC)

    # 10 slots x 2.0s (2.0-22.0)
    for i in range(10):
        start = 2.0 + i * 2.0
        end = start + 2.0
        if i % 2 == 0:
            kf_scale, kf_x = [(0, 1.0), (2.0, 1.06)], None
            tr = kit.T("抖动")
        else:
            kf_scale, kf_x = [(0, 1.08), (2.0, 1.0)], [(0, -0.03), (2.0, 0.03)]
            tr = kit.T("叠化")
        kit.add_clip(script, "main", a[i + 1], start, end, kf_scale=kf_scale, kf_x=kf_x,
                     transition=tr, transition_dur=0.3 * SEC)
        _caption(script, "caption", dates[i], start + 0.2, end - 0.15, y=-0.42, x=-0.42, size=6.2)

    # closing 22.0-24.0
    kit.add_clip(script, "main", a[-1], 22.0, 24.0, kf_scale=[(0, 1.05), (2.0, 1.0)],
                 kf_alpha=[(0, 1.0), (1.5, 1.0), (2.0, 0.0)])
    kit.add_text(script, "close", "thank you, january", 22.15, 23.05, font_name=config.FONT_SERIF_ITALIC, size=14,
                 color=WHITE, y=0.0, shadow=kit.SOFT_SHADOW, intro="渐显", outro="渐隐",
                 intro_dur=0.25 * SEC, outro_dur=0.2 * SEC)
    kit.add_text(script, "close", "hello, february", 23.1, 24.0, font_name=config.FONT_TITLE_CONDENSED, size=20,
                 color=WHITE, y=0.0, shadow=kit.SOFT_SHADOW_WIDE, intro="渐显", outro="渐隐",
                 intro_dur=0.25 * SEC, outro_dur=0.2 * SEC)

    kit.add_filter_track(script, "grade", kit.F("冷蓝"), 0.0, 24.0, intensity=12)
    script.save()
    return BuildResult(ND_RECAP, name or ND_RECAP.draft_name, Path(script.save_path).parent, a[0])


_register(ND_RECAP, _build_nd_recap)


# =====================================================================================
# DOMESTIC
# =====================================================================================

D_JJ_LOOP = PatternInfo(
    key="d_jj_loop", market="domestic", name="Jedag-Jedug Foto (JJ Loop)",
    draft_name="D-A JJ Loop (demo)", title="JJ LOOP",
    caption="Creator Lab for CapCutte jedag-jedug 2 foto, beat punch + mirror + filter gonta-ganti.",
    hashtags=["#jedagjedug", "#jj", "#capcuttemplate", "#jjloop", "#fyp"],
    duration=12.0, slots=2, cover_title="JJ LOOP", cover_subtitle="jedag jedug", cover_style="sans",
    notes=["12 detik, 2 foto. Siklus beat 0,45 detik; drop 0,225 detik (16 potongan).",
           "Punch zoom 115-128%, mirror, rotate +/-2-3 derajat, filter gonta-ganti tiap 2 beat.",
           "Musik: DJ/breakbeat/phonk lokal; untuk monetisasi pilih sound yang lolos copyright check."],
)


def _build_d_jj_loop(drafts_dir=None, name=None) -> BuildResult:
    script = kit.create_draft(name or D_JJ_LOOP.draft_name, drafts_dir)
    kit.add_track(script, cc.TrackType.video, "main", 0)
    for i, track in enumerate(("title", "lyric"), start=1):
        kit.add_track(script, cc.TrackType.text, track, i)

    theme = "d_jj_foto"
    specs = [("neon", "FOTO 1"), ("hero_red", "FOTO 2")]
    a = _assets(theme, specs)
    mat_a = cc.VideoMaterial(str(a[0]))
    mat_b = cc.VideoMaterial(str(a[1]))
    mats = (mat_a, mat_b)

    # intro 0.0-1.8
    kit.add_clip(script, "main", a[0], 0.0, 1.8, material=mat_a, kf_scale=[(0, 1.0), (1.8, 1.1)])
    kit.add_text(script, "title", "JEDAG JEDUG", 0.15, 1.8, font_name=config.FONT_CJK_BOLD, size=21, color=YELLOW,
                 y=0.07, border=kit.HARD_BORDER, intro="放大", outro="渐隐", intro_dur=0.25 * SEC, outro_dur=0.15 * SEC)

    # beats 1.8-7.2: 12 x 0.45s
    beat_filters = [None, ("冷蓝", 55), ("BW_2", 85), ("VHS_I", 55), ("冷蓝", 40), ("BW_2", 85)]
    for i in range(12):
        start = 1.8 + 0.45 * i
        end = start + 0.45
        mat = mats[i % 2]
        filt = beat_filters[(i // 2) % len(beat_filters)]
        filters = [(kit.F(filt[0]), filt[1])] if filt else []
        kit.add_clip(script, "main", a[i % 2], start, end, material=mat, flip_h=(i % 2 == 1),
                     x=0.05 if i % 2 == 0 else -0.05, rotation=1.8 if i % 2 == 0 else -1.8,
                     kf_scale=[(0, 1.20), (0.10, 1.06), (0.45, 1.12)], filters=filters)

    # drop 7.2-10.8: 16 x 0.225s
    drop_filters = [None, ("BW_2", 90), ("冷蓝", 60), ("VHS_I", 50)]
    for j in range(16):
        start = 7.2 + 0.225 * j
        end = start + 0.225
        mat = mats[j % 2]
        filt = drop_filters[(j // 2) % len(drop_filters)]
        filters = [(kit.F(filt[0]), filt[1])] if filt else []
        kit.add_clip(script, "main", a[j % 2], start, end, material=mat, flip_h=(j % 2 == 1),
                     x=0.07 if j % 2 == 0 else -0.07, rotation=3.0 if j % 2 == 0 else -3.0,
                     kf_scale=[(0, 1.28), (0.07, 1.12), (0.225, 1.16)], filters=filters)

    # closing loop 10.8-12.0 back to photo 1 at scale 1.0
    kit.add_clip(script, "main", a[0], 10.8, 12.0, material=mat_a, kf_scale=[(0, 1.10), (1.2, 1.0)])

    # lyrics
    kit.add_text(script, "lyric", "gak usah minder", 1.85, 4.5, font_name=config.FONT_SANS_BOLD, size=14,
                 color=WHITE, y=0.34, border=kit.THIN_BORDER, intro="放大", outro="渐隐",
                 intro_dur=0.15 * SEC, outro_dur=0.1 * SEC)
    kit.add_text(script, "lyric", "yang penting joget", 4.5, 7.2, font_name=config.FONT_SANS_BOLD, size=14,
                 color=WHITE, y=0.34, border=kit.THIN_BORDER, intro="放大", outro="渐隐",
                 intro_dur=0.15 * SEC, outro_dur=0.1 * SEC)
    kit.add_text(script, "lyric", "GAS POLL", 7.2, 10.8, font_name=config.FONT_TITLE_SANS, size=30, color=YELLOW,
                 y=0.0, border=kit.HARD_BORDER, intro="放大", loop="晃动", intro_dur=0.2 * SEC)

    script.save()
    return BuildResult(D_JJ_LOOP, name or D_JJ_LOOP.draft_name, Path(script.save_path).parent, a[0])


_register(D_JJ_LOOP, _build_d_jj_loop)


# -------------------------------------------------------------------------------------
D_QUOTES = PatternInfo(
    key="d_quotes", market="domestic", name="Quotes / POV Galau",
    draft_name="D-B Quotes Galau (demo)", title="KATA-KATA HARI INI",
    caption="Creator Lab for CapCutte quotes dan POV galau 3 latar, tinggal ganti kata-katanya.",
    hashtags=["#katakata", "#quotes", "#galau", "#pov", "#fyp"],
    duration=15.0, slots=3, cover_title="KATA-KATA HARI INI", cover_subtitle="galau? baca ini", cover_style="serif",
    notes=["15 detik, 3 latar (latar pertama dipakai lagi di penutup).",
           "Font serif italic untuk quotes, sans bold untuk POV. Kata kunci kuning bisa di-highlight manual.",
           "Musik: lagu galau Indonesia / piano sedih sound lokal; risiko copyright, cek saat posting."],
)


def _build_d_quotes(drafts_dir=None, name=None) -> BuildResult:
    script = kit.create_draft(name or D_QUOTES.draft_name, drafts_dir)
    kit.add_track(script, cc.TrackType.video, "main", 0)
    for i, track in enumerate(("text", "username"), start=1):
        kit.add_track(script, cc.TrackType.text, track, i)

    theme = "d_quotes_galau"
    specs = [("rain", "HUJAN"), ("night_street", "JALAN MALAM"), ("dark_room", "KAMAR GELAP")]
    a = _assets(theme, specs)

    kit.add_clip(script, "main", a[0], 0.0, 3.0, kf_scale=[(0, 1.0), (3.0, 1.05)],
                 transition=kit.T("叠化"), transition_dur=0.4 * SEC)
    kit.add_clip(script, "main", a[1], 3.0, 7.0, kf_scale=[(0, 1.0), (4.0, 1.06)],
                 transition=kit.T("叠化"), transition_dur=0.4 * SEC)
    kit.add_clip(script, "main", a[2], 7.0, 11.0, kf_scale=[(0, 1.0), (4.0, 1.05)],
                 transition=kit.T("叠化"), transition_dur=0.4 * SEC)
    kit.add_clip(script, "main", a[0], 11.0, 15.0, kf_scale=[(0, 1.05), (4.0, 1.0)],
                 kf_alpha=[(0, 1.0), (3.5, 1.0), (4.0, 0.0)])

    kit.add_text(script, "text", "kadang yang paling capek...", 0.25, 3.0, font_name=config.FONT_SERIF_ITALIC,
                 size=12.5, color=WHITE, y=0.03, shadow=kit.SOFT_SHADOW, intro="渐显", outro="渐隐",
                 intro_dur=0.4 * SEC, outro_dur=0.25 * SEC)
    kit.add_text(script, "text", "bukan badannya,\ntapi pikirannya.", 3.2, 7.0, font_name=config.FONT_SERIF_ITALIC,
                 size=14.5, color=WHITE, y=0.03, shadow=kit.SOFT_SHADOW, intro="渐显", outro="渐隐",
                 intro_dur=0.4 * SEC, outro_dur=0.25 * SEC)
    kit.add_text(script, "text", "POV: kamu tetap senyum\ndi depan semua orang", 7.2, 10.8,
                 font_name=config.FONT_SANS_BOLD, size=13.2, color=WHITE, y=0.02, shadow=kit.SOFT_SHADOW,
                 intro="渐显", outro="渐隐", intro_dur=0.4 * SEC, outro_dur=0.25 * SEC)
    kit.add_text(script, "text", "semangat ya,\nkamu nggak sendiri.", 11.2, 14.7, font_name=config.FONT_SERIF_ITALIC,
                 size=14.5, color=WHITE, y=0.07, shadow=kit.SOFT_SHADOW, intro="渐显", outro="渐隐",
                 intro_dur=0.4 * SEC, outro_dur=0.3 * SEC)
    kit.add_text(script, "username", "@username", 11.4, 14.8, font_name=config.FONT_SANS, size=8.5, color=CREAM,
                 y=-0.30, shadow=kit.CAPTION_SHADOW, intro="渐显", outro="渐隐", intro_dur=0.4 * SEC, outro_dur=0.3 * SEC)

    kit.add_filter_track(script, "grade", kit.F("冷蓝"), 0.0, 15.0, intensity=35)
    script.save()
    return BuildResult(D_QUOTES, name or D_QUOTES.draft_name, Path(script.save_path).parent, a[0])


_register(D_QUOTES, _build_d_quotes)


# -------------------------------------------------------------------------------------
D_BIRTHDAY_CUTE = PatternInfo(
    key="d_birthday_cute", market="domestic", name="Birthday Aesthetic Domestik",
    draft_name="D-C Birthday Cute (demo)", title="SELAMAT ULANG TAHUN",
    caption="Creator Lab for CapCutte ulang tahun aesthetic versi Indonesia, tinggal ganti foto dan nama.",
    hashtags=["#ulangtahun", "#birthday", "#aesthetic", "#capcuttemplate", "#fyp"],
    duration=16.0, slots=5, cover_title="HAPPY BIRTHDAY", cover_subtitle="selamat ulang tahun", cover_style="script",
    notes=["16 detik, 5 foto pastel. Teks campuran Indonesia-Inggris.",
           "Dissolve lembut + zoom pelan, filter 温柔 tipis.",
           "Musik: lagu ulang tahun / pop Indonesia dari library, fade out di penutup."],
)


def _build_d_birthday_cute(drafts_dir=None, name=None) -> BuildResult:
    script = kit.create_draft(name or D_BIRTHDAY_CUTE.draft_name, drafts_dir)
    kit.add_track(script, cc.TrackType.video, "main", 0)
    for i, track in enumerate(("title", "sub", "caption", "close"), start=1):
        kit.add_track(script, cc.TrackType.text, track, i)

    theme = "d_birthday_cute"
    specs = [("pastel_pink", "OPEN"), ("pastel_lav", "ONE"), ("pastel_mint", "TWO"),
             ("pastel_pink", "THREE"), ("pastel_lav", "FOUR"), ("pastel_pink", "CLOSE")]
    a = _assets(theme, specs)

    kit.add_clip(script, "main", a[0], 0.0, 2.5, kf_scale=[(0, 1.0), (2.5, 1.07)],
                 transition=kit.T("叠化"), transition_dur=0.4 * SEC)
    kit.add_text(script, "title", "selamat ulang tahun", 0.3, 2.5, font_name=config.FONT_SCRIPT, size=14,
                 color=PINK, y=0.08, shadow=kit.SOFT_SHADOW, intro="渐显", outro="渐隐",
                 intro_dur=0.4 * SEC, outro_dur=0.3 * SEC)
    kit.add_text(script, "sub", "happy birthday to you", 0.6, 2.5, font_name=config.FONT_SANS, size=8.8,
                 color=WHITE, y=-0.055, shadow=kit.CAPTION_SHADOW, intro="渐显", outro="渐隐",
                 intro_dur=0.4 * SEC, outro_dur=0.3 * SEC)

    kit.add_clip(script, "main", a[1], 2.5, 5.0, kf_scale=[(0, 1.05), (2.5, 1.0)])
    _caption(script, "caption", "another year", 2.7, 4.8, y=-0.44, color=WHITE)

    kit.add_clip(script, "main", a[2], 5.0, 7.5, kf_scale=[(0, 1.0), (2.5, 1.05)],
                 transition=kit.T("叠化"), transition_dur=0.4 * SEC)

    kit.add_clip(script, "main", a[3], 7.5, 10.0, kf_scale=[(0, 1.0), (2.5, 1.06)])
    _caption(script, "caption", "make a wish", 7.7, 9.8, y=-0.44, color=WHITE)

    kit.add_clip(script, "main", a[4], 10.0, 12.5, kf_scale=[(0, 1.08), (2.5, 1.0)],
                 transition=kit.T("叠化"), transition_dur=0.4 * SEC)
    _caption(script, "caption", "semua doamu terkabul", 10.2, 12.3, y=-0.44, color=WHITE)

    kit.add_clip(script, "main", a[5], 12.5, 16.0, kf_scale=[(0, 1.0), (3.5, 1.05)],
                 kf_alpha=[(0, 1.0), (2.9, 1.0), (3.5, 0.0)])
    kit.add_text(script, "close", "happy birthday to you", 12.8, 16.0, font_name=config.FONT_SCRIPT, size=13.5,
                 color=WHITE, y=0.0, shadow=kit.SOFT_SHADOW, intro="渐显", intro_dur=0.4 * SEC)
    _caption(script, "sub", "with love, nama kamu", 13.2, 16.0, y=-0.18, size=8.2, intro="渐显", outro=None, x=0.0)

    kit.add_filter_track(script, "grade", kit.F("温柔"), 0.0, 16.0, intensity=30)
    script.save()
    return BuildResult(D_BIRTHDAY_CUTE, name or D_BIRTHDAY_CUTE.draft_name, Path(script.save_path).parent, a[0])


_register(D_BIRTHDAY_CUTE, _build_d_birthday_cute)


# -------------------------------------------------------------------------------------
D_JJ_MOTOR = PatternInfo(
    key="d_jj_motor", market="domestic", name="JJ Motor Cinematic",
    draft_name="D-D JJ Motor Cinematic (demo)", title="CINEMATIC MOTOR",
    caption="Creator Lab for CapCutte motor cinematic dengan drop jedag-jedug di bagian tengah.",
    hashtags=["#cinematicmotor", "#jj", "#motor", "#bikers", "#fyp"],
    duration=15.0, slots=6, cover_title="CINEMATIC MOTOR", cover_subtitle="jj x cinematic", cover_style="sans",
    notes=["15 detik, 6 klip: opening detail motor -> jalan -> drop JJ 8 beat -> penutup sunset.",
           "Transisi 抖动 + 叠化; drop memakai punch zoom, mirror, filter gonta-ganti.",
           "Musik: DJ/breakbeat lokal atau phonk; hindari material berlogo brand."],
)


def _build_d_jj_motor(drafts_dir=None, name=None) -> BuildResult:
    script = kit.create_draft(name or D_JJ_MOTOR.draft_name, drafts_dir)
    kit.add_track(script, cc.TrackType.video, "main", 0)
    for i, track in enumerate(("title", "caption"), start=1):
        kit.add_track(script, cc.TrackType.text, track, i)

    theme = "d_jj_motor"
    specs = [("teal", "OPENING"), ("work", "ROAD 1"), ("city", "ROAD 2"), ("detail", "DETAIL"),
             ("hero_red", "DROP A"), ("neon", "DROP B"), ("ending", "SUNSET")]
    a = _assets(theme, specs)
    mats = {i: cc.VideoMaterial(str(p)) for i, p in enumerate(a)}

    # opening 0-2.0
    kit.add_clip(script, "main", a[0], 0.0, 2.0, material=mats[0], kf_scale=[(0, 1.0), (2.0, 1.12)],
                 transition=kit.T("抖动"), transition_dur=0.3 * SEC)
    kit.add_text(script, "title", "CINEMATIC MOTOR", 0.2, 2.0, font_name=config.FONT_TITLE_SANS, size=19,
                 color=WHITE, y=0.06, shadow=kit.SOFT_SHADOW_WIDE, intro="渐显", outro="渐隐",
                 intro_dur=0.3 * SEC, outro_dur=0.2 * SEC)

    # jalan 2.0-8.0 (3 klip)
    kit.add_clip(script, "main", a[1], 2.0, 4.0, material=mats[1], kf_scale=[(0, 1.04), (2.0, 1.0)],
                 transition=kit.T("抖动"), transition_dur=0.3 * SEC)
    kit.add_clip(script, "main", a[2], 4.0, 6.0, material=mats[2], kf_scale=[(0, 1.05), (2.0, 1.05)],
                 kf_x=[(0, 0.0), (2.0, 0.04)], transition=kit.T("叠化"), transition_dur=0.3 * SEC)
    kit.add_clip(script, "main", a[3], 6.0, 8.0, material=mats[3], kf_scale=[(0, 1.0), (2.0, 1.06)])

    # drop JJ 8.0-12.0: 8 beat x 0.5s, alternating clip 4 & 5
    drop_filters = [None, ("冷蓝", 55), ("BW_2", 80), ("VHS_I", 50)]
    for j in range(8):
        start = 8.0 + 0.5 * j
        end = start + 0.5
        idx = 4 if j % 2 == 0 else 5
        filt = drop_filters[(j // 2) % len(drop_filters)]
        filters = [(kit.F(filt[0]), filt[1])] if filt else []
        kit.add_clip(script, "main", a[idx], start, end, material=mats[idx], flip_h=(j % 2 == 1),
                     x=0.05 if j % 2 == 0 else -0.05, rotation=2.2 if j % 2 == 0 else -2.2,
                     kf_scale=[(0, 1.18), (0.10, 1.05), (0.5, 1.10)], filters=filters,
                     transition=kit.T("叠化") if j == 7 else None,
                     transition_dur=0.3 * SEC if j == 7 else None)

    # closing 12.0-15.0
    kit.add_clip(script, "main", a[6], 12.0, 15.0, material=mats[6], kf_scale=[(0, 1.05), (3.0, 1.0)],
                 kf_alpha=[(0, 1.0), (2.5, 1.0), (3.0, 0.0)])
    _caption(script, "caption", "@komunitasmu", 12.3, 14.9, y=-0.32, x=0.0, size=8.0)

    script.save()
    return BuildResult(D_JJ_MOTOR, name or D_JJ_MOTOR.draft_name, Path(script.save_path).parent, a[0])


_register(D_JJ_MOTOR, _build_d_jj_motor)


# =====================================================================================
def list_patterns():
    return [(info.key, info) for info, _ in REGISTRY.values()]


def build_pattern(key: str, drafts_dir: Optional[Path] = None, name: Optional[str] = None) -> BuildResult:
    if key not in REGISTRY:
        raise KeyError(f"unknown pattern '{key}'. available: {', '.join(REGISTRY)}")
    _info, builder = REGISTRY[key]
    return builder(drafts_dir, name)
