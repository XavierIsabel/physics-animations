"""Shared visual theme: colors, fonts, and layout constants.

Import these instead of hard-coding hex values in individual scenes so that
every animation in the repo shares one consistent look. Tweak here once and
every project updates.
"""

from __future__ import annotations

from manim import ManimColor, VGroup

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
# ONE scale for the whole series. The rule that keeps it looking deliberate:
#
#   * All prose is sans (Text), set in FONT. Use Unicode for the odd symbol
#     (delta, eta, degrees, arrows) rather than dropping into LaTeX, so a
#     caption never changes typeface mid-sentence.
#   * A serif face appears ONLY inside mathematics (MathTex). Equations are
#     meant to look like a different kind of object from prose.
#   * Titles are Title Case; every other line is sentence case.
#   * No dashes anywhere in on-screen text: use a colon, a comma, or two
#     sentences. Dashes read as minus signs next to equations.
FONT = "sans-serif"           # used by Text()

TITLE_SIZE = 36               # scene title, pinned top
CONCLUSION_SIZE = 32          # the takeaway, pinned bottom
BODY_SIZE = 28                # supporting captions
LABEL_SIZE = 22               # annotations sitting on a drawing
MATH_SIZE = 34                # displayed equations
MATH_LABEL_SIZE = 30          # symbols labelling part of a drawing
MATH_DISPLAY_SIZE = 72        # the one hero equation a scene lands on

# --- Layout ------------------------------------------------------------------
TITLE_TO_EDGE = 0.5           # buffer for titles pinned to the top edge
CONCLUSION_TO_EDGE = 0.45     # buffer for takeaways pinned to the bottom edge


def depth_opacity(z, z_near=-3.0, z_far=3.0, lo=0.25, hi=1.0) -> float:
    """Linear depth cue: nearer (larger z) -> more opaque. Clamped to [lo, hi]."""
    t = (z - z_near) / (z_far - z_near)
    t = max(0.0, min(1.0, t))
    return lo + (hi - lo) * t


def glow(mobject, color=None, layers=4, width=8, base_opacity=0.35):
    """Wrap `mobject` in faint wider stroke copies behind it for a glow look."""
    color = color or mobject.get_color()
    group = VGroup()
    for i in range(layers, 0, -1):
        halo = mobject.copy().set_stroke(
            color=color, width=width * i, opacity=base_opacity / i
        ).set_fill(opacity=0)
        group.add(halo)
    group.add(mobject)
    return group
