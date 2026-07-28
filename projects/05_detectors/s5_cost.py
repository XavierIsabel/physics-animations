"""Ep III.1 S5 - What does multiplication cost?

The catch on the first escape. Every collision in the cascade is a coin flip, so
identical single photons come out as wildly different totals: the gain amplified
the signal and added a randomness that was not there before.

The five totals are SIMULATED, not chosen. `cascade(4, 10, n=5, seed=1234)`
returns 1.45e6, 0.59e6, 2.28e6, 1.79e6 and 0.67e6 against a mean of 4^10, which
is a four-fold spread between smallest and largest. The scene does not have to
exaggerate anything, and hand-picking the numbers would have made it assert its
own conclusion. The histogram behind them is 2,000 more of the same simulation,
and its width agrees with the closed-form excess noise factor to 5% (see
tests/test_detect.py).

The second half is the fork the fuzz forces: below breakdown the output is still
proportional and still fuzzy; above it every pulse is identical, amplitude
information is gone, and the price is a stretch of blindness.

Render:  uv run manim render projects/05_detectors/s5_cost.py S5Cost -pql
"""

from __future__ import annotations

import pathlib
import sys

import numpy as np
from manim import (
    DOWN, UP,
    DashedLine, Dot, FadeIn, FadeOut, Line, Rectangle, RoundedRectangle,
    VGroup, rate_functions,
)

from shared import theme
from shared.detect import cascade, excess_noise_factor
from shared.scenes import BaseScene

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _parts as P                                                # noqa: E402

DELTA, STAGES = 4, 10
MEAN = float(DELTA ** STAGES)
FIVE = cascade(DELTA, STAGES, n=5, seed=1234)
MANY = cascade(DELTA, STAGES, n=2000, seed=99)
F_CLOSED = excess_noise_factor(DELTA, STAGES)

BAR_X = np.linspace(-5.30, -1.30, 5)
BAR_Y0, BAR_UNIT = -0.55, 1.05        # baseline, and screen units per mean
BAR_W = 0.62

HX0, HW = 0.95, 5.30                  # histogram of the many runs
HY0, HMAX = -0.55, 2.30
HI, HHI = 0.0, 3.0                    # multiples of the mean on the axis
BINS = np.linspace(HI, HHI, 19)


