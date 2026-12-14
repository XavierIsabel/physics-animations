"""Ep III.1 S13 - How many photons does the sample owe you?

The constraint sitting underneath every other scene: the budget was fixed by the
sample before the instrument was switched on.

The demonstration is a RACE, not an assertion. Two identical glasses of milk are
lit at different lamp powers. The bright one bleaches fast and the dim one
bleaches slowly, and the running total of photons emitted converges to the SAME
number in both. "A brighter lamp does not buy you more photons, it spends them
faster" is then something the viewer has watched rather than been told.

Both curves come from one exponential decay of the surviving population,
N(t) = N0 exp(-k P t), whose time integral of emitted photons is N0 (1 - exp(-k P t))
and therefore tends to N0 for ANY power P. The convergence is arithmetic, not a
drawing decision.

The riboflavin physics was checked before it went on screen: photodegradation in
milk is driven by visible light at 415-455 nm, 52 to 67 percent of the total is
lost within three days of light-exposed refrigerated storage, and riboflavin is
the photosensitizer behind the off-flavour that opaque cartons exist to prevent.

Render:  uv run manim render projects/05_detectors/s13_budget.py S13Budget -pql
"""

from __future__ import annotations

import pathlib
import sys

import numpy as np
from manim import (
    DOWN, UP,
    Arrow, FadeIn, FadeOut, Line, Rectangle, VGroup, ValueTracker,
    always_redraw, rate_functions,
)

from shared import theme
from shared.scenes import BaseScene

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _parts as P                                                # noqa: E402

LEFT_X, RIGHT_X = -3.75, 3.75
GLASS_Y = 1.15
POWER = (1.0, 4.0)                 # dim lamp, bright lamp
K = 0.85                           # bleaching rate per unit power per unit time
T_END = 3.6

BAR_Y0, BAR_H = -1.35, 1.35        # "photons emitted so far" bars
BAR_W = 1.15


def survivors(t, power):
    """Fraction of molecules not yet bleached: first-order decay at rate K * power."""
    return float(np.exp(-K * power * t))


def emitted(t, power):
    """Cumulative photons emitted, as a fraction of the whole budget."""
    return 1.0 - survivors(t, power)


