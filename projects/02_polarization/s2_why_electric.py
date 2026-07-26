"""S? — Why the electric field (and not the magnetic one)?

The wave carries both E and B. We describe polarization with E because:

  * Matter responds to E. The Lorentz force on a charge is F = q(E + v x B);
    for bound charges v << c, so the magnetic part is smaller by ~v/c.
  * B is harder to measure directly.

For a plane wave in vacuum, B = (k_hat x E)/c, so B's polarization is just E's
rotated 90 deg -- identical information. This is NOT universal: in a medium the
constitutive relations D = eps E, B = mu H apply, and in magnetic / magneto-optic
materials mu is a tensor (B and H not parallel). Then E and B decouple, effects
like Faraday rotation appear, and magnetic polarization becomes its own subject.
"""

from __future__ import annotations

from manim import (
    Tex, MathTex, VGroup, Create, FadeIn, FadeOut, Write, Indicate,
    SurroundingRectangle, UP, DOWN,
)

from shared.scenes import BaseScene
from shared import theme


class S2WhyElectric(BaseScene):
    def construct(self):
        title = self.pin_title("why the electric field, not the magnetic one?")
        self.play(FadeIn(title))

        # Matter responds to E: the Lorentz force, magnetic part ~ v/c smaller.
        lorentz = MathTex(
            r"\mathbf{F} = q\big(\mathbf{E} + ", r"\mathbf{v}\times\mathbf{B}", r"\big)",
            font_size=52,
        ).shift(UP * 1.6)
        lorentz[0].set_color(theme.FG)
        lorentz[1].set_color(theme.ACCENT_3)
        lorentz[2].set_color(theme.FG)
        self.play(Write(lorentz))

        small = MathTex(r"\frac{|\mathbf{v}\times\mathbf{B}|}{|\mathbf{E}|}\sim \frac{v}{c}\ll 1"
                        r"\quad(\text{bound charges: } v\ll c)",
                        font_size=38, color=theme.MUTED).next_to(lorentz, DOWN, buff=0.5)
        self.play(Indicate(lorentz[1], color=theme.ACCENT_3), FadeIn(small))
        resp = Tex(r"matter responds to $\mathbf{E}$ --- and $\mathbf{B}$ is harder to measure",
                   font_size=36, color=theme.FG).next_to(small, DOWN, buff=0.55)
        self.play(FadeIn(resp))
        self.wait(0.8)
        self.play(FadeOut(VGroup(lorentz, small, resp)))

        # Plane wave: B is a rotated copy of E -> same polarization info.
        plane = MathTex(r"\text{plane wave:}\quad \mathbf{B} = \tfrac{1}{c}\,\hat{\mathbf{k}}\times\mathbf{E}",
                        font_size=46, color=theme.FG).shift(UP * 1.4)
        same = Tex(r"$\Rightarrow$ B's polarization is E's, rotated $90^\circ$ --- \emph{identical information}",
                   font_size=34, color=theme.ACCENT_2).next_to(plane, DOWN, buff=0.5)
        box = SurroundingRectangle(VGroup(plane, same), color=theme.ACCENT_2, buff=0.3, corner_radius=0.1)
        self.play(Write(plane), FadeIn(same), Create(box))
        self.wait(0.6)

        # ...but not in a medium: magneto-optics, Faraday rotation.
        caveat = Tex(
            r"in a medium ($\mathbf{D}=\varepsilon\mathbf{E}$, $\mathbf{B}=\mu\mathbf{H}$, "
            r"$\mu$ a tensor):",
            font_size=34, color=theme.FG).next_to(box, DOWN, buff=0.7)
        caveat2 = Tex(r"E and B decouple --- Faraday rotation, magneto-optics --- "
                      r"magnetic polarization is its own subject",
                      font_size=30, color=theme.HIGHLIGHT).next_to(caveat, DOWN, buff=0.25)
        self.play(FadeIn(caveat))
        self.play(FadeIn(caveat2))
        self.wait(1.5)
