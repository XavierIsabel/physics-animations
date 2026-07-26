"""S5 — Amplitude ratio sets the angle of linearly polarized light.

For linearly polarized light (Ex and Ey in phase), the amplitude ratio maps
directly to the tilt angle: tan(θ) = Ay / Ax. Sweeping the ratio rotates the
line — the cleanest way to see amplitude's effect (phase, in S4, sets the
shape; amplitude here sets the angle).

Render with (from the repo root):

    uv run manim render projects/02_polarization/s5_amplitude.py S5Amplitude -pql
"""

from __future__ import annotations

import numpy as np
from manim import (
    NumberPlane, Create, FadeIn, Text, DOWN, DEGREES, ValueTracker,
    always_redraw, rate_functions,
)

from shared.scenes import BaseScene
from shared.em import TransverseField
from shared import theme


class S7Amplitude(BaseScene):
    def construct(self):
        title = self.pin_title("amplitude ratio sets the angle (linear light)")
        plane = NumberPlane(x_range=[-3, 3], y_range=[-3, 3],
                            background_line_style={"stroke_color": theme.MUTED,
                                                   "stroke_opacity": 0.25})
        self.play(Create(plane), FadeIn(title))

        theta = ValueTracker(20 * DEGREES)
        amp = 2.2

        def jones_fn(t):
            # In phase (delta = 0) -> linearly polarized. The amplitude ratio
            # Ay/Ax = tan(theta) sets the tilt of the line.
            ax = amp * np.cos(theta.get_value())
            ay = amp * np.sin(theta.get_value())
            return ax * np.exp(1j * t), ay * np.exp(1j * t)

        field = TransverseField(plane, jones_fn)
        self.add(field)

        def readout_label():
            th = theta.get_value()
            return f"Ay/Ax = {np.tan(th):.2f}   →   angle = {np.degrees(th):.0f}°"

        readout = always_redraw(lambda: Text(
            readout_label(), font=theme.FONT, font_size=theme.BODY_SIZE,
            color=theme.HIGHLIGHT).to_edge(DOWN))
        self.add(readout)

        # Oscillate along the line, then rotate it by changing the amplitude ratio.
        self.play(field.t.animate.set_value(2 * np.pi), run_time=1.5)
        self.play(theta.animate.set_value(70 * DEGREES),
                  field.t.animate.set_value(10 * np.pi), run_time=5,
                  rate_func=rate_functions.linear)
        self.wait(0.5)
