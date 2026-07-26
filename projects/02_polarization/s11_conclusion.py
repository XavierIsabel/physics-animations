"""S11 — What we learned: a montage that converges on the correlation.

Each earlier scene gets one iconic beat replayed as a thumbnail on a ring:
the blurring wave (S1), the sweeping phasor (S3), the (a+b)^2 square (S4),
the drift cloud (S5), the morphing ellipse (S6), the rotating line (S7), the
sphere (S8) and the three coherence slices (S9). Then all eight collapse
inward into the one object they were always about: <E_i* E_j>.

Render with (from the repo root):

    uv run manim render projects/02_polarization/s11_conclusion.py S11Conclusion -pql
"""

from __future__ import annotations

import numpy as np
from manim import (
    Text, Tex, MathTex, VGroup, Circle, Ellipse, Rectangle, Line, Arrow, Dot,
    ParametricFunction, FadeIn, FadeOut, Write, Create,
    always_redraw, ValueTracker, rate_functions,
    DEGREES, DOWN, ORIGIN,
)

from shared.scenes import BaseScene
from shared import theme, optics


# A 4x2 grid, read left-to-right and top-to-bottom in scene order. A ring
# reads prettier but crowds: the diagonal cells sit close enough that each
# caption lands on top of its neighbour's icon.
COL_X = [-5.1, -1.7, 1.7, 5.1]
ROW_Y = [1.55, -1.35]
ICON_R = 0.62             # nominal icon half-size


