"""Shared visual theme: colors, fonts, and layout constants.

Import these instead of hard-coding hex values in individual scenes so that
every animation in the repo shares one consistent look. Tweak here once and
every project updates.
"""

from __future__ import annotations

from manim import ManimColor

# --- Palette -----------------------------------------------------------------
# A calm dark theme. Swap these values to re-skin every animation at once.
BG = ManimColor("#0d1117")          # background (GitHub-dark-ish)
FG = ManimColor("#e6edf3")          # default foreground / text
MUTED = ManimColor("#8b949e")       # secondary text, axes, gridlines

# Accent ramp — use these for series/highlights in order.
ACCENT_1 = ManimColor("#58a6ff")    # blue
ACCENT_2 = ManimColor("#3fb950")    # green
ACCENT_3 = ManimColor("#f778ba")    # pink
ACCENT_4 = ManimColor("#d29922")    # amber
ACCENT_5 = ManimColor("#a371f7")    # purple

ACCENTS = [ACCENT_1, ACCENT_2, ACCENT_3, ACCENT_4, ACCENT_5]

# Semantic aliases
POSITIVE = ACCENT_2
NEGATIVE = ManimColor("#f85149")    # red
HIGHLIGHT = ACCENT_4


def accent(i: int) -> ManimColor:
    """Return an accent color by index, cycling through the ramp."""
    return ACCENTS[i % len(ACCENTS)]


# --- Typography --------------------------------------------------------------
FONT = "sans-serif"           # used by Text()
TITLE_SIZE = 48
BODY_SIZE = 32
LABEL_SIZE = 24

# --- Layout ------------------------------------------------------------------
TITLE_TO_EDGE = 0.6           # buffer for titles pinned to the top edge
