"""Ep2 S10 — Same mechanism, opposite outcome: it depends on whether the
scatterers all do the SAME thing.

Glass and milk are both charges being driven and re-radiating. The difference
is not what any one scatterer does; it is whether they share a geometry. In
glass every charge sits in the same beam in the same orientation, so their
contributions add coherently and ONE definite transformation acts on the whole
beam. In milk each photon takes its own path through its own sequence of
events, each with its own random geometry, so there is no single transformation
left -- there is an ensemble of them.

The drawing has to be a FAN OF SHARP ELLIPSES on the milk side, never one
blurry ellipse. Every individual realization is still fully polarized; only the
average is soft. Drawing a single smeared ellipse would assert the opposite of
what S11 then spends a whole scene establishing.

Numbers come from _ensemble.py, which reuses Episode 1's model so the two
episodes cannot disagree: P = |<n>| over a random walk of Stokes directions.

Render:  uv run manim render projects/04_matter/s10_milk.py S10Milk -pql
"""

from __future__ import annotations

import pathlib
import sys

import numpy as np
from manim import (
    Arrow, Dot, FadeIn, FadeOut, ParametricFunction, Rectangle, VGroup,
    ValueTracker, always_redraw, rate_functions, DOWN, LEFT, RIGHT, UP,
)

from shared.scenes import BaseScene
from shared import theme

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _ensemble as ENS                                          # noqa: E402

# Slabs sit low enough that their labels clear the caption band: at y = 1.15
# with the labels above them the auditor caught both running into the caption.
GLASS_C = np.array([-3.45, 0.85, 0.0])
MILK_C = np.array([3.45, 0.85, 0.0])
SLAB_W, SLAB_H = 3.3, 1.6
OUT_Y = -1.25
E_SCALE = 0.92
N_SHOWN = 7
EVENTS = 14

RNG = np.random.default_rng(4242)
# One walk, recorded at every step, so the fan spreads continuously out of a
# single state rather than being re-randomized at each event count.
SHOWN_HIST = ENS.walk_history(N_SHOWN, EVENTS, seed=99)
FULL_HIST = ENS.walk_history(2400, EVENTS)
P_HIST = [ENS.dop(d) for d in FULL_HIST]
P_MILK = P_HIST[-1]


def ellipse(direction, centre, colour, width=3.5, opacity=1.0):
    a, b = ENS.ellipse_axes(direction)
    return ParametricFunction(
        lambda th: centre + E_SCALE * np.array(
            [a[0] * np.cos(th) + b[0] * np.sin(th),
             a[1] * np.cos(th) + b[1] * np.sin(th), 0.0]),
        t_range=[0, 2 * np.pi, 0.02], color=colour, stroke_width=width,
        stroke_opacity=opacity)


