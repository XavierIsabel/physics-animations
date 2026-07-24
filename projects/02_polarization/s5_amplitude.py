"""S5 — Unequal amplitudes squeeze the ellipse.

Render with (from the repo root):

    uv run manim render projects/02_polarization/s5_amplitude.py S5Amplitude -pql
"""

from __future__ import annotations

import numpy as np
from manim import NumberPlane, Create, FadeIn, Text, DOWN, ValueTracker, always_redraw

from shared.scenes import BaseScene
from shared.em import TransverseField
from shared import theme


class S5Amplitude(BaseScene):
    def construct(self):
        title = self.pin_title("unequal amplitudes squeeze the light")
        plane = NumberPlane(x_range=[-3, 3], y_range=[-3, 3],
                            background_line_style={"stroke_color": theme.MUTED,
                                                   "stroke_opacity": 0.25})
        self.play(Create(plane), FadeIn(title))

        ax = ValueTracker(1.6)
        ay = ValueTracker(1.6)

        def jones_fn(t):
            # 90 deg phase so the shape is an ellipse whose axes are ax, ay.
            return ax.get_value() * np.exp(1j * t), ay.get_value() * np.exp(1j * (t + np.pi / 2))

        field = TransverseField(plane, jones_fn)
        self.add(field)

        def readout_label():
            a, b = ax.get_value(), ay.get_value()
            ratio = b / a if a else 0.0
            return f"Ax = {a:.2f}   Ay = {b:.2f}   (Ay/Ax = {ratio:.2f})"

        readout = always_redraw(lambda: Text(
            readout_label(), font=theme.FONT, font_size=theme.BODY_SIZE,
            color=theme.HIGHLIGHT).to_edge(DOWN))
        self.add(readout)

        # Start circular (equal amplitudes, 90 deg phase).
        self.play(field.t.animate.set_value(2 * np.pi), run_time=2)
        # Squeeze: shrink Ey amplitude -> ellipse flattens toward horizontal.
        self.play(ay.animate.set_value(0.5), field.t.animate.set_value(8 * np.pi), run_time=4)
        self.wait(0.5)
