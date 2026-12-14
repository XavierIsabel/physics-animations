"""Ep2 S4 — A dipole radiates nothing along its own axis, and "nothing" is literal.

The scene does not ask the viewer to accept sin^2. It shows the projection that
produces it: swing round toward the line the charge is shaking along and the
motion you SEE foreshortens as sin(theta), until end on the charge is not moving
across your view at all. The brightness bar is sin^2(theta) of that same angle,
so the picture and the number are one quantity.

The null has to be exact, because S7 spends it. Brewster is not "the reflection
gets weak", it is "there is nothing emitted that way", and drawing a small
residual lobe on axis here would quietly break that scene two steps later.

Geometry: theta is measured FROM THE DIPOLE AXIS, so theta = 90 deg is side on
(brightest) and theta = 0 is end on (dark). The pattern is the polar curve
r = sin^2(theta), which puts its lobes out sideways and its zeros along the
axis -- the opposite of what one gets by carelessly plotting cos^2.

Render:  uv run manim render projects/04_matter/s4_null.py S4Null -pql
"""

from __future__ import annotations

import numpy as np
from manim import (
    Circle, DashedVMobject, Dot, DoubleArrow, FadeIn, FadeOut, Line,
    ParametricFunction, Rectangle, VGroup, ValueTracker, always_redraw,
    rate_functions, DOWN, LEFT, RIGHT, UP,
)

from shared.scenes import BaseScene
from shared import theme

OMEGA = 3.0
# Low enough that the observer, which rides to the top of the dipole axis,
# clears the caption band. At y = -0.2 with R_OBS = 2.55 the marker ended up
# sitting in the middle of the caption text -- invisible to the auditor, which
# compares text against text and does not see a Dot.
CHARGE = np.array([-3.5, -0.55, 0.0])
AMP = 0.62                     # the charge's own oscillation amplitude
R_PAT = 2.0                    # radius of the sin^2 pattern at its widest
R_OBS = 2.35                   # where the observer rides
VIEW_C = np.array([3.3, 0.35, 0.0])
VIEW_R = 1.15
SEEN_SWING = 0.62 * VIEW_R     # the side-on swing as drawn inside the view ring


def obs_pos(theta):
    """Observer at angle theta FROM THE DIPOLE AXIS (which is vertical)."""
    return CHARGE + R_OBS * np.array([np.sin(theta), np.cos(theta), 0.0])


