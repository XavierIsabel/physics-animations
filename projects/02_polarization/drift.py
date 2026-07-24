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
    NumberPlane, Arrow, TracedPath, Tex, MathTex, VGroup, FadeIn, FadeOut,
    always_redraw, ValueTracker, rate_functions, UP, DOWN,
)

from shared.scenes import BaseScene
from shared import theme, optics


class Drift(BaseScene):
    def construct(self):
        title = self.pin_title("polarization is statistical only when the state drifts")
        plane = NumberPlane(
            x_range=[-3, 3], y_range=[-3, 3],
            background_line_style={"stroke_color": theme.MUTED, "stroke_opacity": 0.2},
        ).scale(0.9)
        self.play(FadeIn(title), FadeIn(plane))

        a, b = 1.9, 0.85          # a definite polarization ellipse (semi-axes)
        psi = ValueTracker(0.4)   # ellipse orientation (drifts)
        phasor = ValueTracker(0.0)

        def tip():
            th = phasor.get_value()
            px, py = a * np.cos(th), b * np.sin(th)
            c, s = np.cos(psi.get_value()), np.sin(psi.get_value())
            return plane.c2p(c * px - s * py, s * px + c * py)

        trace = TracedPath(tip, stroke_color=theme.ACCENT_1,
                           stroke_opacity=[0, 1], dissipating_time=2.2)
        vec = always_redraw(lambda: Arrow(plane.c2p(0, 0), tip(), buff=0, color=theme.HIGHLIGHT))
        self.add(trace, vec)

        # --- Phase 1: fully polarized -- the ellipse holds still (P = 1) ------
        cap = Tex(r"fully polarized: the ellipse holds still \; ($P=1$)",
                  color=theme.POSITIVE, font_size=34).to_edge(DOWN, buff=0.6)
        self.play(FadeIn(cap))
        self.play(phasor.animate.set_value(6 * np.pi), run_time=3,
                  rate_func=rate_functions.linear)

        # --- Phase 2: it drifts -- interaction with matter -> depolarization --
        cap2 = Tex(r"it drifts (scattering, rough surfaces) --- \emph{depolarization}",
                   color=theme.NEGATIVE, font_size=34).to_edge(DOWN, buff=0.6)
        self.play(FadeOut(cap), FadeIn(cap2))
        rng = np.random.default_rng(optics.SEED)
        for _ in range(26):
            self.play(psi.animate.increment_value(float(rng.normal() * 0.9)),
                      phasor.animate.increment_value(2 * np.pi),
                      run_time=0.22, rate_func=rate_functions.linear)

        # --- The statistical description -------------------------------------
        jtext = MathTex(r"J = \langle \mathbf{E}\,\mathbf{E}^{\dagger}\rangle",
                        color=theme.FG, font_size=44).to_edge(UP, buff=1.0).shift(UP * 0.0)
        ptext = Tex(r"averages over the drift; \; $P$ measures it:\; "
                    r"$1\;(\text{stable}) \to 0\;(\text{random})$",
                    color=theme.HIGHLIGHT, font_size=30).next_to(jtext, DOWN, buff=0.25)
        self.play(FadeIn(jtext), FadeIn(ptext))
        self.wait(1.5)
