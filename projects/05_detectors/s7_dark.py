"""Ep III.1 S7 - What fills the bucket in the dark?

The catch on the second escape. Put the lid on and the buckets still fill:
electrons appear out of heat, land in the same well, and nothing about them says
they did not come from light.

Two design decisions carry the physics:

1. Dark electrons FALL red and land indistinguishable. The fill is one uniform
   colour, so once they are in the bucket the viewer genuinely cannot tell which
   is which -- which is the entire claim, and a two-tone fill would have
   contradicted it while looking more informative.
2. The crossing is computed, not drawn by eye. With read noise 1.5 e- rms and a
   dark rate of 2 e-/s/pixel, the read and dark contributions cross at
   t = sigma_r^2 / D = 1.12 s, which is where "cooling buys you very little
   below about a second" actually comes from. Both numbers are on screen so the
   claim is checkable rather than asserted.

Render:  uv run manim render projects/05_detectors/s7_dark.py S7Dark -pql
"""

from __future__ import annotations

import pathlib
import sys

import numpy as np
from manim import (
    DOWN, UP,
    Dot, FadeIn, FadeOut, Line, Rectangle, VGroup, ValueTracker,
    always_redraw, rate_functions,
)

from shared import theme
from shared.scenes import BaseScene

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _parts as P                                                # noqa: E402

SIGMA_R = 1.5          # electrons rms
DARK_RATE = 2.0        # electrons per second per pixel
T_CROSS = SIGMA_R ** 2 / DARK_RATE          # 1.125 s

WELL_X = (-5.55, -4.05, -2.55)
WELL_Y = 0.95
WELL_W, WELL_H = 1.15, 1.90

# log-time axis for the two noise contributions
PX0, PW = 0.75, 5.60
PY0, PH = -1.95, 2.85
T_LO, T_HI = 0.05, 30.0
N_MAX = 5.0            # electrons at the top of the plot


def x_of_t(t):
    return PX0 + (np.log10(t) - np.log10(T_LO)) / (np.log10(T_HI) - np.log10(T_LO)) * PW


def y_of_n(n):
    return PY0 + np.clip(n / N_MAX, 0, 1) * PH


