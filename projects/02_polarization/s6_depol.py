"""S6 — Random phase washes out correlations; degree of polarization P."""
import numpy as np
from manim import NumberPlane, Create, FadeIn, FadeOut, Text, UP, DOWN
from shared.scenes import BaseScene
from shared.em import CovarianceCloud
from shared import optics, theme


class S6Depolarization(BaseScene):
    def construct(self):
        title = self.pin_title("polarized vs unpolarized")
        plane = NumberPlane(x_range=[-4, 4], y_range=[-3, 3])
        self.play(Create(plane), FadeIn(title))

        # Fully polarized (P=1): tight ellipse.
        Jpol = optics.jones_to_coherence(np.array([1.4, 0.9j], dtype=complex))
        pol = CovarianceCloud.from_coherence(plane, Jpol, n=350)
        p_pol = optics.degree_of_polarization(Jpol)
        cap = Text(f"P = {p_pol:.2f}  (fully polarized)", font=theme.FONT,
                   font_size=theme.BODY_SIZE, color=theme.POSITIVE).to_edge(DOWN)
        self.play(FadeIn(pol), FadeIn(cap))
        self.wait(1.0)

        # Unpolarized (P=0): isotropic blob, J ∝ I.
        Junp = np.eye(2, dtype=complex) * 1.0
        unp = CovarianceCloud.from_coherence(plane, Junp, n=350)
        p_unp = optics.degree_of_polarization(Junp)
        cap2 = Text(f"P = {p_unp:.2f}  (unpolarized)", font=theme.FONT,
                    font_size=theme.BODY_SIZE, color=theme.NEGATIVE).to_edge(DOWN)
        self.play(FadeOut(pol), FadeIn(unp))
        self.play(FadeOut(cap), FadeIn(cap2))
        self.wait(1.5)
