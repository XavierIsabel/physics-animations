"""EM/polarization mobjects for the polarization series. Consume shared.optics
for all quantities; consume shared.theme for color. See design spec."""

from __future__ import annotations

import numpy as np
from manim import (
    VGroup, ParametricFunction, always_redraw, ValueTracker,
    Dot, TracedPath, Arrow, Line, Sphere, Dot3D, Line3D, Text,
    Rectangle, MathTex, Matrix, RIGHT, UP,
)

from . import theme
from . import optics


class EMWave(VGroup):
    def __init__(self, axes, k=2.0, amplitude=1.5, arrow_count=16,
                 e_color=theme.ACCENT_1, b_color=theme.ACCENT_3, prop_span=(-4, 4), **kw):
        super().__init__(**kw)
        self.axes = axes
        self.k = k
        self.amplitude = amplitude
        self.arrow_count = arrow_count
        self.prop_span = prop_span
        self.e_color = e_color
        self.b_color = b_color
        self.phase = ValueTracker(0.0)

        self.e_curve = always_redraw(lambda: self._curve("E"))
        self.b_curve = always_redraw(lambda: self._curve("B"))
        self.e_arrows = always_redraw(lambda: self._arrows("E"))
        self.add(self.e_curve, self.b_curve, self.e_arrows)

    def field_point(self, s, phase, which="E") -> np.ndarray:
        # Propagate along world +x (reads left->right on screen); E oscillates
        # along +z (vertical), B along +y (into depth) — the textbook layout.
        disp = self.amplitude * np.sin(self.k * s - phase)
        if which == "E":
            return self.axes.c2p(s, 0, disp)
        return self.axes.c2p(s, disp, 0)

    def _curve(self, which):
        ph = self.phase.get_value()
        color = self.e_color if which == "E" else self.b_color
        return ParametricFunction(
            lambda s: self.field_point(s, ph, which),
            t_range=[self.prop_span[0], self.prop_span[1], 0.1],
            color=color, stroke_width=4,
        )

    def _arrows(self, which):
        # Lightweight stroke-based field "comb": Line VMobjects project cheaply
        # in 3D under the Cairo renderer, unlike Arrow3D cone-meshes (which are
        # ~40x slower when rebuilt every frame via always_redraw).
        ph = self.phase.get_value()
        color = self.e_color if which == "E" else self.b_color
        ss = np.linspace(self.prop_span[0], self.prop_span[1], self.arrow_count)
        g = VGroup()
        for s in ss:
            base = self.axes.c2p(s, 0, 0)
            tip = self.field_point(s, ph, which)
            if np.linalg.norm(tip - base) < 1e-3:
                continue
            g.add(Line(base, tip, color=color, stroke_width=3))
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
        self._scale = scale
        self.e_color = e_color
        self.t = ValueTracker(0.0)
        self.vector = always_redraw(self._vector)
        self.trace = TracedPath(self.tip, stroke_color=e_color,
                                 stroke_opacity=[0, 1], dissipating_time=1.2)
        self.add(self.vector, self.trace)

    def tip(self):
        ex, ey = self.jones_fn(self.t.get_value())
        return self.plane.c2p(self._scale * ex.real, self._scale * ey.real)

    def _vector(self):
        return Arrow(self.plane.c2p(0, 0), self.tip(), buff=0,
                     color=self.e_color)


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
        e = optics.covariance_ellipse(J)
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
        point = self.stokes_to_point(S, self.radius)
        dot = Dot3D(point, radius=0.07, color=color or theme.HIGHLIGHT)
        self.add(dot)
        if label:
            txt = Text(label, font=theme.FONT, font_size=theme.LABEL_SIZE)
            txt.next_to(dot, np.array([1, 1, 0]) * 0.2)
            self.add(txt)
        return dot