class S7Dark(BaseScene):
    def construct(self):
        title = self.pin_title("What Fills the Bucket in the Dark?")
        self.play(FadeIn(title), run_time=0.9)

        cap = self.caption("Put the lid on, and they still fill")
        cap.next_to(title, DOWN, buff=0.34)

        wells = VGroup(*[P.well([x, WELL_Y, 0], w=WELL_W, h=WELL_H)
                         for x in WELL_X])
        lid = Rectangle(width=4.95, height=0.20, stroke_width=0,
                        fill_color=theme.MUTED, fill_opacity=0.55
                        ).move_to([-4.05, WELL_Y + WELL_H / 2 + 0.34, 0])

        heat = ValueTracker(0.0)
        fills = always_redraw(lambda: VGroup(*[
            P.well_fill([x, WELL_Y, 0], heat.get_value() * f,
                        w=WELL_W, h=WELL_H, colour=theme.ACCENT_2)
            for x, f in zip(WELL_X, (0.92, 1.0, 0.88))]))

        self.play(FadeIn(cap), FadeIn(wells), run_time=0.9)
        self.play(FadeIn(lid, shift=DOWN * 0.3), run_time=0.8)
        self.add(fills)

        # Red on the way in, indistinguishable once landed.
        rng = np.random.default_rng(23)
        for _ in range(7):
            drops = VGroup(*[
                Dot([x + rng.uniform(-0.3, 0.3), WELL_Y + 0.75, 0],
                    radius=0.055, color=theme.NEGATIVE)
                for x in WELL_X])
            self.play(FadeIn(drops), run_time=0.18)
            self.play(drops.animate.shift(DOWN * 1.1), run_time=0.42,
                      rate_func=rate_functions.ease_in_quad)
            self.remove(drops)
            self.play(heat.animate.set_value(heat.get_value() + 0.085),
                      run_time=0.22)
            self.wait(0.5)

        heat_lab = self.annotation("electrons from heat", color=theme.NEGATIVE)
        heat_lab.scale(0.9).move_to([-4.05, WELL_Y - 1.55, 0])
        self.play(FadeIn(heat_lab), run_time=0.6)
        self.wait(4.6)

        # ---- when does it start to matter? -----------------------------------
        cap2 = self.caption("Which of the two is winning depends on how long you stare")
        cap2.next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap2, shift=UP * 0.25),
                  run_time=0.8)
        cap = cap2

        axis = VGroup(
            Line([PX0, PY0, 0], [PX0 + PW, PY0, 0],
                 color=theme.MUTED, stroke_width=2),
            Line([PX0, PY0, 0], [PX0, PY0 + PH, 0],
                 color=theme.MUTED, stroke_width=2),
        )
        ticks = VGroup()
        for t, s in ((0.1, "0.1 s"), (1.0, "1 s"), (10.0, "10 s")):
            ticks.add(Line([x_of_t(t), PY0, 0], [x_of_t(t), PY0 - 0.14, 0],
                           color=theme.MUTED, stroke_width=2))
            ticks.add(self.annotation(s, color=theme.MUTED).scale(0.8)
                      .move_to([x_of_t(t), PY0 - 0.42, 0]))

        ts = np.geomspace(T_LO, T_HI, 160)
        read_line = VGroup(*[
            Line([x_of_t(a), y_of_n(SIGMA_R), 0], [x_of_t(b), y_of_n(SIGMA_R), 0],
                 color=theme.NEGATIVE, stroke_width=3.5)
            for a, b in zip(ts[:-1], ts[1:])])
        dark_line = VGroup(*[
            Line([x_of_t(a), y_of_n(np.sqrt(DARK_RATE * a)), 0],
                 [x_of_t(b), y_of_n(np.sqrt(DARK_RATE * b)), 0],
                 color=theme.ACCENT_5, stroke_width=3.5)
            for a, b in zip(ts[:-1], ts[1:])])

        read_lab = self.annotation(f"readout, {SIGMA_R} e⁻", color=theme.NEGATIVE)
        read_lab.scale(0.9).move_to([x_of_t(0.13), y_of_n(SIGMA_R) + 0.42, 0])
        dark_lab = self.annotation(f"heat, {DARK_RATE:.0f} e⁻ per second",
                                   color=theme.ACCENT_5)
        dark_lab.scale(0.9).move_to([x_of_t(9.0), y_of_n(np.sqrt(DARK_RATE * 9)) + 0.45, 0])

        self.play(FadeIn(axis), FadeIn(ticks), run_time=0.7)
        self.play(FadeIn(read_line), FadeIn(read_lab), run_time=0.9)
        self.play(FadeIn(dark_line), FadeIn(dark_lab), run_time=1.1)
        self.wait(3.4)

        cross = Dot([x_of_t(T_CROSS), y_of_n(SIGMA_R), 0], radius=0.09,
                    color=theme.HIGHLIGHT)
        cross_lab = self.annotation(f"they cross at {T_CROSS:.2f} s",
                                    color=theme.HIGHLIGHT)
        cross_lab.scale(0.9).move_to([x_of_t(T_CROSS) + 0.15, PY0 + PH - 0.25, 0])
        self.play(FadeIn(cross), FadeIn(cross_lab), run_time=0.8)
        self.wait(8.4)

        # ---- and the bucket has a rim ----------------------------------------
        cap3 = self.caption("And the bucket has a rim")
        cap3.next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap3, shift=UP * 0.25),
                  run_time=0.8)
        cap = cap3

        self.play(heat.animate.set_value(1.0), run_time=1.6,
                  rate_func=rate_functions.linear)
        spill = VGroup(
            Rectangle(width=0.55, height=0.34, stroke_width=0,
                      fill_color=theme.ACCENT_2, fill_opacity=0.7)
            .move_to([WELL_X[1] - 0.85, WELL_Y + WELL_H / 2 - 0.10, 0]),
            Rectangle(width=0.55, height=0.34, stroke_width=0,
                      fill_color=theme.ACCENT_2, fill_opacity=0.7)
            .move_to([WELL_X[1] + 0.85, WELL_Y + WELL_H / 2 - 0.10, 0]),
        )
        self.play(FadeIn(spill), run_time=0.9)
        self.wait(4.8)

        takeaway = self.conclusion(
            "Heat and light are indistinguishable once they are in the bucket")
        self.play(FadeIn(takeaway), run_time=0.9)
        self.wait(3.1)

        fills.clear_updaters()
