"""S4 — We read it out with energy: you have to mix the components first.

A detector cannot follow E(t); it integrates the energy over a time long
compared with an optical cycle. Do that integral on E = Ex x + Ey y and --
this is the point of the scene -- NOTHING survives but the two intensities:

    <|E|^2> = Ix + Iy          (x and y are orthogonal: no cross term)

The total energy is blind to the correlation. To see it you must *mix* the two
components, i.e. project onto a direction that is not one of the basis vectors
-- which is precisely what a polarizer does: u_t is its transmission axis, and
I(t) is what the detector behind it reads.

    u_t = cos(t) x + sin(t) y
    I(t) = Ix cos^2(t) + Iy sin^2(t) + 2 cos(t) sin(t) Re<Ex Ey*>

At 45 degrees that rearranges to 2 Re<Ex Ey*> = 2 I_45 - (Ix + Iy): the
correlation as a difference of measured intensities.

An earlier cut of this scene wrote |E|^2 = |Ex|^2 + |Ey|^2 + 2 Re(Ex Ey*),
which is simply false for orthogonal components -- and it inverted the lesson,
because the whole reason an analyzer is needed is that the cross term is
absent until you rotate the basis.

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

        # --- Beat 1: the total energy is blind --------------------------------
        l1 = MathTex(r"I \;=\; \frac{1}{T}\int_0^{T}\!\big|\mathbf{E}(t)\big|^2 dt"
                     r"\;=\;\big\langle |\mathbf{E}|^2 \big\rangle",
                     font_size=34, color=theme.FG)
        l2 = MathTex(r"\mathbf{E} \;=\; E_x\,\hat{x} \;+\; E_y\,\hat{y}",
                     font_size=34, color=theme.FG)
        l3 = MathTex(r"\big\langle |\mathbf{E}|^2 \big\rangle \;=\; I_x + I_y",
                     font_size=38, color=theme.FG)

        block = VGroup(l1, l2, l3).arrange(
            DOWN, buff=0.6, aligned_edge=LEFT).move_to(RIGHT * 2.3 + UP * 0.75)
        cap1 = Tex(r"a detector integrates the \emph{energy} over time",
                   font_size=28, color=theme.MUTED).next_to(l1, UP, buff=0.28)

        self.play(FadeIn(cap1), Write(l1), run_time=1.4)
        self.wait(1.2)
        self.play(FadeIn(l2), run_time=0.8)
        self.wait(1.0)
        self.play(Write(l3), run_time=1.2)
        # x and y are orthogonal, so the cross term is simply not there.
        # Centred on the free right-hand column rather than left-aligned to the
        # block: left-aligned, this line runs off the frame.
        blind = Tex(r"no cross term ($\hat{x}\perp\hat{y}$) --- the \emph{total}\\"
                    r"energy is blind to the correlation",
                    font_size=30, color=theme.NEGATIVE).next_to(
            block, DOWN, buff=0.7).set_x(2.0)
        self.play(FadeIn(blind))
        self.wait(2.6)

        # --- Beat 2: so mix them — project onto a rotated direction -----------
        self.play(FadeOut(cap1), FadeOut(l1), FadeOut(l2), FadeOut(l3),
                  FadeOut(blind), run_time=0.8)

        # The analyzer direction, drawn in the plane as a geometric object.
        u = Arrow(plane.c2p(0, 0), plane.c2p(1.35, 1.35), buff=0,
                  color=theme.ACCENT_5, stroke_width=5,
                  max_tip_length_to_length_ratio=0.25)
        ul = MathTex(r"\hat{u}_\theta", color=theme.ACCENT_5,
                     font_size=30).next_to(u.get_end(), UP, buff=0.1)
        pol_lab = Tex(r"a polarizer's axis", font_size=24,
                      color=theme.ACCENT_5).next_to(plane, DOWN, buff=0.72)
        self.play(FadeIn(u), FadeIn(ul), FadeIn(pol_lab), run_time=0.7)

        m1 = MathTex(r"\hat{u}_\theta \;=\; \cos\theta\,\hat{x} + \sin\theta\,\hat{y}",
                     font_size=34, color=theme.ACCENT_5)
        m2 = MathTex(r"E_\theta \;=\; \mathbf{E}\cdot\hat{u}_\theta"
                     r"\;=\; E_x\cos\theta + E_y\sin\theta",
                     font_size=34, color=theme.FG)
        m3 = MathTex(r"I(\theta) \;=\; I_x\cos^2\theta + I_y\sin^2\theta \;+\;",
                     r"2\cos\theta\sin\theta\,\mathrm{Re}\big\langle E_x E_y^{*}\big\rangle",
                     font_size=32, color=theme.FG)
        mblock = VGroup(m1, m2, m3).arrange(
            DOWN, buff=0.55, aligned_edge=LEFT).move_to(RIGHT * 2.1 + UP * 0.9)
        cap2 = Tex(r"so \emph{mix} them: project onto $\hat{u}_\theta$ ---\\"
                   r"which is exactly what a \emph{polarizer} does",
                   font_size=28, color=theme.MUTED).next_to(m1, UP, buff=0.28)

        self.play(FadeIn(cap2), FadeIn(m1), run_time=0.9)
        self.wait(0.9)
        self.play(FadeIn(m2), run_time=0.9)
        self.wait(0.9)
        self.play(Write(m3), run_time=1.4)
        self.wait(0.8)

        m3[1].set_color(theme.HIGHLIGHT)
        box = SurroundingRectangle(m3[1], color=theme.HIGHLIGHT,
                                   buff=0.13, corner_radius=0.08)
        resid = Tex(r"\emph{there} it is --- the correlation between the components",
                    font_size=30, color=theme.HIGHLIGHT).next_to(
            mblock, DOWN, buff=0.6).align_to(mblock, LEFT)
        self.play(Indicate(m3[1], color=theme.HIGHLIGHT), Create(box))
        self.play(FadeIn(resid))
        self.wait(1.8)

        # --- Beat 3: at 45 degrees it is a difference of measured intensities --
        meas = MathTex(r"\theta = 45^\circ:\quad"
                       r"2\,\mathrm{Re}\big\langle E_x E_y^{*}\big\rangle"
                       r"\;=\; 2 I_{45^\circ} - \big(I_x + I_y\big)",
                       font_size=34, color=theme.ACCENT_2).next_to(
            resid, DOWN, buff=0.5).align_to(mblock, LEFT)
        self.play(FadeIn(meas))
        self.wait(1.6)
        punch = Tex(r"invisible field $\rightarrow$ \emph{measurable} numbers",
                    font_size=34, color=theme.FG).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(punch))
        self.wait(2.5)