class S5Cost(BaseScene):
    def construct(self):
        title = self.pin_title("What Does Multiplication Cost?")
        self.play(FadeIn(title), run_time=0.9)

        cap = self.caption("Every collision in the cascade is a coin flip")
        cap.next_to(title, DOWN, buff=0.34)

        mean_line = DashedLine([BAR_X[0] - 0.75, BAR_Y0 + BAR_UNIT, 0],
                               [BAR_X[-1] + 0.75, BAR_Y0 + BAR_UNIT, 0],
                               color=theme.MUTED, stroke_width=2,
                               dash_length=0.12)
        mean_lab = self.annotation("what you would expect", color=theme.MUTED)
        mean_lab.scale(0.85).move_to([-3.30, BAR_Y0 + BAR_UNIT + 0.36, 0])
        base = Line([BAR_X[0] - 0.75, BAR_Y0, 0], [BAR_X[-1] + 0.75, BAR_Y0, 0],
                    color=theme.MUTED, stroke_width=2)

        self.play(FadeIn(cap), FadeIn(base), FadeIn(mean_line),
                  FadeIn(mean_lab), run_time=1.0)
        self.wait(6.6)

        # ---- five identical photons, five different answers -----------------
        cap2 = self.caption("Same photon in, every time")
        cap2.next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap2, shift=UP * 0.25),
                  run_time=0.8)
        cap = cap2

        phase_a = VGroup()
        for x, g in zip(BAR_X, FIVE):
            ratio = g / MEAN
            photon = Dot([x, BAR_Y0 + 2.70, 0], radius=0.07,
                         color=theme.HIGHLIGHT)
            self.play(FadeIn(photon), run_time=0.22)
            h = ratio * BAR_UNIT
            bar = Rectangle(width=BAR_W, height=h, stroke_width=0,
                            fill_color=theme.ACCENT_2, fill_opacity=0.85
                            ).move_to([x, BAR_Y0 + h / 2, 0])
            lab = self.annotation(f"{ratio:.2f}×", color=theme.ACCENT_2)
            lab.scale(0.85).move_to([x, BAR_Y0 - 0.36, 0])
            phase_a.add(bar, lab)
            self.play(FadeOut(photon), FadeIn(bar), FadeIn(lab), run_time=0.5)
            self.wait(1.35)
        self.wait(2.4)

        # ---- and it is a distribution, not five accidents -------------------
        cap3 = self.caption("Gain is never free")
        cap3.next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap3, shift=UP * 0.25),
                  run_time=0.8)
        cap = cap3

        counts, _ = np.histogram(MANY / MEAN, bins=BINS)
        norm = counts.max()
        hist = VGroup()
        for lo, hi, n in zip(BINS[:-1], BINS[1:], counts):
            if n == 0:
                continue
            h = n / norm * HMAX
            xc = HX0 + (lo + hi) / 2 / HHI * HW
            hist.add(Rectangle(width=HW / (len(BINS) - 1) * 0.86, height=h,
                               stroke_width=0, fill_color=theme.ACCENT_2,
                               fill_opacity=0.75
                               ).move_to([xc, HY0 + h / 2, 0]))
        haxis = Line([HX0, HY0, 0], [HX0 + HW, HY0, 0],
                     color=theme.MUTED, stroke_width=2)
        hticks = VGroup()
        for v in (0, 1, 2, 3):
            x = HX0 + v / HHI * HW
            hticks.add(self.annotation(f"{v}×", color=theme.MUTED).scale(0.8)
                       .move_to([x, HY0 - 0.36, 0]))
        hlab = self.annotation(
            f"2,000 identical photons\nexcess noise factor F = {F_CLOSED:.2f}",
            color=theme.MUTED).move_to([HX0 + HW / 2, HY0 + HMAX + 0.62, 0])

        self.play(FadeIn(haxis), FadeIn(hticks), run_time=0.6)
        self.play(FadeIn(hist), FadeIn(hlab), run_time=1.2)
        self.wait(6.0)

        # ---- the fork the fuzz forces ---------------------------------------
        cap4 = self.caption("Push it a little, or push it past breakdown")
        cap4.next_to(title, DOWN, buff=0.34)
        old = VGroup(base, mean_line, mean_lab, haxis, hticks, hist, hlab,
                     phase_a)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap4, shift=UP * 0.25),
                  FadeOut(old), run_time=1.0)
        cap = cap4

        apd = self._pulse_train(1.10, proportional=True)
        apd_lab = self.annotation("below breakdown: still proportional, still fuzzy",
                                  color=theme.ACCENT_2)
        apd_lab.scale(0.95).move_to([0, 2.14, 0])
        self.play(FadeIn(apd_lab), FadeIn(apd), run_time=1.0)
        self.wait(10.4)

        spad, dead = self._pulse_train(-0.75, proportional=False)
        spad_lab = self.annotation(
            "past breakdown: every pulse identical, and then a pause",
            color=theme.HIGHLIGHT)
        spad_lab.scale(0.95).move_to([0, 0.30, 0])
        self.play(FadeIn(spad_lab), FadeIn(spad), run_time=1.0)
        self.wait(8.4)
        self.play(FadeIn(dead), run_time=0.9)
        self.wait(8.6)

        takeaway = self.conclusion(
            "The cascade adds a randomness that was not there before")
        self.play(FadeIn(takeaway), run_time=0.9)
        self.wait(2.8)

    def _pulse_train(self, y, proportional):
        """A row of pulses. Proportional ones vary in height; Geiger ones do not."""
        rng = np.random.default_rng(7 if proportional else 8)
        base = Line([-6.10, y, 0], [6.10, y, 0],
                    color=theme.MUTED, stroke_width=2)
        g = VGroup(base)
        colour = theme.ACCENT_2 if proportional else theme.HIGHLIGHT
        xs = [-5.30, -3.85, -2.35, -0.60, 1.15, 2.30, 4.05, 5.35]
        heights = (rng.uniform(0.22, 0.78, len(xs)) if proportional
                   else np.full(len(xs), 0.72))
        for x, h in zip(xs, heights):
            g.add(Line([x, y, 0], [x, y + h, 0], color=colour, stroke_width=4))
        if proportional:
            return g
        # Geiger mode: a recovery window after each pulse, and anything that
        # arrives inside it is simply not recorded.
        dead = VGroup()
        for x in xs:
            dead.add(Rectangle(width=0.90, height=0.72, stroke_width=0,
                               fill_color=theme.NEGATIVE, fill_opacity=0.18
                               ).move_to([x + 0.50, y + 0.36, 0]))
        for x in (-3.55, 1.45, 4.35):
            dead.add(Dot([x, y - 0.52, 0], radius=0.065,
                         color=theme.HIGHLIGHT, fill_opacity=0.45))
        dead.add(self.annotation("photons arriving in the pause are lost",
                                 color=theme.NEGATIVE)
                 .scale(0.85).move_to([0, y - 1.05, 0]))
        return g, dead