class TwoBeamInterference(VGroup):
    """Two polarization arrows plus a fringe pattern modulated by their overlap.

    For two equal-intensity beams whose linear polarizations differ by an angle
    D, the interference term carries the vector overlap e1.e2 = cos(D), so

        I(phi) = I1 + I2 + 2 sqrt(I1 I2) cos(D) cos(phi)

    and the fringe visibility is |cos(D)| -- NOT cos^2(D). (cos^2 is Malus' law
    for the intensity transmitted by an analyzer, which is a different
    quantity; an earlier version used it here. The two agree only at D = 0 and
    D = 90 degrees, so the Fresnel-Arago endpoints looked right while every
    angle between them was wrong: at 30 degrees the true visibility is 0.866,
    not 0.75.)

    `visibility` keeps the sign of cos(D): past 90 degrees the fringes invert
    rather than merely fading, which is real and worth drawing.
    """

    def __init__(self, angle1=0.0, angle2=0.0, x_range=(-3, 3), n=200, **kw):
        super().__init__(**kw)
        self.x_range = x_range
        self.n = n
        self.fringes = VGroup()
        self.arrows = VGroup()
        self.set_angles(angle1, angle2)
        self.add(self.fringes, self.arrows)

    def set_angles(self, a1, a2):
        self.angle1, self.angle2 = a1, a2
        self.visibility = float(np.cos(a1 - a2))
        self.fringes.become(self._make_fringes())
        self.arrows.become(self._make_arrows())
        return self

    def _make_fringes(self):
        g = VGroup()
        xs = np.linspace(self.x_range[0], self.x_range[1], self.n)
        for x in xs:
            I = 0.5 * (1 + self.visibility * np.cos(6 * x))
            bar = Rectangle(width=(self.x_range[1] - self.x_range[0]) / self.n,
                            height=1.2, stroke_width=0,
                            fill_color=theme.ACCENT_1, fill_opacity=I)
            bar.move_to(np.array([x, 0, 0]))
            g.add(bar)
        return g

    def _make_arrows(self):
        g = VGroup()
        for ang, col in [(self.angle1, theme.ACCENT_2), (self.angle2, theme.ACCENT_3)]:
            d = np.array([np.cos(ang), np.sin(ang), 0]) * 0.5
            g.add(Arrow(-d, d, buff=0, color=col))
        g.arrange(RIGHT, buff=1.0).next_to(self.fringes, UP, buff=0.5)
        return g


class CorrelationSlices(VGroup):
    """Three labeled boxes illustrating which coherence slice is varied:
    component (i, j), time (τ), or space (r1, r2)."""

    def __init__(self, **kw):
        super().__init__(**kw)
        self.slices = {}
        specs = [("component", "vary i, j", theme.ACCENT_1),
                 ("time", "vary τ", theme.ACCENT_2),
                 ("space", "vary r₁, r₂", theme.ACCENT_3)]
        row = VGroup()
        for key, label, col in specs:
            box = Rectangle(width=2.2, height=1.6, stroke_color=col, stroke_width=2)
            txt = Text(label, font=theme.FONT, font_size=theme.LABEL_SIZE, color=col)
            txt.move_to(box.get_center())
            item = VGroup(box, txt)
            self.slices[key] = item
            row.add(item)
        row.arrange(RIGHT, buff=0.6)
        self.add(row)


class MatrixField(VGroup):
    """2x2 Matrix display of the coherence-matrix entries."""

    def __init__(self, entries_tex=None, **kw):
        super().__init__(**kw)
        # Convention (single source of truth = optics.py): J[i,j] = <E_i E_j*>.
        entries_tex = entries_tex or [[r"\langle E_x E_x^*\rangle", r"\langle E_x E_y^*\rangle"],
                                      [r"\langle E_y E_x^*\rangle", r"\langle E_y E_y^*\rangle"]]
        self.matrix = Matrix(entries_tex, h_buff=2.6)
        self.matrix.set_color(theme.FG)
        self.add(self.matrix)

    def collapse_label(self):
        return MathTex(r"J(\mathbf{r}) = W(\mathbf{r},\mathbf{r},\omega)").set_color(theme.HIGHLIGHT)
