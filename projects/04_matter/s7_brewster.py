"""Ep2 S7 — Brewster, as the angle where the null points straight at you.

S6 left the in-page charges dimming as the geometry swings. This scene asks
whether they ever point EXACTLY at the reflected ray, and the answer is pure
geometry: they do, when the reflected and transmitted rays are at right angles
to each other, because the in-page charges are driven perpendicular to the
transmitted ray.

So the scene's job is to make two arrows become one arrow. Nothing cancels.
There was never anything emitted that way, which is why the reflected beam does
not merely dim but goes out.

Numbers, verified in tests/test_fresnel.py: theta_B = 56.31 deg, theta_t =
33.69 deg, and their sum is 90.0000. In vectors the transmitted ray is
(0.5547, -0.8321), the in-plane dipole axis is (0.8321, 0.5547), and so is the
reflected ray -- the same vector to 1e-12. r_p = 6.7e-17, r_s = -0.3846.

Sunglasses get one sentence of narration and no visual, per the series rule
that they are a corollary and not a framing device.

Render:  uv run manim render projects/04_matter/s7_brewster.py S7Brewster -pql
"""

from __future__ import annotations

import pathlib
import sys

import numpy as np
from manim import (
    Angle, Circle, FadeIn, FadeOut, Line, Rectangle, VGroup, ValueTracker,
    always_redraw, rate_functions, DOWN, LEFT, UP,
)

from shared.scenes import BaseScene
from shared import optics, theme

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _interface as IF                                          # noqa: E402

START = np.radians(32.0)
BREWSTER = optics.brewster_angle(IF.N1, IF.N2)
DISC_C = np.array([3.15, -1.35, 0.0])
DISC_R = 1.05


class S7Brewster(BaseScene):
    def construct(self):
        title = self.pin_title("Is There an Angle Where the Null Is Exact?")
        self.play(FadeIn(title), run_time=1.0)

        th = ValueTracker(START)

        surf = IF.surface()
        rays = always_redraw(lambda: IF.ray_group(th.get_value()))
        p_dip = always_redraw(lambda: IF.p_dipoles(th.get_value(), length=0.95))

        # The angle that has to close. It is measured between the two things
        # the scene claims become parallel, so it cannot flatter the argument.
        def gap_deg():
            tt = optics.snell_angle(th.get_value(), IF.N1, IF.N2)
            return 90.0 - np.degrees(th.get_value() + tt)

        gap = always_redraw(lambda: self.annotation(
            f"in-page axis vs reflected ray: {abs(gap_deg()):.0f}°",
            color=theme.NEGATIVE).move_to([2.55, 1.55, 0]))
        bright = always_redraw(lambda: self.annotation(
            f"sent that way: {IF.p_brightness(th.get_value()):.4f}",
            color=theme.HIGHLIGHT).move_to([2.55, 0.95, 0]))
        ang_lab = always_redraw(lambda: self.annotation(
            f"incidence {np.degrees(th.get_value()):.1f}°", color=theme.MUTED
        ).move_to([2.55, 0.35, 0]))

        cap = self.caption(
            "How far is the in-page axis from the reflected ray?"
        ).next_to(title, DOWN, buff=0.34)
        self.play(FadeIn(cap), FadeIn(surf), run_time=1.1)
        self.add(rays, p_dip, gap, bright, ang_lab)
        self.play(FadeIn(rays), FadeIn(p_dip), run_time=1.0)
        self.play(FadeIn(gap), FadeIn(bright), FadeIn(ang_lab), run_time=0.9)
        self.wait(7.6)

        # ---- close it -------------------------------------------------------
        cap2 = self.caption(
            "Swing until the reflected and transmitted rays are square"
        ).next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap2, shift=UP * 0.25),
                  run_time=0.9)
        cap = cap2
        # Lands on Brewster exactly, so the readout reads 0.0000 rather than
        # something small: the whole point is that this is a zero, not a dip.
        self.play(th.animate.set_value(BREWSTER), run_time=8.5,
                  rate_func=rate_functions.ease_in_out_sine)

        right_angle = always_redraw(lambda: Angle(
            Line(IF.HIT, IF.HIT + IF.directions(th.get_value())[2]),
            Line(IF.HIT, IF.HIT + IF.directions(th.get_value())[3]),
            radius=0.62, elbow=True, color=theme.HIGHLIGHT, stroke_width=3))
        self.add(right_angle)
        self.play(FadeIn(right_angle), run_time=0.8)
        self.wait(8.4)

        # ---- so the reflected beam is one polarization only ------------------
        cap3 = self.caption(
            "Nothing is emitted that way, so the reflection goes out"
        ).next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap3, shift=UP * 0.25),
                  run_time=0.9)
        cap = cap3

        ring = Circle(radius=DISC_R, color=theme.MUTED, stroke_width=2,
                      stroke_opacity=0.4).move_to(DISC_C)
        # Short on purpose: at 30 characters this label spanned 5.2 units and
        # its left end ran back over the drawn surface line.
        ring_lab = self.annotation("looking along it", color=theme.MUTED)
        ring_lab.move_to(DISC_C + np.array([0, DISC_R + 0.42, 0]))
        pol = Line(DISC_C + np.array([-DISC_R * 0.9, 0, 0]),
                   DISC_C + np.array([DISC_R * 0.9, 0, 0]),
                   color=theme.ACCENT_2, stroke_width=5)
        phi = ValueTracker(0.0)
        analyser = always_redraw(lambda: Line(
            DISC_C - DISC_R * np.array([np.cos(phi.get_value()),
                                        np.sin(phi.get_value()), 0]),
            DISC_C + DISC_R * np.array([np.cos(phi.get_value()),
                                        np.sin(phi.get_value()), 0]),
            color=theme.ACCENT_5, stroke_width=4))
        readout = always_redraw(lambda: self.annotation(
            f"through the filter: {np.cos(phi.get_value()) ** 2:.2f}",
            color=theme.HIGHLIGHT).move_to(
                DISC_C + np.array([0, -DISC_R - 0.5, 0])))

        # The incidence readout retires as the disc arrives: its line and the
        # disc's caption sat 0.02 units apart, too small a fraction for the
        # auditor's overlap threshold and plainly touching on screen. By this
        # point the angle has done its job and the numbers that matter are the
        # 0 degrees and the 0.0000 above.
        self.play(FadeOut(ang_lab), run_time=0.5)
        self.play(FadeIn(ring), FadeIn(ring_lab), FadeIn(pol), run_time=1.0)
        self.add(analyser, readout)
        self.play(FadeIn(analyser), run_time=0.7)
        self.play(phi.animate.set_value(np.pi), run_time=7.5,
                  rate_func=rate_functions.linear)
        self.wait(4.1)

        takeaway = self.conclusion(
            "Nothing cancelled: there was nothing emitted that way")
        self.play(FadeIn(takeaway), run_time=0.9)
        self.play(phi.animate.set_value(2 * np.pi), run_time=7.5,
                  rate_func=rate_functions.linear)
        self.wait(2.4)
