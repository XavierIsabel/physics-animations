"""EM/polarization mobjects for the polarization series. Consume shared.optics
for all quantities; consume shared.theme for color. See design spec."""

from __future__ import annotations

import numpy as np
from manim import (
    Arrow3D, VGroup, ParametricFunction, always_redraw, ValueTracker,
    Dot, TracedPath, Arrow, Sphere, Dot3D, Line3D, Text,
)

from . import theme
from . import optics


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


class TransverseField(VGroup):
    """A (Ex, Ey) plane vector plus a fading tip trace.

    `jones_fn(t) -> (Ex, Ey)` (complex) is sampled at the current value of
    `self.t` (a ValueTracker) to drive the vector's tip in the transverse
    plane rendered on `plane` (a NumberPlane).
    """

    def __init__(self, plane, jones_fn, scale=1.0, e_color=theme.ACCENT_1, **kw):
        super().__init__(**kw)
        self.plane = plane
        self.jones_fn = jones_fn
        self.scale = scale
        self.t = ValueTracker(0.0)
        self.vector = always_redraw(self._vector)
        self.trace = TracedPath(self.tip, stroke_color=e_color,
                                 stroke_opacity=[0, 1], dissipating_time=1.2)
        self.add(self.vector, self.trace)

    def tip(self):
        ex, ey = self.jones_fn(self.t.get_value())
        return self.plane.c2p(self.scale * ex.real, self.scale * ey.real)

    def _vector(self):
        return Arrow(self.plane.c2p(0, 0), self.tip(), buff=0,
                     color=theme.ACCENT_1)


class CovarianceCloud(VGroup):
    """A scatter of sampled transverse-field tips plus the polarization ellipse."""

    def __init__(self, scatter, ellipse, **kw):
        super().__init__(**kw)
        self.scatter = scatter
        self.ellipse = ellipse
        self.add(scatter, ellipse)

    @classmethod
    def from_coherence(cls, plane, J, n=400, seed=optics.SEED,
                        dot_color=theme.MUTED, ellipse_color=theme.HIGHLIGHT):
        pts = optics.sample_transverse_field(J, n, seed=seed)
        scatter = VGroup(*[
            Dot(plane.c2p(x, y), radius=0.02, color=dot_color, fill_opacity=0.5)
            for x, y in pts
        ])
        e = optics.polarization_ellipse(J)
        a, b = e["a"], e["b"]
        ellipse = ParametricFunction(
            lambda th: plane.c2p(a[0] * np.cos(th) + b[0] * np.sin(th),
                                 a[1] * np.cos(th) + b[1] * np.sin(th)),
            t_range=[0, 2 * np.pi, 0.02], color=ellipse_color, stroke_width=4,
        )
        return cls(scatter, ellipse)


class PoincareSphere(VGroup):
    """Translucent sphere with S1/S2/S3 axes; plot polarization states on it.

    A Stokes vector normalizes to a unit direction (s1,s2,s3)/S0; a state's
    degree of polarization P places its point at radius P·radius along that
    direction (fully polarized states sit on the surface, unpolarized at
    the center).
    """

    def __init__(self, radius=2.0, **kw):
        super().__init__(**kw)
        self.radius = radius
        self.sphere = Sphere(radius=radius, resolution=(24, 24),
                             fill_opacity=0.12, checkerboard_colors=False,
                             stroke_width=0.5, stroke_opacity=0.3)
        self.sphere.set_color(theme.MUTED)
        axes = VGroup()
        for vec, name, col in [((1, 0, 0), "S1", theme.ACCENT_1),
                               ((0, 1, 0), "S2", theme.ACCENT_2),
                               ((0, 0, 1), "S3", theme.ACCENT_3)]:
            v = np.array(vec) * radius * 1.3
            axes.add(Line3D(-v, v, color=col, thickness=0.01))
        self.axes = axes
        self.add(self.sphere, axes)

    @staticmethod
    def stokes_to_point(stokes, radius) -> np.ndarray:
        S = np.asarray(stokes, dtype=float)
        if S[0] <= 0:
            return np.zeros(3)
        return radius * S[1:4] / S[0]

    def add_state(self, J, color=None, label=None):
        S = optics.coherence_to_stokes(J)
        P = optics.degree_of_polarization(J)
        direction = self.stokes_to_point(S, radius=1.0)  # unit-normalized
        point = P * self.radius * direction
        dot = Dot3D(point, radius=0.07, color=color or theme.HIGHLIGHT)
        self.add(dot)
        if label:
            txt = Text(label, font=theme.FONT, font_size=theme.LABEL_SIZE)
            txt.next_to(dot, np.array([1, 1, 0]) * 0.2)
            self.add(txt)
        return dot
