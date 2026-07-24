"""S4 — Relative phase turns the line into an ellipse/circle.

Sweep the relative phase delta from 0deg to 180deg while the phasor spins
fast, so each shape (linear -> elliptical -> circular -> elliptical -> linear)
is traced several times and clearly distinguishable.

Render with (from the repo root):

    uv run manim render projects/02_polarization/s4_phase.py S4Phase -pql
"""

from __future__ import annotations

import numpy as np
from manim import (
    NumberPlane, Create, FadeIn, Text, DOWN, ValueTracker, always_redraw,
    rate_functions,
)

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
            deg = np.degrees(delta.get_value())
            if deg < 8 or deg > 172:
                shape = "linear"
            elif abs(deg - 90) < 8:
                shape = "circular"
            else:
                shape = "elliptical"
            return f"δ = {deg:3.0f}°   ({shape})"

        readout = always_redraw(lambda: Text(
            readout_label(), font=theme.FONT, font_size=theme.BODY_SIZE,
            color=theme.HIGHLIGHT).to_edge(DOWN))
        self.add(readout)

        # Spin the phasor fast to trace the initial (linear) shape a few times...
        self.play(field.t.animate.set_value(8 * np.pi), run_time=2,
                  rate_func=rate_functions.linear)
        # ...then sweep delta 0deg -> 180deg while the phasor keeps spinning fast
        # (~30 more rotations over the sweep), so every shape reads clearly.
        self.play(delta.animate.set_value(np.pi),
                  field.t.animate.set_value(8 * np.pi + 60 * np.pi),
                  run_time=10, rate_func=rate_functions.linear)
        self.wait(0.5)
