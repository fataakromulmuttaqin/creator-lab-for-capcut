"""Paths and constants for the CapCut Creator template factory."""

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

_local = os.environ.get("LOCALAPPDATA", "")
DRAFTS_DIR = Path(
    os.environ.get("CAPCUT_DRAFTS", Path(_local) / "CapCut" / "User Data" / "Projects" / "com.lveditor.draft")
)

BANK_DIR = ROOT / "assets_bank"          # real footage / photos per theme (slot_01.mp4, slot_01.jpg, ...)
PLACEHOLDER_DIR = BANK_DIR / "_placeholders"  # generated placeholder images (cached)
DIST_DIR = ROOT / "dist"                  # exported bundles ready for Google Drive
TOOLS_DIR = ROOT / "tools"

WIDTH, HEIGHT, FPS = 1080, 1920, 30

# Fonts used by the factory (names come from pycapcut.metadata.FontType)
FONT_TITLE_SANS = "Anton"
FONT_TITLE_CONDENSED = "BebasNeue"
FONT_SERIF_ITALIC = "PlayfairDisplay_Italic"
FONT_SANS = "Montserrat"
FONT_SANS_BOLD = "Poppins_Bold"
FONT_SCRIPT = "KaushanScript"
FONT_HAND = "Freehand"
FONT_CJK_BOLD = "思源粗宋"
FONT_CJK_ROUND = "悠然体"
