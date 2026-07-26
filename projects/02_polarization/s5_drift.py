"""S? — Polarization becomes statistical only when the state drifts.

A definite polarization ellipse is deterministic (P = 1). Light becomes a
statistical object when that ellipse drifts unpredictably over time -- which is
exactly what happens when light interacts with matter (scattering, rough
surfaces, birefringent grains): depolarization.

The coherence matrix J = <E E^dagger> averages over the drift, and the degree
of polarization P measures it: no drift -> P = 1 (fully polarized); fully random
drift -> J proportional to I, P = 0 (unpolarized).
"""

from __future__ import annotations

import numpy as np
from manim import (
    NumberPlane, Dot, ParametricFunction, Tex, MathTex, VGroup, FadeIn, FadeOut,
    always_redraw, ValueTracker, rate_functions, UP, DOWN,
)

from shared.scenes import BaseScene
from shared import theme, optics


class S5Drift(BaseScene):
    def construct(self):
        title = self.pin_title("polarization is statistical only when the state drifts")
        plane = NumberPlane(
            x_range=[-3, 3], y_range=[-3, 3],
            background_line_style={"stroke_color": theme.MUTED, "stroke_opacity": 0.2},
        ).scale(0.9)
        self.play(FadeIn(title), FadeIn(plane))

        a, b = 1.9, 0.8           # a definite polarization ellipse (semi-axes)
        psi = ValueTracker(0.5)   # its orientation -- this is what drifts

        def point(theta, orient):
            px, py = a * np.cos(theta), b * np.sin(theta)
            c, s = np.cos(orient), np.sin(orient)
            return plane.c2p(c * px - s * py, s * px + c * py)

        # The bright "current" ellipse (reorients as psi drifts).
        ell = always_redraw(lambda: ParametricFunction(
            lambda th: point(th, psi.get_value()),
            t_range=[0, 2 * np.pi, 0.05], color=theme.HIGHLIGHT, stroke_width=4))

        cloud = VGroup()  # accumulated samples of where the field has been

        def ring(orient, opacity):
            ths = np.linspace(0, 2 * np.pi, 90, endpoint=False)
            return VGroup(*[Dot(point(t, orient), radius=0.02, color=theme.ACCENT_1,
                                fill_opacity=opacity) for t in ths])

        self.add(cloud, ell)

        # --- Phase 1: fully polarized -- one stable ellipse (P = 1) ----------
        cap = Tex(r"fully polarized: the ellipse holds still \; ($P=1$)",
                  color=theme.POSITIVE, font_size=34).to_edge(DOWN, buff=0.55)
        self.play(FadeIn(cap))
        stable = ring(psi.get_value(), 0.5)
        cloud.add(stable)
        self.play(FadeIn(stable), run_time=1.5)
        self.wait(0.4)

        # --- Phase 2: it drifts -- interaction with matter -> depolarization -
        cap2 = Tex(r"it drifts (scattering, rough surfaces) --- \emph{depolarization}",
                   color=theme.NEGATIVE, font_size=34).to_edge(DOWN, buff=0.55)
        self.play(FadeOut(cap), FadeIn(cap2))
        stable.set_fill(opacity=0.18)  # fade the first ellipse into the crowd

        rng = np.random.default_rng(optics.SEED)
        orient = psi.get_value()
        for _ in range(26):
            orient += float(rng.normal() * 0.9)
            new = ring(orient, 0.16)
            cloud.add(new)
            self.play(psi.animate.set_value(orient), FadeIn(new),
                      run_time=0.18, rate_func=rate_functions.linear)

        # --- The statistical description -------------------------------------
        jtext = MathTex(r"J = \langle \mathbf{E}\,\mathbf{E}^{\dagger}\rangle",
                        color=theme.FG, font_size=42).to_edge(UP, buff=0.95)
        ptext = Tex(r"averages the drift; \; $P$ measures it: "
                    r"$\;1\,(\text{stable}) \to 0\,(\text{random})$",
                    color=theme.HIGHLIGHT, font_size=30).next_to(jtext, DOWN, buff=0.2)
        self.play(FadeOut(ell), FadeIn(jtext), FadeIn(ptext))
        self.wait(1.5)
