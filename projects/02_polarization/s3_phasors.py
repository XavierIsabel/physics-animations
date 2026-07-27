"""S3 — The field is two phasors (our choice of basis).

What we KNOW: the electric field is transverse (perpendicular to propagation).
From that we DECIDE to pick an (x, y) basis and represent the field by two
orthogonal phasor components Ex and Ey -- each an amplitude and a phase, shown
here as its own rotating dial. The dials literally drive the field vector: the
horizontal projection of each phasor IS that component of the field.

A *definite* relationship between the two phasors is a *definite, real*
polarization state. Circular light (|Ex| = |Ey|, 90 deg out of phase) is fully
determined -- P = 1 -- not statistical. It is only too fast to watch directly
(S1); the statistics come later, from drift (S5).

Render with (from the repo root):

    uv run manim render projects/02_polarization/s3_phasors.py S3Phasors -pql
"""

from __future__ import annotations

import numpy as np
from manim import (
    NumberPlane, Arrow, Circle, Line, Dot, DashedLine, Tex, MathTex, VGroup,
    Create, FadeIn, FadeOut, always_redraw, ValueTracker, rate_functions,
    RIGHT, UP, DOWN, LEFT,
)

from shared.scenes import BaseScene
from shared import theme


A = 1.55           # component amplitude, in plane units
DIAL_R = 0.85      # phasor dial radius


def dashed(start, end, color, opacity=0.5):
    """DashedLine that tolerates degenerate segments.

    Every one of these guides collapses to zero length once per cycle (a
    phasor crossing the real axis, a field component passing through zero),
    and DashedVMobject raises IndexError when asked to dash a zero-length
    line. Drop the segment instead -- there is nothing to draw anyway.
    """
    if float(np.linalg.norm(np.asarray(end) - np.asarray(start))) < 0.05:
        return VGroup()
    return DashedLine(start, end, color=color, stroke_width=1.5,
                      stroke_opacity=opacity, dash_length=0.06)


class S3Phasors(BaseScene):
    def construct(self):
        title = self.pin_title("How Do We Model Polarization?")
        self.play(FadeIn(title))

        plane = NumberPlane(
            x_range=[-2.1, 2.1], y_range=[-2.1, 2.1],
            background_line_style={"stroke_color": theme.MUTED, "stroke_opacity": 0.2},
        ).scale(0.78).shift(LEFT * 3.5 + DOWN * 0.25)
        xlab = MathTex("x", color=theme.FG, font_size=theme.MATH_LABEL_SIZE).next_to(plane.c2p(2.1, 0), RIGHT, buff=0.08)
        ylab = MathTex("y", color=theme.FG, font_size=theme.MATH_LABEL_SIZE).next_to(plane.c2p(0, 2.1), UP, buff=0.08)
        # Both captions are built up front and fitted with ONE shared factor,
        # so they end at the same size. Line breaks keep each inside its column
        # at full size; fitted independently, the longer one shrank and the two
        # no longer matched.
        setup = self.caption("E is transverse,\nso we choose x and y",
                             column=(0, 2), below=plane, buff=0.3)
        self.play(Create(plane), FadeIn(xlab), FadeIn(ylab))
        self.play(FadeIn(setup))

        # --- The two phasors, one dial each ----------------------------------
        wt = ValueTracker(0.0)            # the common optical phase, omega*t
        delta = ValueTracker(np.pi / 2)   # Ey lags Ex by this much -> circular

        def theta_x():
            return wt.get_value()

        def theta_y():
            return wt.get_value() - delta.get_value()

        def dial(center, angle_fn, color, name):
            """A rotating phasor; its horizontal projection is the field component."""
            ring = Circle(radius=DIAL_R, color=theme.MUTED,
                          stroke_width=1.5, stroke_opacity=0.4).move_to(center)
            axis = Line(center + LEFT * DIAL_R, center + RIGHT * DIAL_R,
                        color=theme.MUTED, stroke_width=1, stroke_opacity=0.3)
            arm = always_redraw(lambda: Arrow(
                center, center + DIAL_R * np.array([np.cos(angle_fn()),
                                                    np.sin(angle_fn()), 0]),
                buff=0, color=color, stroke_width=4,
                max_tip_length_to_length_ratio=0.25))
            # Drop a line from the phasor tip onto the real axis: that foot is
            # the instantaneous value of the component.
            drop = always_redraw(lambda: dashed(
                center + DIAL_R * np.array([np.cos(angle_fn()), np.sin(angle_fn()), 0]),
                center + RIGHT * (DIAL_R * np.cos(angle_fn())),
                color))
            foot = always_redraw(lambda: Dot(
                center + RIGHT * (DIAL_R * np.cos(angle_fn())),
                radius=0.055, color=color))
            lbl = MathTex(name, color=color, font_size=theme.MATH_LABEL_SIZE).next_to(
                ring, UP, buff=0.15)
            return VGroup(ring, axis, arm, drop, foot, lbl)

        # Side by side, not stacked. Ex and Ey are peers, and this puts their
        # two projection feet at the same height so they can be compared at a
        # glance -- which is the point, since together they drive the vector.
        # It also turns the right half into a horizontal band that balances
        # the square plane on the left, instead of a tall narrow stack.
        dial_x = dial(np.array([2.1, -0.25, 0]), theta_x, theme.ACCENT_1, "E_x")
        dial_y = dial(np.array([4.5, -0.25, 0]), theta_y, theme.ACCENT_2, "E_y")
        # Both captions share one row, so they read as a deliberate pair.
        dial_cap = self.caption(
            "Each component is a phasor:\nan amplitude and a phase",
            column=(1, 2)).set_y(setup.get_y())
        self.fit_columns([setup, dial_cap], [(0, 2), (1, 2)])
        self.play(FadeIn(dial_x), FadeIn(dial_y), run_time=2.03)
        self.play(FadeIn(dial_cap))
        self.wait(5.5)

        # --- The dials drive the field vector ---------------------------------
        def ex():
            return A * np.cos(theta_x())

        def ey():
            return A * np.cos(theta_y())

        vec = always_redraw(lambda: Arrow(
            plane.c2p(0, 0), plane.c2p(ex(), ey()), buff=0,
            color=theme.HIGHLIGHT, stroke_width=5,
            max_tip_length_to_length_ratio=0.22))
        arm_x = always_redraw(lambda: Line(
            plane.c2p(0, 0), plane.c2p(ex(), 0),
            color=theme.ACCENT_1, stroke_width=5))
        arm_y = always_redraw(lambda: Line(
            plane.c2p(0, 0), plane.c2p(0, ey()),
            color=theme.ACCENT_2, stroke_width=5))
        guide_x = always_redraw(lambda: dashed(
            plane.c2p(ex(), 0), plane.c2p(ex(), ey()), theme.MUTED, 0.45))
        guide_y = always_redraw(lambda: dashed(
            plane.c2p(0, ey()), plane.c2p(ex(), ey()), theme.MUTED, 0.45))

        self.add(arm_x, arm_y, guide_x, guide_y, vec)
        self.wait(6.6)

        # --- A definite relationship is a definite, real polarization ---------
        r = float(np.linalg.norm(plane.c2p(A, 0) - plane.c2p(0, 0)))
        circle = Circle(radius=r, color=theme.ACCENT_3,
                        stroke_width=3).move_to(plane.c2p(0, 0))
        self.play(Create(circle))

        self.play(wt.animate.set_value(4 * np.pi), run_time=12.15,
                  rate_func=rate_functions.linear)

        self.play(wt.animate.set_value(6 * np.pi), run_time=6.07,
                  rate_func=rate_functions.linear)
        self.wait(6.6)