class S4Null(BaseScene):
    def construct(self):
        title = self.pin_title("Which Way Does a Wiggling Charge Not Radiate?")
        self.play(FadeIn(title), run_time=1.0)

        t = ValueTracker(0.0)
        th = ValueTracker(np.pi / 2)          # start side on

        def run(seconds, *extra, rate=rate_functions.linear):
            self.play(t.animate.set_value(t.get_value() + seconds), *extra,
                      run_time=seconds, rate_func=rate)

        def disp():
            return AMP * np.cos(OMEGA * t.get_value())

        axis = DashedVMobject(Line(CHARGE + np.array([0, -1.5, 0]),
                                   CHARGE + np.array([0, 1.5, 0]),
                                   color=theme.MUTED, stroke_width=2),
                              num_dashes=14)
        charge = always_redraw(lambda: Dot(
            CHARGE + np.array([0, disp(), 0]), radius=0.11,
            color=theme.ACCENT_1))
        shake = DoubleArrow(CHARGE + np.array([0, -AMP, 0]),
                            CHARGE + np.array([0, AMP, 0]), buff=0,
                            color=theme.ACCENT_1, stroke_width=3,
                            max_tip_length_to_length_ratio=0.18,
                            tip_length=0.16).set_opacity(0.45)

        pattern = ParametricFunction(
            lambda a: CHARGE + R_PAT * np.sin(a) ** 2 * np.array(
                [np.sin(a), np.cos(a), 0.0]),
            t_range=[0, 2 * np.pi, 0.01], color=theme.ACCENT_2,
            stroke_width=3, stroke_opacity=0.55)

        observer = always_redraw(lambda: Dot(obs_pos(th.get_value()),
                                             radius=0.1, color=theme.HIGHLIGHT))
        sight = always_redraw(lambda: DashedVMobject(Line(
            CHARGE, obs_pos(th.get_value()), color=theme.HIGHLIGHT,
            stroke_width=2, stroke_opacity=0.6), num_dashes=16))

        # ---- what the observer actually sees --------------------------------
        # The apparent motion is the part of the oscillation ACROSS the line of
        # sight, i.e. amplitude * sin(theta). At theta = 0 that is zero: the
        # charge is moving straight toward and away from the eye, and there is
        # nothing to see. This is the projection sin^2 comes from, so it is
        # drawn rather than asserted.
        view_ring = Circle(radius=VIEW_R, color=theme.MUTED, stroke_width=2,
                           stroke_opacity=0.4).move_to(VIEW_C)
        seen = always_redraw(lambda: Dot(
            VIEW_C + np.array(
                [0, disp() / AMP * SEEN_SWING * np.sin(th.get_value()), 0]),
            radius=0.11, color=theme.ACCENT_1))
        seen_track = always_redraw(lambda: Line(
            VIEW_C + np.array([0, -SEEN_SWING * np.sin(th.get_value()), 0]),
            VIEW_C + np.array([0, SEEN_SWING * np.sin(th.get_value()), 0]),
            color=theme.ACCENT_1, stroke_width=3, stroke_opacity=0.45))
        view_lab = self.annotation("what the observer sees", color=theme.MUTED)
        view_lab.move_to(VIEW_C + np.array([0, VIEW_R + 0.42, 0]))

        # ---- brightness ------------------------------------------------------
        BAR_W, BAR_Y = 3.0, -2.35
        bar_bg = Rectangle(width=BAR_W, height=0.3, stroke_color=theme.MUTED,
                           stroke_width=2, stroke_opacity=0.5)
        bar_bg.move_to([VIEW_C[0], BAR_Y, 0])
        bar = always_redraw(lambda: Rectangle(
            width=max(1e-3, BAR_W * np.sin(th.get_value()) ** 2), height=0.3,
            stroke_width=0, fill_color=theme.ACCENT_2, fill_opacity=0.85
        ).align_to(bar_bg, LEFT).set_y(BAR_Y))
        bar_lab = always_redraw(lambda: self.annotation(
            f"brightness {np.sin(th.get_value()) ** 2:.2f}",
            color=theme.ACCENT_2).move_to([VIEW_C[0], BAR_Y - 0.5, 0]))

        # ---- Beat 1: side on -------------------------------------------------
        cap = self.caption(
            "Side on, you see it move, and it is bright"
        ).next_to(title, DOWN, buff=0.34)
        self.play(FadeIn(cap), FadeIn(axis), FadeIn(shake), run_time=1.0)
        self.add(charge)
        self.play(FadeIn(charge), FadeIn(pattern), run_time=1.0)
        self.add(observer, sight, seen, seen_track, bar, bar_lab)
        self.play(FadeIn(observer), FadeIn(sight), FadeIn(view_ring),
                  FadeIn(view_lab), FadeIn(bar_bg), run_time=1.0)
        run(9.0)

        # ---- Beat 2: swing toward the axis and watch it foreshorten ----------
        cap2 = self.caption(
            "Swing toward the line it shakes along"
        ).next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap2, shift=UP * 0.25),
                  run_time=0.9)
        cap = cap2
        # Scene time keeps running through the swing, so the charge never stops
        # oscillating: it is the VIEW that changes, not the motion.
        self.play(th.animate.set_value(np.radians(38)),
                  t.animate.set_value(t.get_value() + 7.0),
                  run_time=7.0, rate_func=rate_functions.linear)
        run(5.0)

        # ---- Beat 3: end on, and it is exactly nothing -----------------------
        cap3 = self.caption(
            "End on, it is not moving across your view at all"
        ).next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap3, shift=UP * 0.25),
                  run_time=0.9)
        cap = cap3
        # Lands on exactly 0, not near it: the null is exact and S7 spends it.
        self.play(th.animate.set_value(0.0),
                  t.animate.set_value(t.get_value() + 5.0),
                  run_time=5.0, rate_func=rate_functions.ease_in_out_sine)
        run(9.0)

        takeaway = self.conclusion("A dipole radiates nothing along its own axis")
        self.play(FadeIn(takeaway), run_time=0.9)
        run(6.6)

        # Back out to the equator, so the null reads as a property of direction
        # rather than as the animation having simply ended.
        self.play(th.animate.set_value(np.pi / 2),
                  t.animate.set_value(t.get_value() + 4.4),
                  run_time=4.4, rate_func=rate_functions.ease_in_out_sine)
        run(2.2)
