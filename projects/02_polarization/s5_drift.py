"""S5 — Polarization becomes statistical only when the state drifts.

A definite polarization ellipse is deterministic (P = 1). Light becomes a
statistical object when that ellipse drifts unpredictably over time -- which is
exactly what happens when light interacts with matter (scattering, rough
surfaces, birefringent grains): depolarization.

The coherence matrix J = <E E^dagger> averages over the drift, and the degree
of polarization P measures it: no drift -> P = 1 (fully polarized); fully random
drift -> J proportional to I, P = 0 (unpolarized).

The drift here is a random walk of the state's *Stokes direction*, not just of
the ellipse's orientation angle. That matters physically: rotating an ellipse
never changes its handedness, so orientation drift alone averages to
P = 2ab/(a^2 + b^2) -- a stubborn 0.72 for these axes -- and can never reach
P = 0. Real depolarization scrambles shape and handedness too, which is what
walking over the Poincare sphere does. P is computed from the accumulated J,
so the readout is the honest number, not a scripted countdown.

Render with (from the repo root):

    uv run manim render projects/02_polarization/s5_drift.py S5Drift -pql
"""

from __future__ import annotations

import numpy as np
from manim import (
    NumberPlane, ParametricFunction, VMobject, VGroup, Arrow, Tex, MathTex,
    DecimalNumber, FadeIn, FadeOut, Create, ValueTracker,
    UP, DOWN, LEFT, RIGHT,
)

from shared.scenes import BaseScene
from shared import theme, optics


N_DRAWN = 40             # ellipses actually drawn
SUBSTEPS = 100           # drift samples averaged into J between two drawn ones
STEP_SIGMA = 0.35        # Stokes-direction random-walk step
SCALE = 1.9              # plane units per unit Jones amplitude


def j_from_stokes(n):
    """Coherence matrix of the pure state with unit Stokes direction n.

    Inverts optics.coherence_to_stokes for S0 = 1:
    J = 1/2 [[1+s1, s2+i s3], [s2-i s3, 1-s1]].
    """
    s1, s2, s3 = n
    return 0.5 * np.array([[1 + s1, s2 + 1j * s3],
                           [s2 - 1j * s3, 1 - s1]], dtype=complex)


def drift_trajectory():
    """Walk the Stokes direction; return the drawn states and the running P."""
    rng = np.random.default_rng(optics.SEED)
    n = np.array([0.6, 0.5, 0.62])
    n /= np.linalg.norm(n)

    acc = j_from_stokes(n)
    count = 1
    drawn = [n.copy()]
    running_p = [optics.degree_of_polarization(acc)]

    for _ in range(N_DRAWN):
        for _ in range(SUBSTEPS):
            n = n + STEP_SIGMA * rng.normal(size=3)
            n /= np.linalg.norm(n)
            acc = acc + j_from_stokes(n)
            count += 1
        drawn.append(n.copy())
        running_p.append(optics.degree_of_polarization(acc / count))
    return drawn, running_p


