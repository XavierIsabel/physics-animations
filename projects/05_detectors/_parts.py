"""Recurring objects for Episode III.1, "Counting Photons".

Anything that appears in more than one scene lives here, because the episode's
argument depends on things being *identical* between appearances:

* The three glasses are the episode's recurring image, the way the driven charge
  was Episode II.1's. If the milk looked different in S13 from how it looked in
  S1, the callback would not land.
* The amplifier hiss in S4 has to be drawn at exactly the scale it had in S2.
  The whole point of S4 is that the hiss did not change and merely stopped
  mattering; redrawing it at a convenient size would assert that conclusion
  instead of demonstrating it.
* The noise plot is built once and reused by S10 and S11, so the crossover S11
  puts a number on is provably the same crossing S10 drew.

Fluorophore colours are not decorative. They were checked while planning (see
VISUAL-PLAN.md): quinine emits ~450 nm blue, riboflavin ~525 nm yellow-green,
and olive oil emits ~675 nm RED from chlorophylls and pheophytins -- not the
gold-green that a first guess suggests.
"""

from __future__ import annotations

import numpy as np
from manim import (
    Line, Polygon, Rectangle, RoundedRectangle, VGroup,
)

from shared import theme

# --- the three glasses ------------------------------------------------------
# name, fill colour, glow opacity, how far the glow spreads beyond the glass.
# Milk's glow is WIDE and weak: it is hard because it is diffuse, not merely
# because it is faint, and S12's etendue argument depends on that being visible
# from the first scene.
GLASSES = (
    ("tonic water", theme.ACCENT_1, 0.85, 0.10),
    ("olive oil", theme.NEGATIVE, 0.34, 0.14),
    ("milk", theme.ACCENT_2, 0.20, 0.55),
)
GLASS_W, GLASS_H = 1.10, 1.55


def glass(index, centre, brightness=1.0):
    """One tumbler with its fluorescence. `index` selects from GLASSES."""
    name, colour, opacity, spread = GLASSES[index]
    c = np.asarray(centre, dtype=float)
    g = VGroup()

    # the diffuse halo first, so the liquid sits on top of it
    if spread > 0 and brightness > 0:
        for i in range(4, 0, -1):
            g.add(RoundedRectangle(
                width=GLASS_W + spread * i * 0.9,
                height=GLASS_H * 0.72 + spread * i * 0.9,
                corner_radius=0.18, stroke_width=0,
                fill_color=colour,
                fill_opacity=opacity * brightness * 0.16 / i,
            ).move_to(c + [0, -0.16, 0]))

    g.add(RoundedRectangle(
        width=GLASS_W - 0.14, height=GLASS_H * 0.66, corner_radius=0.07,
        stroke_width=0, fill_color=colour,
        fill_opacity=opacity * brightness,
    ).move_to(c + [0, -0.24, 0]))

    # the tumbler outline, drawn last so it stays crisp over the glow
    g.add(Polygon(
        c + [-GLASS_W / 2, GLASS_H / 2, 0],
        c + [-GLASS_W / 2 + 0.08, -GLASS_H / 2, 0],
        c + [GLASS_W / 2 - 0.08, -GLASS_H / 2, 0],
        c + [GLASS_W / 2, GLASS_H / 2, 0],
        stroke_color=theme.MUTED, stroke_width=2.5, fill_opacity=0.0,
    ))
    return g


def glass_row(centre, gap=2.25, brightness=(1.0, 1.0, 1.0), scale=1.0):
    """All three, in their fixed order: bright, faint, buried in scatter.

    `gap` is measured in final screen units, so scaling the glasses up does not
    also spread them apart.
    """
    c = np.asarray(centre, dtype=float)
    g = VGroup()
    for i in range(3):
        one = glass(i, [0, 0, 0], brightness[i]).scale(scale)
        one.move_to(c + [(i - 1) * gap, 0, 0])
        g.add(one)
    return g


