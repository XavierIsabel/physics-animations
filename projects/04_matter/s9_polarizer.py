"""Ep2 S9 — A polarizer transmits the axis its charges CANNOT move along.

Without this scene the episode explains retarders and merely asserts
diattenuators: S12's "rotate, or pull" would have a mechanism for the rotate
and none for the pull. S3 gave the bound charge a direction-dependent
stiffness, S8 spent its timing half, and this spends the other half -- a
direction-dependent LOSS.

It is also the one place in the episode where the viewer almost certainly
arrives with a wrong model. The picket fence says light slips through the gaps
when it lines up with them, which predicts the exact opposite of the truth. So
the guess is written down first and then run as an experiment, rather than
being skipped or contradicted by assertion.

Wires along y: E along the wires drives charges freely up and down them, that
energy goes into heat and back-radiation, and the component dies. E across the
wires has nowhere to go, barely moves anything, and sails through. Transmitted
intensity is cos^2 of the angle from the across-wires axis, so the transmission
axis is PERPENDICULAR to the wires.

Render:  uv run manim render projects/04_matter/s9_polarizer.py S9Polarizer -pql
"""

from __future__ import annotations

import numpy as np
from manim import (
    Dot, DoubleArrow, FadeIn, FadeOut, Line, Rectangle, VGroup, ValueTracker,
    always_redraw, rate_functions, DOWN, LEFT, RIGHT, UP,
)

from shared.scenes import BaseScene
from shared import theme

OMEGA = 3.2
GRID_X = np.arange(-0.9, 0.95, 0.3)
GRID_Y = 1.3
CENTRE_Y = 0.35
IN_C = np.array([-3.9, CENTRE_Y, 0.0])
OUT_C = np.array([3.7, CENTRE_Y, 0.0])
ARM = 0.78


