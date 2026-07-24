"""S4 — Relative phase turns the line into an ellipse/circle.

Render with (from the repo root):

    uv run manim render projects/02_polarization/s4_phase.py S4Phase -pql
"""

from __future__ import annotations

import numpy as np
from manim import NumberPlane, Create, FadeIn, Text, DOWN, ValueTracker, always_redraw

from shared.scenes import BaseScene
from shared.em import TransverseField
from shared import theme


class S4Phase(BaseScene):
    def construct(self):
        title = self.pin_title("relative phase δ sets the shape")
        plane = NumberPlane(x_range=[-3, 3], y_range=[-3, 3],
                            background_line_style={"stroke_color": theme.MUTED,
                                                   "stroke_opacity": 0.25})
        self.play(Create(plane), FadeIn(title))

        delta = ValueTracker(0.0)
        amp = 1.6

        def jones_fn(t):
            ex = amp * np.exp(1j * t)
            ey = amp * np.exp(1j * (t + delta.get_value()))
            return ex, ey

        field = TransverseField(plane, jones_fn)
        self.add(field)

        def readout_label():
            d = delta.get_value()
            if d < 0.05:
                shape = "linear"
            elif d > np.pi / 2 - 0.05:
                shape = "circular"
            else:
                shape = "elliptical"
            return f"δ = {d:.2f} rad  ({shape})"

        readout = always_redraw(lambda: Text(
            readout_label(), font=theme.FONT, font_size=theme.BODY_SIZE,
            color=theme.HIGHLIGHT).to_edge(DOWN))
        self.add(readout)

        # Animate time so the tip traces; sweep delta 0 -> pi/2 (circle).
        self.play(field.t.animate.set_value(2 * np.pi), run_time=2)
        self.play(delta.animate.set_value(np.pi / 2),
                  field.t.animate.set_value(6 * np.pi), run_time=4)
        self.wait(0.5)