def uv_lamp(centre, width=5.2, reach=1.6):
    """The lamp above the row, plus its cone. Violet, because it is UV.

    `reach` is how far below the lamp the cone extends; it should stop on the
    glasses rather than short of them, or the light appears not to arrive.
    """
    c = np.asarray(centre, dtype=float)
    body = Rectangle(width=width * 0.42, height=0.22, stroke_width=2,
                     stroke_color=theme.MUTED, fill_color=theme.ACCENT_5,
                     fill_opacity=0.35).move_to(c)
    cone = Polygon(
        c + [-width * 0.21, -0.11, 0], c + [width * 0.21, -0.11, 0],
        c + [width * 0.5, -reach, 0], c + [-width * 0.5, -reach, 0],
        stroke_width=0, fill_color=theme.ACCENT_5, fill_opacity=0.05,
    )
    return VGroup(cone, body)


# --- one electron against the amplifier --------------------------------------
# S2 stands a single electron beside the amplifier's hiss on a linear axis; S4
# picks the chart up exactly where S2 left it, so the hiss and the axis are
# shared rather than restated.
HISS_E = 3000.0              # amplifier noise, electrons rms
S2_AXIS_TOP = 3500.0         # electrons at the top of the axis when S2 ends


def electron_bar(count, axis_top, x, base_y, full_height, width, colour):
    """A bar for `count` electrons on a linear axis reading `axis_top` at full height."""
    h = float(np.clip(count / axis_top, 0.0, 1.0)) * full_height
    if h <= 0:
        return VGroup()
    return Rectangle(width=width, height=h, stroke_width=0, fill_color=colour,
                     fill_opacity=0.85).move_to([x, base_y + h / 2, 0])


# --- the amplifier's hiss ---------------------------------------------------
# ONE trace, generated once at module import, so every scene that shows it shows
# the same noise. S2 introduces it and S4 must reuse it unchanged.
HISS_RNG = np.random.default_rng(808)
HISS_N = 420
HISS_SAMPLES = HISS_RNG.normal(0.0, 1.0, HISS_N)


def hiss_trace(left, right, y, amplitude, colour=None, width=1.8):
    """The amplifier baseline, `amplitude` units tall for one standard deviation.

    `amplitude` is the ONLY thing a caller may vary, and it must be derived from
    the same electrons-per-unit scale each time. That is what makes "the hiss
    has not changed, it has stopped mattering" a demonstration in S4 rather than
    a claim.
    """
    xs = np.linspace(left, right, HISS_N)
    pts = [np.array([x, y + amplitude * s, 0.0])
           for x, s in zip(xs, HISS_SAMPLES)]
    trace = VGroup()
    for a, b in zip(pts[:-1], pts[1:]):
        trace.add(Line(a, b, color=colour or theme.MUTED, stroke_width=width))
    return trace


# --- detector innards -------------------------------------------------------
def detector_icon(kind, centre, colour=None):
    """Distinguishable innards per detector family.

    A relabelled empty box is not a detector swap: without contents the viewer
    has no reason to believe anything was swapped, and the scene ends up
    captioning its conclusion. Used by S9's swap.
    """
    colour = colour or theme.ACCENT_5
    c = np.asarray(centre, dtype=float)
    g = VGroup()
    if kind == "photomultiplier":
        for i in range(5):                      # a dynode chain
            y = 0.62 - i * 0.31
            x = -0.26 if i % 2 == 0 else 0.26
            g.add(Line(c + [x - 0.16, y - 0.05, 0], c + [x + 0.16, y + 0.05, 0],
                       color=colour, stroke_width=3.5))
    elif kind == "camera":
        for i in range(3):                      # a pixel array
            for j in range(3):
                g.add(Rectangle(width=0.24, height=0.24, stroke_width=2,
                                stroke_color=colour, fill_opacity=0.0)
                      .move_to(c + [(j - 1) * 0.29, 0.34 - i * 0.29, 0]))
    else:
        g.add(Polygon(c + [-0.26, 0.30, 0], c + [-0.26, -0.30, 0],
                      c + [0.22, 0.0, 0], stroke_width=2.5,
                      color=colour, fill_opacity=0.0))
        g.add(Line(c + [0.22, 0.34, 0], c + [0.22, -0.34, 0],
                   color=colour, stroke_width=3.5))
    return g


def detector_body(centre, w=1.15, h=1.80):
    return RoundedRectangle(width=w, height=h, corner_radius=0.12,
                            stroke_color=theme.MUTED, stroke_width=2.5,
                            fill_color=theme.MUTED, fill_opacity=0.05
                            ).move_to(centre)


