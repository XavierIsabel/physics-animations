"""Ep III.1 S6 - Can you just wait instead?

The second escape, and the cheapest. Stop measuring electrons as they arrive;
give each a bucket, let them pile up, and read once at the end. You still pay
the amplifier's toll, but you pay it once rather than continuously.

The two panels run against the SAME photon stream and the same clock, so the
difference between them is only the reading policy. The toll counters are the
evidence: the left one climbs the whole time, the right one sits at zero and
ticks over to one at the very end. And the two bars underneath show why that
matters -- signal grows with exposure, read noise does not move at all.

The bars are driven by the same exposure tracker that fills the wells, so they
cannot drift out of step with the picture above them.

Render:  uv run manim render projects/05_detectors/s6_accumulate.py S6Accumulate -pql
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

LEFT_X, RIGHT_X = -3.55, 3.55
WELL_Y = 1.30
WELL_W, WELL_H = 1.35, 2.00

BAR_Y0, BAR_H = -2.55, 1.85
SIG_X, RN_X = -1.05, 1.05          # bars sit centrally, between the two panels
READS_PER_UNIT = 9.0               # continuous readout tolls per unit exposure


class S6Accumulate(BaseScene):
    def construct(self):
        title = self.pin_title("Can You Just Wait Instead?")
        self.play(FadeIn(title), run_time=0.9)

        cap = self.caption("Same photons, two ways of reading them")
        cap.next_to(title, DOWN, buff=0.34)

        exposure = ValueTracker(0.0)

        wells = VGroup(P.well([LEFT_X, WELL_Y, 0], w=WELL_W, h=WELL_H),
                       P.well([RIGHT_X, WELL_Y, 0], w=WELL_W, h=WELL_H))
        heads = VGroup(
            self.annotation("read every instant", color=theme.NEGATIVE)
            .move_to([LEFT_X, WELL_Y + 1.55, 0]),
            self.annotation("read once, at the end", color=theme.ACCENT_2)
            .move_to([RIGHT_X, WELL_Y + 1.55, 0]),
        )

        # The left well never accumulates: it is emptied at every read.
        def left_fill():
            e = exposure.get_value()
            saw = (e * READS_PER_UNIT) % 1.0
            return P.well_fill([LEFT_X, WELL_Y, 0], saw * 0.16,
                               w=WELL_W, h=WELL_H, colour=theme.ACCENT_2)

        def right_fill():
            return P.well_fill([RIGHT_X, WELL_Y, 0],
                               exposure.get_value() * 0.92,
                               w=WELL_W, h=WELL_H, colour=theme.ACCENT_2)

        l_fill = always_redraw(left_fill)
        r_fill = always_redraw(right_fill)

        tolls = always_redraw(lambda: VGroup(
            self.annotation(
                f"read noise paid: {int(exposure.get_value() * READS_PER_UNIT)}×",
                color=theme.NEGATIVE).scale(0.92)
            .move_to([LEFT_X, WELL_Y - 1.62, 0]),
            self.annotation(
                "read noise paid: 0×" if exposure.get_value() < 0.985
                else "read noise paid: 1×",
                color=theme.ACCENT_2).scale(0.92)
            .move_to([RIGHT_X, WELL_Y - 1.62, 0]),
        ))

        self.play(FadeIn(cap), FadeIn(wells), FadeIn(heads), run_time=1.0)
        self.add(l_fill, r_fill, tolls)
        self.wait(2.2)
        self.play(exposure.animate.set_value(0.55), run_time=8.0,
                  rate_func=rate_functions.linear)
        self.wait(8.0)

        # ---- what that does to the arithmetic --------------------------------
        cap2 = self.caption("Doubling the exposure doubles only one of them")
        cap2.next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap2, shift=UP * 0.25),
                  run_time=0.8)
        cap = cap2

        axis = Line([SIG_X - 1.25, BAR_Y0, 0], [RN_X + 1.25, BAR_Y0, 0],
                    color=theme.MUTED, stroke_width=2)

        def bar(frac, x, colour):
            h = float(np.clip(frac, 0.0, 1.0)) * BAR_H
            if h <= 0.001:
                return VGroup()
            return Rectangle(width=0.95, height=h, stroke_width=0,
                             fill_color=colour, fill_opacity=0.85
                             ).move_to([x, BAR_Y0 + h / 2, 0])

        sig_bar = always_redraw(
            lambda: bar(exposure.get_value(), SIG_X, theme.ACCENT_2))
        rn_bar = always_redraw(lambda: bar(0.22, RN_X, theme.NEGATIVE))
        bar_tags = VGroup(
            self.annotation("signal", color=theme.ACCENT_2).scale(0.9)
            .move_to([SIG_X, BAR_Y0 - 0.38, 0]),
            self.annotation("read noise", color=theme.NEGATIVE).scale(0.9)
            .move_to([RN_X, BAR_Y0 - 0.38, 0]),
        )

        self.play(FadeIn(axis), FadeIn(bar_tags), run_time=0.7)
        self.add(sig_bar, rn_bar)
        self.wait(1.8)
        self.play(exposure.animate.set_value(1.0), run_time=6.5,
                  rate_func=rate_functions.linear)
        self.wait(9.0)

        # ---- a million of them side by side ----------------------------------
        cap3 = self.caption("A million of these, side by side")
        cap3.next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap3, shift=UP * 0.25),
                  run_time=0.8)
        cap = cap3

        rng = np.random.default_rng(17)
        grid = VGroup()
        for r in range(4):
            for c in range(11):
                x = -5.30 + c * 1.06
                y = 2.25 - r * 0.62
                grid.add(Rectangle(width=0.86, height=0.50, stroke_width=1.4,
                                   stroke_color=theme.MUTED,
                                   fill_color=theme.ACCENT_2,
                                   fill_opacity=float(rng.uniform(0.10, 0.75)))
                         .move_to([x, y, 0]))
        old = VGroup(wells, heads, l_fill, r_fill, tolls)
        self.play(FadeOut(old), run_time=0.7)
        for m in (l_fill, r_fill, tolls):
            m.clear_updaters()
        self.play(FadeIn(grid), run_time=1.2)
        self.wait(4.6)

        takeaway = self.conclusion("A longer stare beats a better amplifier")
        self.play(FadeIn(takeaway), run_time=0.9)
        self.wait(3.7)

        for m in (sig_bar, rn_bar):
            m.clear_updaters()