class S13Budget(BaseScene):
    def construct(self):
        title = self.pin_title("How Many Photons Does the Sample Owe You?")
        self.play(FadeIn(title), run_time=0.9)

        cap = self.caption("Riboflavin does not survive being looked at")
        cap.next_to(title, DOWN, buff=0.34)

        t = ValueTracker(0.0)

        glasses = always_redraw(lambda: VGroup(*[
            P.glass(2, [x, GLASS_Y, 0], brightness=survivors(t.get_value(), p))
            .scale(1.15)
            for x, p in ((LEFT_X, POWER[0]), (RIGHT_X, POWER[1]))]))

        lamps = VGroup(
            P.uv_lamp([LEFT_X, GLASS_Y + 2.05, 0], width=3.1, reach=2.55),
            P.uv_lamp([RIGHT_X, GLASS_Y + 2.05, 0], width=3.1, reach=2.55),
        )
        lamps[1].set_opacity(1.0)
        lamps[0].set_opacity(0.42)
        heads = VGroup(
            self.annotation("a dim lamp", color=theme.MUTED)
            .move_to([LEFT_X, GLASS_Y - 1.62, 0]),
            self.annotation("a lamp four times brighter", color=theme.MUTED)
            .move_to([RIGHT_X, GLASS_Y - 1.62, 0]),
        )

        self.play(FadeIn(cap), FadeIn(lamps), run_time=0.9)
        self.add(glasses)
        self.play(FadeIn(heads), run_time=0.7)
        self.wait(17.0)

        # ---- the race --------------------------------------------------------
        cap2 = self.caption("A brighter lamp does not buy more photons")
        cap2.next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap2, shift=UP * 0.25),
                  run_time=0.8)
        cap = cap2

        axis = Line([LEFT_X - 1.9, BAR_Y0, 0], [RIGHT_X + 1.9, BAR_Y0, 0],
                    color=theme.MUTED, stroke_width=2)
        ceiling = Line([LEFT_X - 1.9, BAR_Y0 + BAR_H, 0],
                       [RIGHT_X + 1.9, BAR_Y0 + BAR_H, 0],
                       color=theme.HIGHLIGHT, stroke_width=2,
                       stroke_opacity=0.55)
        ceil_lab = self.annotation("everything the sample will ever emit",
                                   color=theme.HIGHLIGHT)
        ceil_lab.scale(0.88).move_to([0, BAR_Y0 + BAR_H + 0.34, 0])

        bars = always_redraw(lambda: VGroup(*[
            Rectangle(width=BAR_W, height=max(emitted(t.get_value(), p) * BAR_H,
                                              0.001),
                      stroke_width=0, fill_color=theme.ACCENT_2,
                      fill_opacity=0.85)
            .move_to([x, BAR_Y0 + emitted(t.get_value(), p) * BAR_H / 2, 0])
            for x, p in ((LEFT_X, POWER[0]), (RIGHT_X, POWER[1]))]))
        totals = always_redraw(lambda: VGroup(*[
            self.annotation(f"{emitted(t.get_value(), p) * 100:.0f}% spent",
                            color=theme.ACCENT_2).scale(0.9)
            .move_to([x, BAR_Y0 - 0.40, 0])
            for x, p in ((LEFT_X, POWER[0]), (RIGHT_X, POWER[1]))]))

        self.play(FadeIn(axis), FadeIn(ceiling), FadeIn(ceil_lab), run_time=0.8)
        self.add(bars, totals)
        self.play(t.animate.set_value(T_END), run_time=9.0,
                  rate_func=rate_functions.linear)
        self.wait(12.0)

        # ---- and it is shared four ways --------------------------------------
        cap3 = self.caption("And one budget has to cover four things at once")
        cap3.next_to(title, DOWN, buff=0.34)
        old = VGroup(lamps, heads, axis, ceiling, ceil_lab)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap3, shift=UP * 0.25),
                  FadeOut(old), run_time=1.0)
        cap = cap3
        for m in (glasses, bars, totals):
            m.clear_updaters()
        self.play(FadeOut(glasses), FadeOut(bars), FadeOut(totals),
                  run_time=0.7)

        pot = Rectangle(width=3.10, height=1.55, stroke_color=theme.HIGHLIGHT,
                        stroke_width=3, fill_color=theme.HIGHLIGHT,
                        fill_opacity=0.16).move_to([0, -1.55, 0])
        pot_lab = self.annotation("one photon budget", color=theme.HIGHLIGHT)
        pot_lab.move_to([0, -2.62, 0])

        draws = ("more pixels", "more wavelengths",
                 "more time bins", "better signal to noise")
        straws = VGroup()
        labels = VGroup()
        for i, name in enumerate(draws):
            x = -5.05 + i * 3.35
            straws.add(Arrow([x, 1.55, 0], [x * 0.42, -0.85, 0], buff=0.05,
                             color=theme.ACCENT_2, stroke_width=3,
                             max_tip_length_to_length_ratio=0.10))
            labels.add(self.annotation(name, color=theme.ACCENT_2).scale(0.88)
                       .move_to([x, 1.92, 0]))
        self.fit_columns(list(labels), [(i, 4) for i in range(4)])

        self.play(FadeIn(pot), FadeIn(pot_lab), run_time=0.8)
        self.play(FadeIn(straws), FadeIn(labels), run_time=1.1)
        self.wait(15.0)

        takeaway = self.conclusion(
            "The budget was fixed by the sample, before you switched anything on")
        self.play(FadeIn(takeaway), run_time=0.9)
        self.wait(4.3)