def grid_pos(i):
    return np.array([COL_X[i % 4], ROW_Y[i // 4], 0])


# --- The eight thumbnails. Each returns (group, beat) where `beat` is a list
# --- of animations (possibly empty) replaying that scene's iconic moment.

def icon_wave(c):
    """S1: the wave that blurs — too fast to watch."""
    ph = ValueTracker(0.0)
    curve = always_redraw(lambda: ParametricFunction(
        lambda s: c + np.array([s, 0.30 * np.sin(9 * s - ph.get_value()), 0]),
        t_range=[-ICON_R, ICON_R, 0.02], color=theme.ACCENT_1, stroke_width=3))
    return VGroup(curve), [(ph, 14 * np.pi, rate_functions.ease_in_sine)]


def icon_phasor(c):
    """S3: the field vector sweeping a definite circle."""
    ang = ValueTracker(0.0)
    ring = Circle(radius=0.52, color=theme.ACCENT_3, stroke_width=2.5).move_to(c)
    vec = always_redraw(lambda: Arrow(
        c, c + 0.52 * np.array([np.cos(ang.get_value()),
                                np.sin(ang.get_value()), 0]),
        buff=0, color=theme.HIGHLIGHT, stroke_width=4,
        max_tip_length_to_length_ratio=0.28))
    return VGroup(ring, vec), [(ang, 4 * np.pi, rate_functions.smooth)]


def icon_square(c):
    """S4: the (a+b)^2 square, its cross-term area breathing."""
    t = ValueTracker(18 * DEGREES)
    A = 0.95

    def build():
        a, b = A * np.cos(t.get_value()), A * np.sin(t.get_value())
        # The square tiles up-and-right from its corner, so re-centre it on the
        # cell every frame -- its total side (a + b) changes as t sweeps.
        corner = c - np.array([(a + b) / 2, (a + b) / 2, 0])

        def tile(w, h, cx, cy, color, op):
            return Rectangle(width=max(w, 1e-3), height=max(h, 1e-3),
                             stroke_color=theme.BG, stroke_width=0.6,
                             fill_color=color, fill_opacity=op).move_to(
                corner + np.array([cx, cy, 0]))

        return VGroup(
            tile(a, a, a / 2, a / 2, theme.ACCENT_1, 0.6),
            tile(b, a, a + b / 2, a / 2, theme.HIGHLIGHT, 0.55),
            tile(a, b, a / 2, a + b / 2, theme.HIGHLIGHT, 0.55),
            tile(b, b, a + b / 2, a + b / 2, theme.ACCENT_2, 0.6))

    return VGroup(always_redraw(build)), [(t, 45 * DEGREES, rate_functions.smooth)]


def icon_cloud(c):
    """S5: the ellipse drifting into a depolarized cloud."""
    rng = np.random.default_rng(optics.SEED)
    a, b = 0.58, 0.24
    cloud = VGroup()
    for k in range(14):
        o = float(rng.uniform(0, np.pi))
        cloud.add(ParametricFunction(
            lambda th, o=o: c + np.array([
                a * np.cos(th) * np.cos(o) - b * np.sin(th) * np.sin(o),
                a * np.cos(th) * np.sin(o) + b * np.sin(th) * np.cos(o), 0]),
            t_range=[0, 2 * np.pi, 0.08],
            color=theme.ACCENT_1, stroke_width=1.6, stroke_opacity=0.45))
    return cloud, []


def icon_ellipse(c):
    """S6: phase sets the shape — line to circle and back."""
    d = ValueTracker(0.0)
    ell = always_redraw(lambda: ParametricFunction(
        lambda th: c + np.array([0.55 * np.cos(th),
                                 0.55 * np.cos(th - d.get_value()), 0]),
        t_range=[0, 2 * np.pi, 0.04], color=theme.ACCENT_2, stroke_width=3))
    return VGroup(ell), [(d, np.pi / 2, rate_functions.smooth)]


def icon_line(c):
    """S7: amplitude sets the angle — the line rotates."""
    ang = ValueTracker(0.0)
    ln = always_redraw(lambda: Line(
        c - 0.58 * np.array([np.cos(ang.get_value()), np.sin(ang.get_value()), 0]),
        c + 0.58 * np.array([np.cos(ang.get_value()), np.sin(ang.get_value()), 0]),
        color=theme.ACCENT_4, stroke_width=4))
    return VGroup(ln), [(ang, 0.62 * np.pi, rate_functions.smooth)]


def icon_sphere(c):
    """S8: one point on the Poincare sphere (flat stand-in)."""
    ang = ValueTracker(-0.4)
    outline = Circle(radius=0.58, color=theme.MUTED,
                     stroke_width=2, stroke_opacity=0.6).move_to(c)
    equator = Ellipse(width=1.16, height=0.42, color=theme.MUTED,
                      stroke_width=1.5, stroke_opacity=0.4).move_to(c)
    pt = always_redraw(lambda: Dot(
        c + np.array([0.58 * np.cos(ang.get_value()),
                      0.58 * np.sin(ang.get_value()), 0]) * 0.92,
        radius=0.07, color=theme.ACCENT_5))
    return VGroup(outline, equator, pt), [(ang, 1.5, rate_functions.smooth)]


def icon_slices(c):
    """S9: component, time, space — three faces of one correlation."""
    bars = VGroup()
    for k, col in enumerate([theme.ACCENT_1, theme.ACCENT_2, theme.ACCENT_3]):
        bars.add(Rectangle(width=0.3, height=0.95, stroke_width=0,
                           fill_color=col, fill_opacity=0.75)
                 .move_to(c + np.array([(k - 1) * 0.42, 0, 0])))
    return bars, []


ICONS = [
    (icon_wave,    "too fast to watch"),
    (icon_phasor,  "two phasors"),
    (icon_square,  "read out by energy"),
    (icon_cloud,   "drift → statistical"),
    (icon_ellipse, "phase → shape"),
    (icon_line,    "amplitude → angle"),
    (icon_sphere,  "one point, one state"),
    (icon_slices,  "component · time · space"),
]


class S11Conclusion(BaseScene):
    def construct(self):
        title = self.pin_title("what we learned")
        self.play(FadeIn(title))

        built = []
        for i, (builder, caption) in enumerate(ICONS):
            c = grid_pos(i)
            group, beats = builder(c)
            lab = Text(caption, font=theme.FONT, font_size=17,
                       color=theme.MUTED).move_to(c + DOWN * 0.95)
            self.play(FadeIn(group), FadeIn(lab), run_time=0.5)
            if beats:
                self.play(*[tr.animate(rate_func=rf).set_value(target)
                            for tr, target, rf in beats], run_time=1.8)
            else:
                self.wait(1.8)
            self.wait(0.4)
            built.append(VGroup(group, lab))

        self.wait(1.4)

        # --- It was one object all along --------------------------------------
        corr = MathTex(r"\langle E_i^{*}\,E_j\rangle", font_size=76,
                       color=theme.FG)
        # always_redraw children would fight the converge animation; freeze them.
        for g in built:
            g.clear_updaters()
        self.play(
            *[FadeOut(g, target_position=ORIGIN, scale=0.15) for g in built],
            Write(corr), run_time=2.2,
        )
        self.wait(1.0)

        punch = Tex(r"polarization is one face of the \emph{coherence of light}",
                    font_size=36, color=theme.HIGHLIGHT).next_to(corr, DOWN, buff=0.7)
        self.play(FadeIn(punch))
        self.wait(1.0)
        outro = Tex(r"from two phasors --- a whole picture of light",
                    font_size=30, color=theme.MUTED).next_to(punch, DOWN, buff=0.4)
        self.play(FadeIn(outro))
        self.wait(3.0)
