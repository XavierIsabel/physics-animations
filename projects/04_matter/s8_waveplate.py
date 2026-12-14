"""Ep2 S8 — Easier also means SOONER, and that reshapes the ellipse.

S3 gave the bound charge a direction-dependent stiffness and stopped at "it
moves further one way". This scene spends the other half of that fact: a softer
spring also responds sooner. So the two components come out with the sizes they
went in with and a different relative phase, and relative phase is exactly what
sets the shape of the ellipse -- which is Episode 1's S6, and the viewer has
watched it.

That is the difference between this and every element so far. A reflection
picks a favourite and dims one component. A wave plate dims nothing at all; it
only re-times.

Input is linear at 45 degrees, (1, 1)/sqrt2. After a retardance delta the state
is (1, e^{-i delta})/sqrt2: linear at 45 at delta = 0, circular at 90, linear at
-45 at 180. Amplitudes never change, only the timing.

Thickness, honestly: at 589 nm a quarter wave needs 0.86 um of calcite, which
is thinner than anyone cuts, against 16.18 um of quartz. If a thickness ever
goes on screen it must be the quartz one. Implying a wave plate is a thin chip
of calcite would be a quiet falsehood.

Render:  uv run manim render projects/04_matter/s8_waveplate.py S8Waveplate -pql
"""

from __future__ import annotations

import numpy as np
from manim import (
    Axes, Circle, DashedVMobject, Dot, FadeIn, FadeOut, Line, ParametricFunction,
    VGroup, ValueTracker, always_redraw, rate_functions, DOWN, LEFT, RIGHT, UP,
)

from shared.scenes import BaseScene
from shared import theme

OMEGA = 2.0
PLOT_C = np.array([-3.35, 0.25, 0.0])
DISC_C = np.array([3.15, 0.25, 0.0])
DISC_R = 1.55
SHAPE_R = 0.86 * DISC_R               # the traced shape stays inside its ring
T_SPAN = 4.0 * np.pi / OMEGA          # two full cycles on screen


