"""Ep III.1 S4 - How do you turn one electron into a million?

The first escape. A photocathode throws the electron into vacuum, a few hundred
volts accelerate it into a plate, and it splashes three or four more loose. Ten
plates later it is a million.

The scene closes by REUSING S2's panel, and that is the whole design. S2 grew
the ruler from 2 electrons to 3,500 and the electron collapsed. S4 grows the
same ruler from 3,500 to a million and the *hiss* collapses, on the same axis,
against the same bars. Identical mechanism, opposite victim -- which is exactly
the claim being made: the hiss did not change, it stopped mattering. Redrawing
the noise smaller would have asserted that instead of showing it.

The hiss bar's value is the same 3,000 constant S2 used, imported from nowhere
special but written once, and the trace itself comes from `_parts.hiss_trace`,
generated once at module import.

Render:  uv run manim render projects/05_detectors/s4_multiply.py S4Multiply -pql
"""

from __future__ import annotations

import pathlib
import sys

import numpy as np
from manim import (
    DOWN, UP,
    Dot, FadeIn, FadeOut, Line, Rectangle, RoundedRectangle, VGroup,
    ValueTracker, always_redraw, rate_functions,
)

from shared import theme
from shared.scenes import BaseScene

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _parts as P                                                # noqa: E402

DELTA, STAGES = 4, 10
FINAL = DELTA ** STAGES               # 1,048,576

TUBE_Y = 1.85
TUBE_L, TUBE_R = -6.30, 4.10
CATHODE_X = TUBE_L + 0.45

# S2's panel, reused exactly.
PY0, PH = -2.45, 2.35
E_X, H_X, G_X = 0.30, 2.90, 5.50
BAR_W = 1.05
HISS_E = 3000.0


