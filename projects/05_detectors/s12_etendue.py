"""Ep III.1 S12 - Then why does an old tube still win?

The inversion. Everything before this scene was about choosing a detector; this
is where the subject turns over and says the detector was rarely the interesting
variable.

The scene has to demonstrate two things that sound alike and are not:

1. **A bigger lens buys nothing** once it fills the spectrometer's acceptance.
   The lens visibly grows, and the ACCEPTED WEDGE does not move, because the
   acceptance belongs to the slit and the collimator rather than to the lens.
   The collected readout is pinned to the accepted solid angle, so it genuinely
   cannot change when the lens grows -- there is no way for this to look right
   while being wrong.
2. **Getting closer works.** The collector moves in, the intercepted cone
   visibly widens, and the readout quadruples for half the distance, which is
   `collected_fraction` doing the arithmetic rather than a number typed in.

Milk emits from its whole VOLUME in every direction, never as a point source.
That is the property that makes it etendue-hostile, and it was established in S1
so it could be spent here.

Render:  uv run manim render projects/05_detectors/s12_etendue.py S12Etendue -pql
"""

from __future__ import annotations

import pathlib
import sys

import numpy as np
from manim import (
    DOWN, UP,
    Ellipse, FadeIn, FadeOut, Line, Polygon, Rectangle, VGroup, ValueTracker,
    always_redraw, rate_functions,
)

from shared import theme
from shared.detect import collected_fraction
from shared.scenes import BaseScene

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _parts as P                                                # noqa: E402

SRC_X, SRC_Y = -4.95, 0.75
SLIT_X = 4.75
ACCEPT_AT_LENS = 0.95              # the acceptance, measured at the lens
# The lens starts exactly filling it, which is the premise of the argument.

# Real optical numbers behind the readout, in metres.
LENS_R_SMALL, LENS_R_BIG = 0.0050, 0.0120
DIST_FAR, DIST_NEAR = 0.100, 0.050


