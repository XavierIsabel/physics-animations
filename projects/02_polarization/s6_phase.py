"""S? — Relative phase sets the shape (linear -> elliptical -> circular).

The shape is drawn as a smooth analytic curve (the exact Lissajous ellipse for
the current phase delta), so it stays smooth at any frame rate as delta sweeps
0deg -> 180deg. A phasor dot rides the curve to show the field in motion.

Render:  uv run manim render projects/02_polarization/s4_phase.py S4Phase -pql
"""

from __future__ import annotations

import numpy as np
from manim import (
    NumberPlane, Dot, Arrow, ParametricFunction, Text, DOWN, Create, FadeIn,
    ValueTracker, always_redraw, rate_functions,
)

from shared.scenes import BaseScene
from shared import theme


class S6Phase(BaseScene):
    def construct(self):
        title = self.pin_title("relative phase δ sets the shape")
        plane = NumberPlane(x_range=[-3, 3], y_range=[-3, 3],
                            background_line_style={"stroke_color": theme.MUTED,
                                                   "stroke_opacity": 0.25})
        self.play(Create(plane), FadeIn(title))

        delta = ValueTracker(0.0)
        phasor = ValueTracker(0.0)
        amp = 1.7

        def field_xy(t):
            return amp * np.cos(t), amp * np.cos(t + delta.get_value())

        # Smooth analytic shape for the current delta (redrawn each frame).
        shape = always_redraw(lambda: ParametricFunction(
            lambda t: plane.c2p(*field_xy(t)),
            t_range=[0, 2 * np.pi, 0.01], color=theme.ACCENT_1, stroke_width=4))
        vec = always_redraw(lambda: Arrow(
            plane.c2p(0, 0), plane.c2p(*field_xy(phasor.get_value())),
            buff=0, color=theme.HIGHLIGHT, stroke_width=3))
        dot = always_redraw(lambda: Dot(
            plane.c2p(*field_xy(phasor.get_value())), radius=0.08, color=theme.HIGHLIGHT))

        def readout_label():
            deg = np.degrees(delta.get_value())
            if deg < 8 or deg > 172:
                shape_name = "linear"
            elif abs(deg - 90) < 8:
                shape_name = "circular"
            else:
                shape_name = "elliptical"
            return f"δ = {deg:3.0f}°   ({shape_name})"

        readout = always_redraw(lambda: Text(
            readout_label(), font=theme.FONT, font_size=theme.BODY_SIZE,
            color=theme.HIGHLIGHT).to_edge(DOWN))
        self.add(shape, vec, dot, readout)

        # Spin the phasor, then sweep delta 0deg -> 180deg; the smooth curve morphs.
        self.play(phasor.animate.set_value(4 * np.pi), run_time=2,
                  rate_func=rate_functions.linear)
        self.play(delta.animate.set_value(np.pi),
                  phasor.animate.set_value(4 * np.pi + 16 * np.pi),
                  run_time=9, rate_func=rate_functions.linear)
        self.wait(0.5)
