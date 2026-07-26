"""S4 — We read it out with energy: the cross term is what survives.

A detector cannot follow E(t); it integrates the energy over a time long
compared with an optical cycle. Do that integral on E = Ex x + Ey y and the
square of the sum leaves a residual on top of the two intensities:

    I = <|E|^2> = Ix + Iy + 2 Re <Ex Ey*>

That residual is the correlation between the components -- and rearranging the
same identity for light sent through a 45-degree analyzer turns it into a
difference of measured intensities, which is how the invisible field becomes
measurable.

This is deliberately a math scene: an earlier cut staged it as a rotating
analyzer feeding a detector alongside a geometric (a+b)^2 square, and the
props competed with the algebra instead of carrying it. The transverse plane
on the left is kept only to recall the Ex/Ey decomposition from S3, in the
same colours.

Render with (from the repo root):

    uv run manim render projects/02_polarization/s4_energy.py S4Energy -pql
"""

from __future__ import annotations

from manim import (
    NumberPlane, Arrow, Tex, MathTex, VGroup, SurroundingRectangle,
    Create, FadeIn, FadeOut, Write, Indicate,
    UP, DOWN, LEFT, RIGHT,
)

from shared.scenes import BaseScene
from shared import theme


class S4Energy(BaseScene):
    def construct(self):
        title = self.pin_title("we read it out with energy")
        self.play(FadeIn(title))

        # --- Left: recall the (x, y) decomposition, in S3's colours ----------
        plane = NumberPlane(
            x_range=[-2.0, 2.0], y_range=[-2.0, 2.0],
            background_line_style={"stroke_color": theme.MUTED,
                                   "stroke_opacity": 0.18},
        ).scale(0.62).shift(LEFT * 4.6 + DOWN * 0.35)
        ex = Arrow(plane.c2p(0, 0), plane.c2p(1.5, 0), buff=0,
                   color=theme.ACCENT_1, stroke_width=5,
                   max_tip_length_to_length_ratio=0.25)
        ey = Arrow(plane.c2p(0, 0), plane.c2p(0, 1.1), buff=0,
                   color=theme.ACCENT_2, stroke_width=5,
                   max_tip_length_to_length_ratio=0.3)
        res = Arrow(plane.c2p(0, 0), plane.c2p(1.5, 1.1), buff=0,
                    color=theme.HIGHLIGHT, stroke_width=5,
                    max_tip_length_to_length_ratio=0.25)
        exl = MathTex("E_x", color=theme.ACCENT_1, font_size=30).next_to(
            ex, DOWN, buff=0.12)
        eyl = MathTex("E_y", color=theme.ACCENT_2, font_size=30).next_to(
            ey, LEFT, buff=0.12)
        recall = Tex(r"the same $E_x$, $E_y$", font_size=26,
                     color=theme.MUTED).next_to(plane, DOWN, buff=0.3)
        self.play(Create(plane), run_time=0.7)
        self.play(Create(ex), Create(ey), FadeIn(exl), FadeIn(eyl), run_time=0.8)
        self.play(Create(res), FadeIn(recall), run_time=0.6)

        # --- Right: what the detector actually computes ----------------------
        l1 = MathTex(r"I \;=\; \frac{1}{T}\int_0^{T}\!\big|\mathbf{E}(t)\big|^2 dt"
                     r"\;=\;\big\langle |\mathbf{E}|^2 \big\rangle",
                     font_size=34, color=theme.FG)
        l2 = MathTex(r"\mathbf{E} \;=\; E_x\,\hat{x} \;+\; E_y\,\hat{y}",
                     font_size=34, color=theme.FG)
        l3 = MathTex(r"\big|\mathbf{E}\big|^2 \;=\; |E_x|^2 + |E_y|^2"
                     r"\;+\; 2\,\mathrm{Re}\,\big(E_x E_y^{*}\big)",
                     font_size=34, color=theme.FG)
        l4 = MathTex(r"I \;=\; I_x + I_y \;+\;",
                     r"2\,\mathrm{Re}\big\langle E_x E_y^{*}\big\rangle",
                     font_size=34, color=theme.FG)

        block = VGroup(l1, l2, l3, l4).arrange(
            DOWN, buff=0.52, aligned_edge=LEFT).move_to(
            RIGHT * 2.4 + UP * 0.45)

        cap1 = Tex(r"a detector integrates the \emph{energy} over time",
                   font_size=28, color=theme.MUTED).next_to(l1, UP, buff=0.28)
        self.play(FadeIn(cap1), Write(l1), run_time=1.4)
        self.wait(1.0)
        self.play(FadeIn(l2), run_time=0.8)
        self.wait(0.8)
        self.play(Write(l3), run_time=1.4)
        self.wait(1.0)
        self.play(FadeIn(l4), run_time=0.9)
        self.wait(0.8)

        # --- The residual is the whole point ----------------------------------
        l4[1].set_color(theme.HIGHLIGHT)
        box = SurroundingRectangle(l4[1], color=theme.HIGHLIGHT,
                                   buff=0.14, corner_radius=0.08)
        resid = Tex(r"the \emph{residual}: a correlation between the components",
                    font_size=30, color=theme.HIGHLIGHT).next_to(
            block, DOWN, buff=0.55).align_to(block, LEFT)
        self.play(Indicate(l4[1], color=theme.HIGHLIGHT), Create(box))
        self.play(FadeIn(resid))
        self.wait(1.6)

        # --- And it is a difference of measured intensities --------------------
        meas = MathTex(r"2\,\mathrm{Re}\big\langle E_x E_y^{*}\big\rangle"
                       r"\;=\; 2 I_{45^\circ} - \big(I_x + I_y\big)",
                       font_size=34, color=theme.ACCENT_2).next_to(
            resid, DOWN, buff=0.5).align_to(block, LEFT)
        self.play(FadeIn(meas))
        self.wait(1.2)
        punch = Tex(r"invisible field $\rightarrow$ \emph{measurable} numbers",
                    font_size=34, color=theme.FG).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(punch))
        self.wait(2.5)
