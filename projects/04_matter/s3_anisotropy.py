"""Ep2 S3 — The charge does not move along the push, and that is the whole story.

The puzzle the scene opens on is real: if matter only shakes charges along E,
and shaken charges radiate, the light coming out should be polarized exactly
like the light going in. Nothing would ever change. So the scene starts in the
isotropic case and shows precisely that -- push and response parallel, in and
out identical -- and only then breaks it.

What breaks it is that a bound charge sits in a structure. Model it as two
independent springs:

    d_x = alpha_x E_x,   d_y = alpha_y E_y,   alpha_i = q^2 / k_i

For E at 45 degrees the response angle is arctan(alpha_y / alpha_x), which is
45 degrees only when the two are equal. At alpha_y/alpha_x = 0.4 it is 21.80
degrees, so push and response differ by 23.2 degrees and the outgoing
polarization is visibly not the incoming one.

The equipotential ellipse is drawn consistently with that, which is easy to get
backwards: a SOFT axis means small k, hence large alpha and a LONG equipotential.
Semi-axes go as 1/sqrt(k), so the axis ratio drawn is sqrt(alpha_x/alpha_y).
Drawing the well elongated along the stiff axis would silently invert the
scene's claim.

This is Episode 2's load-bearing scene: S6, S7, S8 and S9 are all consequences.
Deliberately no susceptibility tensor on screen. That is the bookkeeping for
this picture and it belongs in S12 if anywhere.

Render:  uv run manim render projects/04_matter/s3_anisotropy.py S3Anisotropy -pql
"""

from __future__ import annotations

import numpy as np
from manim import (
    Angle, Arrow, Circle, DashedVMobject, Dot, Ellipse, FadeIn, FadeOut, Line,
    ValueTracker, VGroup, always_redraw, rate_functions,
    DOWN, LEFT, RIGHT, UP,
)

from shared.scenes import BaseScene
from shared import theme

E_ANGLE = np.radians(45.0)
ALPHA_X = 1.0
ALPHA_Y_END = 0.4                       # response lands at arctan(0.4) = 21.8 deg
WELL_C = np.array([-3.45, -0.15, 0.0])
OUT_C = np.array([3.35, -0.15, 0.0])
ARROW_LEN = 1.85
DISC_R = 1.5


def response_angle(ay):
    """Direction the charge actually moves, for a push at E_ANGLE."""
    return np.arctan2(ay * np.sin(E_ANGLE), ALPHA_X * np.cos(E_ANGLE))