class S12Etendue(BaseScene):
    def construct(self):
        title = self.pin_title("Then Why Does an Old Tube Still Win?")
        self.play(FadeIn(title), run_time=0.9)

        cap = self.caption("Milk emits from its whole volume, in every direction")
        cap.next_to(title, DOWN, buff=0.34)

        milk = P.glass(2, [SRC_X, SRC_Y, 0]).scale(1.15)
        milk_lab = self.annotation("milk", color=theme.MUTED)
        milk_lab.scale(0.9).move_to([SRC_X, SRC_Y - 1.42, 0])

        # Emission in every direction, from all over the volume.
        rng = np.random.default_rng(63)
        rays = VGroup()
        for _ in range(64):
            a = rng.uniform(0, 2 * np.pi)
            r0 = rng.uniform(0.0, 0.42)
            o = np.array([SRC_X + rng.uniform(-0.28, 0.28),
                          SRC_Y + rng.uniform(-0.40, 0.40), 0.0])
            d = np.array([np.cos(a), np.sin(a), 0.0])
            rays.add(Line(o + d * r0, o + d * (r0 + rng.uniform(0.45, 0.92)),
                          color=theme.ACCENT_2, stroke_width=1.6,
                          stroke_opacity=0.40))

        self.play(FadeIn(cap), FadeIn(milk), FadeIn(milk_lab), run_time=0.9)
        self.play(FadeIn(rays), run_time=1.2)
        self.wait(11.0)

        # ---- the spectrometer's acceptance ----------------------------------
        cap2 = self.caption("The slit accepts one cone, and only that cone")
        cap2.next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap2, shift=UP * 0.25),
                  run_time=0.8)
        cap = cap2

        slit = VGroup(
            Rectangle(width=0.22, height=1.35, stroke_width=0,
                      fill_color=theme.MUTED, fill_opacity=0.75)
            .move_to([SLIT_X, SRC_Y + 1.30, 0]),
            Rectangle(width=0.22, height=1.35, stroke_width=0,
                      fill_color=theme.MUTED, fill_opacity=0.75)
            .move_to([SLIT_X, SRC_Y - 1.30, 0]),
        )
        slit_lab = self.annotation("slit", color=theme.MUTED)
        slit_lab.scale(0.9).move_to([SLIT_X, SRC_Y - 2.42, 0])

        lens_r = ValueTracker(0.95)
        dist = ValueTracker(1.0)       # 1.0 = far, 0.5 = half the distance

        def lens_x():
            return SRC_X + 3.05 * dist.get_value()

        lens = always_redraw(lambda: Ellipse(
            width=0.34, height=2.0 * lens_r.get_value(),
            stroke_color=theme.ACCENT_1, stroke_width=3,
            fill_color=theme.ACCENT_1, fill_opacity=0.10,
        ).move_to([lens_x(), SRC_Y, 0]))

        # What the sample sends INTO the lens: widens as the lens grows or the
        # working distance shrinks. This is the only thing the collector controls.
        intercept = always_redraw(lambda: Polygon(
            [SRC_X + 0.30, SRC_Y, 0],
            [lens_x(), SRC_Y + lens_r.get_value(), 0],
            [lens_x(), SRC_Y - lens_r.get_value(), 0],
            stroke_width=0, fill_color=theme.ACCENT_2, fill_opacity=0.20,
        ))

        # What the SLIT will take, drawn from the lens to the slit so the light
        # path is continuous. Its half-height AT THE LENS is fixed at
        # ACCEPT_AT_LENS: that is the acceptance, and it belongs to the slit and
        # the collimator, so growing the lens cannot widen it.
        accepted = always_redraw(lambda: Polygon(
            [lens_x(), SRC_Y + ACCEPT_AT_LENS, 0],
            [SLIT_X, SRC_Y + 0.62, 0],
            [SLIT_X, SRC_Y - 0.62, 0],
            [lens_x(), SRC_Y - ACCEPT_AT_LENS, 0],
            stroke_width=0, fill_color=theme.HIGHLIGHT, fill_opacity=0.16,
        ))

        # Anything the lens gathers beyond the acceptance is collected and then
        # thrown away, which is the whole point and has to be visible.
        def wasted_now():
            extra = lens_r.get_value() - ACCEPT_AT_LENS
            if extra <= 0.02:
                return VGroup()
            g = VGroup()
            for sgn in (+1, -1):
                g.add(Polygon(
                    [lens_x(), SRC_Y + sgn * ACCEPT_AT_LENS, 0],
                    [lens_x(), SRC_Y + sgn * lens_r.get_value(), 0],
                    [SLIT_X - 0.15, SRC_Y + sgn * 0.62, 0],
                    stroke_width=0, fill_color=theme.NEGATIVE,
                    fill_opacity=0.22))
            return g

        wasted = always_redraw(wasted_now)

        acc_lab = self.annotation("what the slit will accept",
                                  color=theme.HIGHLIGHT)
        acc_lab.scale(0.88).move_to([SLIT_X - 2.30, SRC_Y - 1.08, 0])

        self.play(FadeIn(slit), FadeIn(slit_lab), run_time=0.7)
        self.add(lens, intercept, accepted, wasted)
        self.play(FadeIn(acc_lab), run_time=0.9)
        self.wait(9.6)

        # ---- grow the lens: nothing happens ---------------------------------
        cap3 = self.caption("A bigger lens does not widen it")
        cap3.next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap3, shift=UP * 0.25),
                  run_time=0.8)
        cap = cap3

        collected = always_redraw(lambda: self.annotation(
            f"reaching the detector: {self._through(dist.get_value()):.2f} ×",
            color=theme.HIGHLIGHT).move_to([0.0, SRC_Y - 3.05, 0]))
        self.add(collected)
        self.wait(2.0)
        self.play(lens_r.animate.set_value(1.55), run_time=2.6,
                  rate_func=rate_functions.ease_in_out_sine)
        self.wait(12.4)

        # ---- get closer: it quadruples --------------------------------------
        cap4 = self.caption("Halve the working distance, and it quadruples")
        cap4.next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap4, shift=UP * 0.25),
                  run_time=0.8)
        cap = cap4
        self.play(lens_r.animate.set_value(ACCEPT_AT_LENS), run_time=1.0)
        self.play(dist.animate.set_value(0.5), run_time=2.6,
                  rate_func=rate_functions.ease_in_out_sine)
        self.wait(12.8)

        # ---- and the arithmetic that follows ---------------------------------
        cap5 = self.caption("Efficiency is capped. Collection is not")
        cap5.next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap5, shift=UP * 0.25),
                  run_time=0.8)
        cap = cap5

        self.wait(7.9)

        takeaway = self.conclusion(
            "You can move light around. You cannot concentrate it")
        self.play(FadeIn(takeaway), run_time=0.9)
        self.wait(3.4)

        for m in (lens, intercept, accepted, wasted, collected):
            m.clear_updaters()

    @staticmethod
    def _through(dist_frac):
        """Relative light reaching the detector, normalised to the far case.

        Pinned to the SAMPLE-side geometry only: the fraction of an isotropic
        emitter's output that the collector intercepts. The lens radius is
        deliberately absent, because past the acceptance it genuinely does not
        appear in the answer -- which is the claim the scene is making, and
        putting the radius in here would let the readout drift with the drawing.
        """
        far = collected_fraction(LENS_R_SMALL, DIST_FAR)
        here = collected_fraction(LENS_R_SMALL, DIST_FAR * dist_frac)
        return here / far