class S10Milk(BaseScene):
    def construct(self):
        title = self.pin_title("Why Does Light Depolarize in Milk but Not Glass?")
        self.play(FadeIn(title), run_time=1.0)

        def slab(c, colour):
            return Rectangle(width=SLAB_W, height=SLAB_H, stroke_color=colour,
                             stroke_width=2, stroke_opacity=0.45,
                             fill_color=colour, fill_opacity=0.06).move_to(c)

        glass = slab(GLASS_C, theme.ACCENT_5)
        milk = slab(MILK_C, theme.MUTED)
        glass_lab = self.annotation("glass", color=theme.ACCENT_5)
        glass_lab.move_to(GLASS_C + np.array([0, SLAB_H / 2 + 0.42, 0]))
        milk_lab = self.annotation("milk", color=theme.MUTED)
        milk_lab.move_to(MILK_C + np.array([0, SLAB_H / 2 + 0.42, 0]))

        # Glass: every scatterer in the SAME orientation.
        aligned = VGroup(*[
            Arrow(GLASS_C + np.array([x, y, 0]) - 0.17 * np.array([np.cos(0.55), np.sin(0.55), 0]),
                  GLASS_C + np.array([x, y, 0]) + 0.17 * np.array([np.cos(0.55), np.sin(0.55), 0]),
                  buff=0, color=theme.ACCENT_1, stroke_width=3,
                  max_tip_length_to_length_ratio=0.3, tip_length=0.1)
            for x in np.linspace(-1.25, 1.25, 6) for y in (-0.4, 0.1, 0.6)])
        straight = Arrow(GLASS_C + np.array([-SLAB_W / 2 - 1.0, -0.62, 0]),
                         GLASS_C + np.array([SLAB_W / 2 + 1.0, -0.62, 0]),
                         buff=0, color=theme.ACCENT_2, stroke_width=4,
                         max_tip_length_to_length_ratio=0.06)

        # Milk: scatterers everywhere, and each photon takes its own path.
        grains = VGroup(*[
            Dot(MILK_C + np.array([RNG.uniform(-1.45, 1.45),
                                   RNG.uniform(-0.62, 0.62), 0]),
                radius=0.045, color=theme.MUTED, fill_opacity=0.8)
            for _ in range(46)])
        paths = VGroup()
        for i in range(5):
            pts = [MILK_C + np.array([-SLAB_W / 2 - 1.0, -0.62 + 0.1 * i, 0])]
            x = -SLAB_W / 2
            while x < SLAB_W / 2:
                x += RNG.uniform(0.35, 0.8)
                pts.append(MILK_C + np.array(
                    [min(x, SLAB_W / 2), RNG.uniform(-0.66, 0.66), 0]))
            pts.append(MILK_C + np.array([SLAB_W / 2 + 1.0, -0.62 + 0.1 * i, 0]))
            for a, b in zip(pts[:-1], pts[1:]):
                paths.add(Arrow(a, b, buff=0, color=theme.ACCENT_2,
                                stroke_width=2.5, stroke_opacity=0.65,
                                max_tip_length_to_length_ratio=0.12))

        cap = self.caption(
            "Both are charges being driven and re-radiating"
        ).next_to(title, DOWN, buff=0.34)
        self.play(FadeIn(cap), FadeIn(glass), FadeIn(milk),
                  FadeIn(glass_lab), FadeIn(milk_lab), run_time=1.2)
        self.play(FadeIn(aligned), FadeIn(grains), run_time=1.2)
        self.wait(6.6)

        cap2 = self.caption(
            "In glass they all share one geometry"
        ).next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap2, shift=UP * 0.25),
                  run_time=0.9)
        cap = cap2
        self.play(FadeIn(straight), run_time=1.0)

        one = ellipse(np.array([0.62, 0.55, -0.56]), GLASS_C + np.array([0, OUT_Y - GLASS_C[1], 0]),
                      theme.ACCENT_1, width=5)
        p_glass = self.annotation("P = 1.00", color=theme.HIGHLIGHT)
        p_glass.move_to([GLASS_C[0], OUT_Y - 1.45, 0])
        self.play(FadeIn(one), FadeIn(p_glass), run_time=1.1)
        self.wait(7.6)

        cap3 = self.caption(
            "In milk each photon gets its own"
        ).next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap3, shift=UP * 0.25),
                  run_time=0.9)
        cap = cap3
        self.play(FadeIn(paths), run_time=1.4)

        # A FAN of sharp ellipses. Each one is a definite state; it is only the
        # collection that has no single shape.
        # The fan SPREADS as events accumulate, and P falls with it, rather
        # than both arriving finished. Depolarization is a process, and holding
        # a static picture for the seconds this beat needs would have made the
        # scene feel dead as well as asserted.
        ev = ValueTracker(0.0)
        out_c = MILK_C + np.array([0, OUT_Y - MILK_C[1], 0])

        def fan_now():
            k = int(round(min(max(ev.get_value(), 0), EVENTS)))
            return VGroup(*[
                ellipse(d, out_c, theme.ACCENT_1, width=3, opacity=0.75)
                for d in SHOWN_HIST[k]])

        fan = always_redraw(fan_now)
        # P and the event count share ONE line. On two lines the counter sat at
        # y = -3.25 and ran into the takeaway, which the auditor caught.
        def _k():
            return int(round(min(max(ev.get_value(), 0), EVENTS)))

        p_milk = always_redraw(lambda: self.annotation(
            f"P = {P_HIST[_k()]:.2f} after {_k()} events",
            color=theme.HIGHLIGHT).move_to([MILK_C[0], OUT_Y - 1.45, 0]))

        self.add(fan, p_milk)
        self.play(FadeIn(fan), FadeIn(p_milk), run_time=1.0)
        self.wait(5.6)
        self.play(ev.animate.set_value(EVENTS), run_time=13.0,
                  rate_func=rate_functions.linear)
        self.wait(9.4)

        takeaway = self.conclusion("One geometry, or an ensemble of them")
        self.play(FadeIn(takeaway), run_time=0.9)
        self.wait(10.1)