class S3Anisotropy(BaseScene):
    def construct(self):
        title = self.pin_title(
            "If Matter Only Wiggles Charges, Why Does Polarization Change?")
        self.play(FadeIn(title), run_time=1.0)

        ay = ValueTracker(ALPHA_X)       # isotropic to begin with

        # ---- the binding, drawn as equipotentials ----------------------------
        def well():
            # Soft axis => small k => large alpha => LONG equipotential.
            ratio = np.sqrt(ALPHA_X / max(ay.get_value(), 1e-6))
            g = VGroup()
            for s in (0.55, 0.95, 1.35):
                g.add(Ellipse(width=2 * s * ratio, height=2 * s,
                              color=theme.ACCENT_5, stroke_width=2,
                              stroke_opacity=0.45).move_to(WELL_C))
            return g

        wells = always_redraw(well)
        nucleus = Dot(WELL_C, radius=0.09, color=theme.MUTED)

        push = Arrow(WELL_C, WELL_C + ARROW_LEN * np.array(
            [np.cos(E_ANGLE), np.sin(E_ANGLE), 0]), buff=0,
            color=theme.ACCENT_1, stroke_width=6,
            max_tip_length_to_length_ratio=0.22)
        # The two labels sit on OPPOSITE sides of their own arrows. In the
        # isotropic opening the arrows are exactly parallel, and anchoring both
        # to their tips put "push" and "response" on top of each other -- which
        # the composition auditor did not catch, because the response label
        # lives inside an always_redraw.
        def _perp(angle, sign):
            return 0.5 * np.array([np.cos(angle + sign * np.pi / 2),
                                   np.sin(angle + sign * np.pi / 2), 0])

        push_lab = self.annotation("push", color=theme.ACCENT_1)
        push_lab.move_to(push.get_end() + _perp(E_ANGLE, +1) + np.array([0, 0.1, 0]))

        def resp_arrow():
            a = response_angle(ay.get_value())
            return Arrow(WELL_C, WELL_C + ARROW_LEN * np.array(
                [np.cos(a), np.sin(a), 0]), buff=0,
                color=theme.HIGHLIGHT, stroke_width=6,
                max_tip_length_to_length_ratio=0.22)

        resp = always_redraw(resp_arrow)
        def _resp_lab():
            a = response_angle(ay.get_value())
            tip = WELL_C + ARROW_LEN * np.array([np.cos(a), np.sin(a), 0])
            return self.annotation("response", color=theme.HIGHLIGHT).move_to(
                tip + _perp(a, -1) + np.array([0.3, -0.08, 0]))

        resp_lab = always_redraw(_resp_lab)

        gap = always_redraw(lambda: self.annotation(
            f"{np.degrees(E_ANGLE - response_angle(ay.get_value())):.0f}° apart",
            color=theme.HIGHLIGHT).move_to(
                [WELL_C[0], WELL_C[1] - 2.05, 0]))

        # ---- what leaves: the outgoing polarization vs the incoming ----------
        disc = Circle(radius=DISC_R, color=theme.MUTED, stroke_width=2,
                      stroke_opacity=0.4).move_to(OUT_C)

        def line_at(angle, color, width, dashed=False):
            d = DISC_R * 0.92 * np.array([np.cos(angle), np.sin(angle), 0])
            ln = Line(OUT_C - d, OUT_C + d, color=color, stroke_width=width)
            return DashedVMobject(ln, num_dashes=16) if dashed else ln

        in_line = line_at(E_ANGLE, theme.ACCENT_1, 4, dashed=True)
        in_lab = self.annotation("in", color=theme.ACCENT_1)
        in_lab.move_to(OUT_C + np.array([-1.05, 1.25, 0]))
        out_line = always_redraw(
            lambda: line_at(response_angle(ay.get_value()), theme.HIGHLIGHT, 5))
        out_lab = self.annotation("out", color=theme.HIGHLIGHT)
        out_lab.move_to(OUT_C + np.array([1.35, -0.95, 0]))

        # ---- Beat 1: the puzzle, in the isotropic case -----------------------
        cap = self.caption(
            "Push a free charge and it moves along the push"
        ).next_to(title, DOWN, buff=0.34)
        self.play(FadeIn(cap), FadeIn(wells), FadeIn(nucleus), run_time=1.2)
        self.play(FadeIn(push), FadeIn(push_lab), run_time=0.9)
        self.add(resp, resp_lab, gap)
        self.play(FadeIn(resp), FadeIn(resp_lab), run_time=0.9)
        self.play(FadeIn(disc), FadeIn(in_line), FadeIn(in_lab), run_time=0.9)
        self.add(out_line)
        self.play(FadeIn(out_line), FadeIn(out_lab), run_time=0.8)
        self.wait(8.0)

        # ---- Beat 2: but a bound charge sits in a structure -------------------
        cap2 = self.caption(
            "But a bound charge gives more easily one way than another"
        ).next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap2, shift=UP * 0.25),
                  run_time=0.9)
        cap = cap2
        self.wait(5.0)

        # The whole demonstration: soften one axis and watch the response leave
        # the push behind. Nothing else on screen changes, so the swing cannot
        # be attributed to anything but the anisotropy.
        self.play(ay.animate.set_value(ALPHA_Y_END), run_time=6.5,
                  rate_func=rate_functions.ease_in_out_sine)
        self.wait(7.2)

        # ---- Beat 3: so the light that leaves is differently polarized -------
        cap3 = self.caption(
            "so it radiates along the way it moved"
        ).next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap3, shift=UP * 0.25),
                  run_time=0.9)
        cap = cap3

        angle_mark = always_redraw(lambda: Angle(
            Line(WELL_C, WELL_C + np.array(
                [np.cos(response_angle(ay.get_value())),
                 np.sin(response_angle(ay.get_value())), 0])),
            Line(WELL_C, WELL_C + np.array(
                [np.cos(E_ANGLE), np.sin(E_ANGLE), 0])),
            radius=0.95, color=theme.HIGHLIGHT, stroke_width=3))
        self.play(FadeIn(angle_mark), run_time=0.8)
        self.wait(8.2)

        # A wobble, to show the response tracks the structure and not the drive.
        self.play(ay.animate.set_value(0.75), run_time=2.4,
                  rate_func=rate_functions.ease_in_out_sine)
        self.play(ay.animate.set_value(ALPHA_Y_END), run_time=2.4,
                  rate_func=rate_functions.ease_in_out_sine)
        self.wait(3.2)

        takeaway = self.conclusion(
            "It radiates along the way it moved, not the way it was pushed")
        self.play(FadeIn(takeaway), run_time=0.9)
        self.wait(10.2)