# --- the noise plot (S10 and S11) -------------------------------------------
# Built once here so S11's numbered crossover is provably the same crossing S10
# drew. If these two scenes disagreed by even a little, the reversal S11 is
# built on would be arguing against a different picture from the one the viewer
# was just shown.
SIGMA_R = 1.5                      # read noise, electrons rms (S7, S10, S11)
NP_X0, NP_W = -4.30, 8.85          # left edge and width of the plot area
NP_Y0, NP_H = -2.45, 4.30          # baseline and height
NP_LOGN = (-1.0, 5.0)              # decades of detected signal, log10 electrons
NP_LOGV = (-0.7, 2.6)              # decades of noise, log10 electrons


def np_x(n):
    """Screen x for `n` detected electrons (log axis)."""
    lo, hi = NP_LOGN
    return NP_X0 + (np.log10(np.asarray(n, float)) - lo) / (hi - lo) * NP_W


def np_y(v):
    """Screen y for a noise of `v` electrons (log axis)."""
    lo, hi = NP_LOGV
    return NP_Y0 + (np.log10(np.asarray(v, float)) - lo) / (hi - lo) * NP_H


def _polyline(xs, ys, colour, width=3.5, opacity=1.0, dashed=False):
    g = VGroup()
    for x0, y0, x1, y1 in zip(xs[:-1], ys[:-1], xs[1:], ys[1:]):
        g.add(Line([x0, y0, 0], [x1, y1, 0], color=colour, stroke_width=width,
                   stroke_opacity=opacity))
    return g


def noise_axes():
    """Axes and frame for the noise plot. Labels are the caller's job."""
    return VGroup(
        Line([NP_X0, NP_Y0, 0], [NP_X0 + NP_W, NP_Y0, 0],
             color=theme.MUTED, stroke_width=2),
        Line([NP_X0, NP_Y0, 0], [NP_X0, NP_Y0 + NP_H, 0],
             color=theme.MUTED, stroke_width=2),
    )


def noise_curves(sigma_r=SIGMA_R, F=1.0):
    """(read, shot, total) drawn on the shared axes.

    read  = sigma_r, flat: the same whether one photon arrives or a million.
    shot  = sqrt(F N), slope one half on a log-log plot.
    total = sqrt(F N + sigma_r^2), which is what you actually measure, and
            which hugs each of the other two in its own regime.
    """
    ns = np.geomspace(10.0 ** NP_LOGN[0], 10.0 ** NP_LOGN[1], 220)
    xs = np_x(ns)
    read = _polyline(xs, np_y(np.full_like(ns, sigma_r)), theme.NEGATIVE)
    shot = _polyline(xs, np_y(np.sqrt(F * ns)), theme.HIGHLIGHT)
    total = _polyline(xs, np_y(np.sqrt(F * ns + sigma_r ** 2)), theme.FG,
                      width=4.5)
    return read, shot, total


# --- buckets (S6, S7) -------------------------------------------------------
def well(centre, w=0.62, h=1.15):
    """One pixel well, drawn open at the top so "it fills" reads correctly."""
    c = np.asarray(centre, dtype=float)
    return VGroup(
        Line(c + [-w / 2, h / 2, 0], c + [-w / 2, -h / 2, 0],
             color=theme.MUTED, stroke_width=2.5),
        Line(c + [-w / 2, -h / 2, 0], c + [w / 2, -h / 2, 0],
             color=theme.MUTED, stroke_width=2.5),
        Line(c + [w / 2, -h / 2, 0], c + [w / 2, h / 2, 0],
             color=theme.MUTED, stroke_width=2.5),
    )


def well_fill(centre, level, w=0.62, h=1.15, colour=None):
    """`level` in [0, 1] of the well's depth. Above 1 it has overflowed."""
    c = np.asarray(centre, dtype=float)
    level = float(np.clip(level, 0.0, 1.0))
    if level <= 0:
        return VGroup()
    return Rectangle(width=w - 0.09, height=h * level, stroke_width=0,
                     fill_color=colour or theme.ACCENT_2, fill_opacity=0.8
                     ).move_to(c + [0, -h / 2 + h * level / 2, 0])