class S5Drift(BaseScene):
    def construct(self):
        title = self.pin_title("polarization is statistical only when the state drifts")
        plane = NumberPlane(
            x_range=[-2.6, 2.6], y_range=[-2.6, 2.6],
            background_line_style={"stroke_color": theme.MUTED, "stroke_opacity": 0.2},
        ).scale(0.78).shift(LEFT * 3.4 + DOWN * 0.15)
        self.play(FadeIn(title), FadeIn(plane))

        def ellipse_of(n, color, width, opacity):
            """The polarization ellipse of a pure state: th -> a cos th + b sin th."""
            e = optics.polarization_ellipse(j_from_stokes(n))
            a, b = e["a"] * SCALE, e["b"] * SCALE
            return ParametricFunction(
                lambda th: plane.c2p(a[0] * np.cos(th) + b[0] * np.sin(th),
                                     a[1] * np.cos(th) + b[1] * np.sin(th)),
                t_range=[0, 2 * np.pi, 0.05], color=color,
                stroke_width=width, stroke_opacity=opacity)

        states, running_p = drift_trajectory()

        # --- The visible cause: light bouncing off a rough surface ------------
        rng = np.random.default_rng(optics.SEED + 7)
        hit = np.array([3.6, 1.15, 0])
        xs = np.linspace(2.0, 5.3, 15)
        pts = [np.array([x, 1.15 - 0.16 * abs(rng.normal()), 0]) for x in xs]
        surface = VMobject(color=theme.MUTED, stroke_width=3)
        surface.set_points_as_corners(pts)
        incoming = Arrow(hit + np.array([-1.3, 1.35, 0]), hit, buff=0.05,
                         color=theme.ACCENT_1, stroke_width=4,
                         max_tip_length_to_length_ratio=0.2)
        scattered = VGroup(*[
            Arrow(hit, hit + np.array([dx, dy, 0]), buff=0.05,
                  color=theme.NEGATIVE, stroke_width=3,
                  max_tip_length_to_length_ratio=0.22)
            for dx, dy in [(-0.95, 1.15), (-0.2, 1.45), (0.7, 1.3), (1.35, 0.75)]])
        cause = Tex(r"scattering, rough surfaces, birefringent grains",
                    font_size=26, color=theme.MUTED).move_to(np.array([3.6, 0.15, 0]))

        # --- The live degree of polarization ----------------------------------
        p_val = ValueTracker(running_p[0])
        p_lab = MathTex(r"P =", font_size=54,
                        color=theme.POSITIVE).move_to(np.array([2.75, -1.15, 0]))
        p_num = DecimalNumber(running_p[0], num_decimal_places=2, font_size=54,
                              color=theme.POSITIVE)
        p_num.add_updater(lambda m: m.set_value(p_val.get_value())
                          .next_to(p_lab, RIGHT, buff=0.2))

        # --- Phase 1: fully polarized — one stable ellipse (P = 1) ------------
        cap = Tex(r"fully polarized: the ellipse holds still",
                  font_size=32, color=theme.POSITIVE).move_to(np.array([-3.4, -3.05, 0]))
        current = ellipse_of(states[0], theme.HIGHLIGHT, 4, 1.0)
        self.play(Create(current), FadeIn(cap), run_time=1.4)
        self.play(FadeIn(p_lab), FadeIn(p_num), run_time=0.8)
        self.wait(1.6)

        # --- Phase 2: it drifts — depolarization ------------------------------
        cap2 = Tex(r"it drifts --- \emph{depolarization}",
                   font_size=32, color=theme.NEGATIVE).move_to(cap.get_center())
        self.play(FadeOut(cap), FadeIn(cap2),
                  Create(surface), Create(incoming), run_time=1.0)
        self.play(FadeIn(scattered), FadeIn(cause), run_time=0.8)

        cloud = VGroup(current)
        self.add(cloud)
        for k in range(1, len(states)):
            current.set_stroke(color=theme.ACCENT_1, width=1.6, opacity=0.16)
            current = ellipse_of(states[k], theme.HIGHLIGHT, 4, 1.0)
            cloud.add(current)
            # P is red once the state is visibly depolarized.
            col = theme.POSITIVE if running_p[k] > 0.6 else (
                theme.HIGHLIGHT if running_p[k] > 0.25 else theme.NEGATIVE)
            p_lab.set_color(col)
            p_num.set_color(col)
            self.play(FadeIn(current), p_val.animate.set_value(running_p[k]),
                      run_time=0.16)

        self.wait(0.8)

        # --- What survives the drift ------------------------------------------
        jtext = MathTex(r"J = \langle \mathbf{E}\,\mathbf{E}^{\dagger}\rangle",
                        font_size=44, color=theme.FG).move_to(np.array([3.6, -2.35, 0]))
        ptext = Tex(r"$J$ averages the drift; $P$ measures it",
                    font_size=28, color=theme.MUTED).move_to(np.array([3.6, -3.05, 0]))
        self.play(FadeIn(jtext), FadeIn(ptext))
        self.wait(2.5)