class S4Multiply(BaseScene):
    def construct(self):
        title = self.pin_title("How Do You Turn One Electron Into a Million?")
        self.play(FadeIn(title), run_time=0.9)

        cap = self.caption("Knock the electron clean out, into vacuum")
        cap.next_to(title, DOWN, buff=0.34)

        tube = RoundedRectangle(
            width=TUBE_R - TUBE_L, height=2.15, corner_radius=0.20,
            stroke_color=theme.MUTED, stroke_width=2.5,
            fill_color=theme.MUTED, fill_opacity=0.04,
        ).move_to([(TUBE_L + TUBE_R) / 2, TUBE_Y, 0])
        cathode = Line([CATHODE_X, TUBE_Y - 0.85, 0],
                       [CATHODE_X, TUBE_Y + 0.85, 0],
                       color=theme.ACCENT_5, stroke_width=6)

        photon = Dot([TUBE_L - 0.75, TUBE_Y, 0], radius=0.075,
                     color=theme.HIGHLIGHT)
        self.play(FadeIn(cap), FadeIn(tube), FadeIn(cathode),
                  FadeIn(photon), run_time=1.0)
        self.play(photon.animate.move_to([CATHODE_X, TUBE_Y, 0]),
                  run_time=0.8, rate_func=rate_functions.linear)
        self.remove(photon)

        first = Dot([CATHODE_X + 0.25, TUBE_Y, 0], radius=0.075,
                    color=theme.ACCENT_2)
        self.play(FadeIn(first, scale=2.0), run_time=0.5)
        self.wait(13.2)

        # ---- the cascade ----------------------------------------------------
        cap2 = self.caption("Each plate splashes three or four more loose")
        cap2.next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap2, shift=UP * 0.25),
                  run_time=0.8)
        cap = cap2
        self.remove(first)

        xs = np.linspace(CATHODE_X + 0.85, TUBE_R - 0.55, 6)
        count = ValueTracker(1.0)
        readout = always_redraw(lambda: self.annotation(
            f"{int(round(count.get_value())):,} electrons",
            color=theme.ACCENT_2).move_to([(TUBE_L + TUBE_R) / 2, 0.28, 0]))
        self.add(readout)

        plates = VGroup()
        swarms = VGroup()
        for i, x in enumerate(xs):
            sgn = 1 if i % 2 == 0 else -1
            plate = Line([x - 0.20, TUBE_Y + sgn * 0.32, 0],
                         [x + 0.20, TUBE_Y + sgn * 0.72, 0],
                         color=theme.ACCENT_5, stroke_width=5)
            n = min(2 + i * 3, 16)
            swarm = VGroup(*[
                Dot([x + 0.30, TUBE_Y - sgn * 0.10 + dy, 0], radius=0.05,
                    color=theme.ACCENT_2, fill_opacity=0.9)
                for dy in np.linspace(-0.42, 0.42, n)])
            plates.add(plate)
            swarms.add(swarm)
            self.play(FadeIn(plate), FadeIn(swarm),
                      count.animate.set_value(DELTA ** (i + 1) if i < 5 else FINAL),
                      run_time=0.55)
            self.wait(0.85)

        self.play(count.animate.set_value(FINAL), run_time=1.6)
        self.wait(6.2)

        # ---- the same panel S2 left behind ----------------------------------
        cap3 = self.caption("The hiss has not changed at all")
        cap3.next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap3, shift=UP * 0.25),
                  run_time=0.8)
        cap = cap3

        top = ValueTracker(3500.0)      # exactly where S2 finished
        show_gain = ValueTracker(0.0)

        axis = Line([E_X - 1.35, PY0, 0], [G_X + 1.35, PY0, 0],
                    color=theme.MUTED, stroke_width=2)

        def bar(value, x, colour):
            h = float(np.clip(value / top.get_value(), 0.0, 1.0)) * PH
            if h <= 0:
                return VGroup()
            return Rectangle(width=BAR_W, height=h, stroke_width=0,
                             fill_color=colour, fill_opacity=0.85
                             ).move_to([x, PY0 + h / 2, 0])

        e_bar = always_redraw(lambda: bar(1.0, E_X, theme.ACCENT_2))
        h_bar = always_redraw(lambda: bar(HISS_E, H_X, theme.NEGATIVE))
        g_bar = always_redraw(
            lambda: bar(FINAL * show_gain.get_value(), G_X, theme.HIGHLIGHT))

        ruler = always_redraw(lambda: self.annotation(
            f"axis top: {top.get_value():,.0f} electrons", color=theme.MUTED
        ).move_to([(E_X + G_X) / 2, PY0 + PH + 0.55, 0]))

        tags = VGroup(
            self.annotation("one electron", color=theme.ACCENT_2)
            .scale(0.9).move_to([E_X, PY0 - 0.38, 0]),
            self.annotation("amplifier hiss", color=theme.NEGATIVE)
            .scale(0.9).move_to([H_X, PY0 - 0.38, 0]),
            self.annotation("the pulse", color=theme.HIGHLIGHT)
            .scale(0.9).move_to([G_X, PY0 - 0.38, 0]),
        )

        readout.clear_updaters()
        self.play(FadeOut(readout), run_time=0.5)
        self.play(FadeIn(axis), FadeIn(tags), run_time=0.7)
        self.add(e_bar, h_bar, g_bar, ruler)
        self.wait(2.5)

        # Same ruler, grown again. In S2 this collapsed the electron; here it
        # collapses the noise. Nothing about the hiss was touched.
        self.play(show_gain.animate.set_value(1.0),
                  top.animate.set_value(FINAL * 1.05),
                  run_time=3.6, rate_func=rate_functions.ease_in_out_sine)
        self.wait(9.0)

        takeaway = self.conclusion(
            "Multiply before the wire, and the amplifier stops mattering")
        self.play(FadeIn(takeaway), run_time=0.9)
        self.wait(5.5)

        for m in (e_bar, h_bar, g_bar, ruler):
            m.clear_updaters()
