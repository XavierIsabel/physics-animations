"""S3 — We read the state out with energy.

We cannot follow E(t), but detectors are square-law: they measure energy
I = <|E|^2>. Energy is a square, so projecting the two components onto a
common axis and detecting produces a cross term,

    |a + b|^2 = |a|^2 + |b|^2 + 2 Re(a b*),

and that cross term IS the correlation between Ex and Ey. A 45-degree polarizer
gives  I(45) = 1/2 (Ix + Iy) + Re<Ex Ey*>, so the correlation is just a
difference of measured intensities (this is Stokes polarimetry). It works even
for a perfectly definite state -- it is how we read the state out.
"""

from __future__ import annotations

from manim import (
    Tex, MathTex, VGroup, Line, Rectangle, Arrow, Create, FadeIn, FadeOut,
    Write, Indicate, RIGHT, DOWN, UP, LEFT, DEGREES,
)

from shared.scenes import BaseScene
from shared import theme


class S3Energy(BaseScene):
    def construct(self):
        title = self.pin_title("we read it out with energy")
        self.play(FadeIn(title))

        # Square-law detector: measures energy, not the field.
        law = MathTex(r"\text{detector: } \; I = \langle |E|^2\rangle",
                      font_size=44, color=theme.FG).to_edge(UP, buff=1.2)
        self.play(Write(law))

        # Schematic: beam -> 45-degree polarizer -> detector.
        beam = Arrow(LEFT * 5.2, LEFT * 2.6, buff=0, color=theme.ACCENT_1)
        pol = Line(DOWN * 0.7, UP * 0.7, color=theme.FG, stroke_width=6).rotate(45 * DEGREES)
        pol.move_to(LEFT * 2.2)
        pol_lab = Tex(r"$45^\circ$ polarizer", font_size=28, color=theme.MUTED).next_to(pol, DOWN, buff=0.3)
        det = Rectangle(width=0.7, height=1.0, color=theme.ACCENT_4,
                        fill_color=theme.ACCENT_4, fill_opacity=0.3).move_to(LEFT * 0.2)
        det_lab = Tex(r"detector", font_size=28, color=theme.MUTED).next_to(det, DOWN, buff=0.3)
        beam2 = Arrow(LEFT * 1.9, det.get_left(), buff=0, color=theme.HIGHLIGHT)
        schematic = VGroup(beam, pol, pol_lab, det, beam2, det_lab).shift(UP * 0.2)
        self.play(Create(beam), Create(pol), FadeIn(pol_lab))
        self.play(Create(beam2), FadeIn(det), FadeIn(det_lab))
        self.wait(0.3)

        # The projection and its cross term.
        proj = MathTex(r"E_{45} = \tfrac{1}{\sqrt2}(E_x + E_y)", font_size=38)
        proj.set_color(theme.FG).next_to(schematic, DOWN, buff=0.6).shift(RIGHT * 2.5)
        self.play(Write(proj))

        expand = MathTex(
            r"I_{45} = \tfrac12(I_x + I_y) + ", r"\mathrm{Re}\langle E_x E_y^{*}\rangle",
            font_size=40,
        ).next_to(proj, DOWN, buff=0.5).align_to(proj, LEFT)
        expand[0].set_color(theme.FG)
        expand[1].set_color(theme.HIGHLIGHT)
        self.play(Write(expand))
        self.play(Indicate(expand[1], color=theme.HIGHLIGHT, scale_factor=1.15))

        result = MathTex(
            r"\mathrm{Re}\langle E_x E_y^{*}\rangle = I_{45} - \tfrac12(I_x+I_y)",
            font_size=40, color=theme.HIGHLIGHT,
        ).next_to(expand, DOWN, buff=0.5).align_to(expand, LEFT)
        note = Tex(r"the correlation is a \emph{difference of intensities}",
                   font_size=30, color=theme.MUTED).next_to(result, DOWN, buff=0.35).align_to(result, LEFT)
        self.play(Write(result))
        self.play(FadeIn(note))
        self.wait(1.5)
