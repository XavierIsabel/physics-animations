"""EM/polarization mobjects for the polarization series. Consume shared.optics
for all quantities; consume shared.theme for color. See design spec."""

from __future__ import annotations

import numpy as np
from manim import (
    Arrow3D, VGroup, ParametricFunction, always_redraw, ValueTracker,
)

from . import theme


class EMWave(VGroup):
    def __init__(self, axes, k=2.0, amplitude=1.5, n=60,
                 e_color=theme.ACCENT_1, b_color=theme.ACCENT_3, z_span=(-4, 4), **kw):
        super().__init__(**kw)
        self.axes = axes
        self.k = k
        self.amplitude = amplitude
        self.n = n
        self.z_span = z_span
        self.e_color = e_color
        self.b_color = b_color
        self.phase = ValueTracker(0.0)

        self.e_curve = always_redraw(lambda: self._curve("E"))
        self.b_curve = always_redraw(lambda: self._curve("B"))
        self.e_arrows = always_redraw(lambda: self._arrows("E"))
        self.add(self.e_curve, self.b_curve, self.e_arrows)

    def field_point(self, z, phase, which="E") -> np.ndarray:
        disp = self.amplitude * np.sin(self.k * z - phase)
        if which == "E":
            return self.axes.c2p(disp, 0, z)
        return self.axes.c2p(0, disp, z)

    def _curve(self, which):
        ph = self.phase.get_value()
        color = self.e_color if which == "E" else self.b_color
        return ParametricFunction(
            lambda z: self.field_point(z, ph, which),
            t_range=[self.z_span[0], self.z_span[1], 0.05],
            color=color, stroke_width=4,
        )

    def _arrows(self, which):
        ph = self.phase.get_value()
        color = self.e_color if which == "E" else self.b_color
        zs = np.linspace(self.z_span[0], self.z_span[1], self.n // 4)
        g = VGroup()
        for z in zs:
            base = self.axes.c2p(0, 0, z)
            tip = self.field_point(z, ph, which)
            if np.linalg.norm(tip - base) < 1e-3:
                continue
            g.add(Arrow3D(start=base, end=tip, color=color,
                          thickness=0.01, height=0.12, base_radius=0.03))
        return g