class S9Polarizer(BaseScene):
    def construct(self):
        title = self.pin_title("Why Does a Polarizer Absorb the Other Half?")
        self.play(FadeIn(title), run_time=1.0)

        t = ValueTracker(0.0)
        phi = ValueTracker(np.pi / 2)      # 90 deg = along the wires

        def run(seconds, *extra, rate=rate_functions.linear):
            self.play(t.animate.set_value(t.get_value() + seconds), *extra,
                      run_time=seconds, rate_func=rate)

        wires = VGroup(*[
            Line([x, CENTRE_Y - GRID_Y, 0], [x, CENTRE_Y + GRID_Y, 0],
                 color=theme.MUTED, stroke_width=4, stroke_opacity=0.8)
            for x in GRID_X])
        wire_lab = self.annotation("fine parallel wires", color=theme.MUTED)
        wire_lab.move_to([0.0, CENTRE_Y - GRID_Y - 0.45, 0])

        # Charges ride the wires. Only the component ALONG a wire can drive
        # them, so their amplitude goes as sin(phi): full when the field is
        # along the wires, nothing when it is across them.
        def carriers():
            g = VGroup()
            amp = 0.55 * np.sin(phi.get_value())
            for x in GRID_X:
                for y0 in (-0.62, 0.0, 0.62):
                    g.add(Dot([x, CENTRE_Y + y0 + amp * np.cos(
                        OMEGA * t.get_value()), 0],
                        radius=0.062, color=theme.ACCENT_1))
            return g

        charges = always_redraw(carriers)

        def pol_arrow(centre, angle_fn, colour, opacity_fn=None):
            def build():
                a = angle_fn()
                d = ARM * np.array([np.cos(a), np.sin(a), 0])
                arr = DoubleArrow(centre - d, centre + d, buff=0, color=colour,
                                  stroke_width=6,
                                  max_tip_length_to_length_ratio=0.18,
                                  tip_length=0.22)
                if opacity_fn is not None:
                    arr.set_opacity(max(0.0, opacity_fn()))
                return arr
            return always_redraw(build)

        in_arrow = pol_arrow(IN_C, lambda: phi.get_value(), theme.ACCENT_1)
        out_arrow = pol_arrow(OUT_C, lambda: 0.0, theme.ACCENT_2,
                              lambda: abs(np.cos(phi.get_value())))
        in_lab = self.annotation("in", color=theme.ACCENT_1)
        in_lab.move_to(IN_C + np.array([0, 1.22, 0]))
        out_lab = self.annotation("out", color=theme.ACCENT_2)
        out_lab.move_to(OUT_C + np.array([0, 1.22, 0]))
        readout = always_redraw(lambda: self.annotation(
            f"gets through: {np.cos(phi.get_value()) ** 2:.2f}",
            color=theme.HIGHLIGHT).move_to(OUT_C + np.array([0, -1.35, 0])))

        # ---- Beat 1: write the guess down ------------------------------------
        cap = self.caption(
            "Almost everyone pictures a picket fence"
        ).next_to(title, DOWN, buff=0.34)
        guess = self.annotation(
            "the guess: it passes when it lines up with the gaps",
            color=theme.MUTED)
        guess.move_to([0.0, -2.35, 0])

        self.play(FadeIn(cap), FadeIn(wires), FadeIn(wire_lab), run_time=1.2)
        self.play(FadeIn(guess), run_time=0.9)
        self.add(in_arrow, charges, out_arrow, readout)
        self.play(FadeIn(in_arrow), FadeIn(in_lab), FadeIn(out_lab),
                  FadeIn(readout), run_time=1.0)
        run(7.4)

        # ---- Beat 2: run it, along the wires ---------------------------------
        cap2 = self.caption(
            "Along the wires, the charges run free and it is absorbed"
        ).next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap2, shift=UP * 0.25),
                  run_time=0.9)
        cap = cap2
        self.play(FadeIn(charges), run_time=0.8)
        run(10.6)

        # ---- Beat 3: and across them -----------------------------------------
        cap3 = self.caption(
            "Across them the charges have nowhere to go"
        ).next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap3, shift=UP * 0.25),
                  run_time=0.9)
        cap = cap3
        self.play(phi.animate.set_value(0.0),
                  t.animate.set_value(t.get_value() + 8.0),
                  run_time=8.0, rate_func=rate_functions.ease_in_out_sine)
        run(7.9)

        # ---- Beat 4: so the guess was backwards ------------------------------
        strike = Line(guess.get_left() + np.array([-0.12, 0, 0]),
                      guess.get_right() + np.array([0.12, 0, 0]),
                      color=theme.NEGATIVE, stroke_width=4)
        cap4 = self.caption(
            "It passes across the wires, not along them"
        ).next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap4, shift=UP * 0.25),
                  run_time=0.9)
        cap = cap4
        self.play(FadeIn(strike), guess.animate.set_opacity(0.4), run_time=1.0)
        run(7.4)

        axis_mark = DoubleArrow(
            [-1.55, CENTRE_Y, 0], [1.55, CENTRE_Y, 0], buff=0,
            color=theme.ACCENT_2, stroke_width=5,
            max_tip_length_to_length_ratio=0.1, tip_length=0.22)
        axis_lab = self.annotation("what it transmits", color=theme.ACCENT_2)
        axis_lab.move_to([0.0, CENTRE_Y + GRID_Y + 0.42, 0])
        self.play(FadeIn(axis_mark), FadeIn(axis_lab), run_time=1.0)
        run(4.4)

        takeaway = self.conclusion(
            "It transmits the axis its charges cannot move along")
        self.play(FadeIn(takeaway), run_time=0.9)
        # Back to along-the-wires, so the contrast reads as a property of the
        # grid rather than as the animation having simply stopped.
        self.play(phi.animate.set_value(np.pi / 2),
                  t.animate.set_value(t.get_value() + 6.0),
                  run_time=6.0, rate_func=rate_functions.ease_in_out_sine)
        run(3.6)