class S8Waveplate(BaseScene):
    def construct(self):
        title = self.pin_title("Why Reshape the Ellipse Instead of Filtering It?")
        self.play(FadeIn(title), run_time=1.0)

        t = ValueTracker(0.0)
        d = ValueTracker(0.0)            # retardance

        def run(seconds, *extra, rate=rate_functions.linear):
            self.play(t.animate.set_value(t.get_value() + seconds), *extra,
                      run_time=seconds, rate_func=rate)

        # ---- left: the two responses, same size, different timing -----------
        axes = Axes(x_range=[0, T_SPAN, T_SPAN / 4], y_range=[-1.4, 1.4, 1],
                    x_length=4.6, y_length=2.9,
                    axis_config={"stroke_color": theme.MUTED, "stroke_width": 2,
                                 "include_ticks": False},
                    tips=False).move_to(PLOT_C)

        def trace(phase_fn, color, width, dashed=False):
            def build():
                curve = axes.plot(
                    lambda s: np.cos(OMEGA * s - phase_fn()),
                    x_range=[0, T_SPAN, 0.02], color=color, stroke_width=width)
                if not dashed:
                    return curve
                # At zero delay the two responses coincide EXACTLY, which is
                # the scene's starting claim -- and two identical solid curves
                # read as one curve, so the beat would show nothing. Dashing
                # the slow one with an explicit z_index is the same fix Ep 1's
                # S4b needed for the same reason.
                return DashedVMobject(curve, num_dashes=64).set_z_index(5)
            return always_redraw(build)

        fast = trace(lambda: 0.0, theme.ACCENT_1, 4)
        slow = trace(lambda: d.get_value(), theme.ACCENT_2, 4, dashed=True)
        fast_lab = self.annotation("fast axis", color=theme.ACCENT_1)
        fast_lab.move_to(PLOT_C + np.array([-1.15, 1.85, 0]))
        slow_lab = self.annotation("slow axis", color=theme.ACCENT_2)
        slow_lab.move_to(PLOT_C + np.array([1.25, 1.85, 0]))
        ret = always_redraw(lambda: self.annotation(
            f"delay: {np.degrees(d.get_value()):.0f}°", color=theme.HIGHLIGHT
        ).move_to(PLOT_C + np.array([0, -2.05, 0])))

        # ---- right: what that does to the shape ------------------------------
        ring = Circle(radius=DISC_R, color=theme.MUTED, stroke_width=2,
                      stroke_opacity=0.35).move_to(DISC_C)
        ghost = DashedVMobject(ParametricFunction(
            lambda a: DISC_C + SHAPE_R * np.array([np.cos(a), np.cos(a), 0]),
            t_range=[0, 2 * np.pi, 0.02], color=theme.MUTED, stroke_width=3),
            num_dashes=26)
        shape = always_redraw(lambda: ParametricFunction(
            lambda a: DISC_C + SHAPE_R * np.array(
                [np.cos(a), np.cos(a - d.get_value()), 0]),
            t_range=[0, 2 * np.pi, 0.01], color=theme.ACCENT_5, stroke_width=5))
        rider = always_redraw(lambda: Dot(
            DISC_C + SHAPE_R * np.array(
                [np.cos(OMEGA * t.get_value()),
                 np.cos(OMEGA * t.get_value() - d.get_value()), 0]),
            radius=0.085, color=theme.HIGHLIGHT))
        # Both labels sit OUTSIDE the square the shape can reach. Parked at
        # (1.3, -1.32) the "out" label was exactly where the half-wave line
        # ends, so the curve ran through its own label at the end of the sweep.
        in_lab = self.annotation("in", color=theme.MUTED)
        in_lab.move_to(DISC_C + np.array([-1.92, 1.12, 0]))
        out_lab = self.annotation("out", color=theme.ACCENT_5)
        out_lab.move_to(DISC_C + np.array([1.92, -1.12, 0]))

        cap = self.caption(
            "Softer does not only mean further: it also means sooner"
        ).next_to(title, DOWN, buff=0.34)
        self.play(FadeIn(cap), FadeIn(axes), run_time=1.1)
        self.add(fast, slow, ret)
        self.play(FadeIn(fast), FadeIn(fast_lab), FadeIn(slow),
                  FadeIn(slow_lab), FadeIn(ret), run_time=1.1)
        self.play(FadeIn(ring), FadeIn(ghost), FadeIn(in_lab), run_time=0.9)
        self.add(shape, rider)
        self.play(FadeIn(shape), FadeIn(out_lab), run_time=0.9)
        run(9.0)

        # ---- open the delay --------------------------------------------------
        cap2 = self.caption(
            "The two come out the same size, and out of step"
        ).next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap2, shift=UP * 0.25),
                  run_time=0.9)
        cap = cap2
        # A quarter wave is a landmark, not the end of the story, so the sweep
        # pauses there and then carries on to a half wave.
        self.play(d.animate.set_value(np.pi / 2),
                  t.animate.set_value(t.get_value() + 9.0),
                  run_time=9.0, rate_func=rate_functions.ease_in_out_sine)

        qw = self.annotation("a quarter wave: circular", color=theme.HIGHLIGHT)
        qw.move_to(DISC_C + np.array([0, -2.1, 0]))
        self.play(FadeIn(qw), run_time=0.8)
        run(8.0)

        cap3 = self.caption(
            "Nothing was dimmed. Only the timing changed"
        ).next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap3, shift=UP * 0.25),
                  FadeOut(qw), run_time=0.9)
        cap = cap3
        self.play(d.animate.set_value(np.pi),
                  t.animate.set_value(t.get_value() + 8.0),
                  run_time=8.0, rate_func=rate_functions.ease_in_out_sine)
        run(7.0)

        takeaway = self.conclusion(
            "Same sizes, different relative phase: a new ellipse")
        self.play(FadeIn(takeaway), run_time=0.9)
        self.play(d.animate.set_value(np.pi / 2),
                  t.animate.set_value(t.get_value() + 6.0),
                  run_time=6.0, rate_func=rate_functions.ease_in_out_sine)
        run(5.3)
