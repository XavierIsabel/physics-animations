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
        title = self.pin_title("How Do We Measure Polarization?")
        self.play(FadeIn(title))

        # --- Left: recall the (x, y) decomposition, in S3's colours ----------
        plane = NumberPlane(
            x_range=[-2.0, 2.0], y_range=[-2.0, 2.0],
            background_line_style={"stroke_color": theme.MUTED,
                                   "stroke_opacity": 0.18},
        ).scale(0.62).shift(LEFT * 4.45)
        ex = Arrow(plane.c2p(0, 0), plane.c2p(1.5, 0), buff=0,
                   color=theme.ACCENT_1, stroke_width=5,
                   max_tip_length_to_length_ratio=0.25)
        ey = Arrow(plane.c2p(0, 0), plane.c2p(0, 1.1), buff=0,
                   color=theme.ACCENT_2, stroke_width=5,
                   max_tip_length_to_length_ratio=0.3)
        res = Arrow(plane.c2p(0, 0), plane.c2p(1.5, 1.1), buff=0,
                    color=theme.HIGHLIGHT, stroke_width=5,
                    max_tip_length_to_length_ratio=0.25)
        exl = MathTex("E_x", color=theme.ACCENT_1, font_size=theme.MATH_LABEL_SIZE).next_to(
            ex, DOWN, buff=0.12)
        eyl = MathTex("E_y", color=theme.ACCENT_2, font_size=theme.MATH_LABEL_SIZE).next_to(
            ey, LEFT, buff=0.12)
        recall = self.annotation("The same Ex and Ey",
                                 column=(0, 4)).set_y(plane.get_bottom()[1] - 0.3)
        self.play(Create(plane), run_time=0.94)
        self.play(Create(ex), Create(ey), FadeIn(exl), FadeIn(eyl), run_time=1.08)
        self.play(Create(res), FadeIn(recall), run_time=0.81)

        # --- Beat 1: the total energy is blind --------------------------------
        l1 = MathTex(r"I \;=\; \frac{1}{T}\int_0^{T}\!\big|\mathbf{E}(t)\big|^2 dt"
                     r"\;=\;\big\langle |\mathbf{E}|^2 \big\rangle",
                     font_size=theme.MATH_SIZE, color=theme.FG)
        l2 = MathTex(r"\mathbf{E} \;=\; E_x\,\hat{x} \;+\; E_y\,\hat{y}",
                     font_size=theme.MATH_SIZE, color=theme.FG)
        l3 = MathTex(r"\big\langle |\mathbf{E}|^2 \big\rangle \;=\; I_x + I_y",
                     font_size=theme.MATH_SIZE, color=theme.FG)

        block = VGroup(l1, l2, l3).arrange(
            DOWN, buff=0.6, aligned_edge=LEFT).set_x(1.7).set_y(0.35)
        # Anchored to the whole block, whose centre is the screen centre, so
        # the caption is genuinely centred rather than centred on whichever
        # equation happens to be the widest.
        # Three bands: title + caption across the top, plane and maths side by
        # side through the middle, takeaway across the bottom. The captions are
        # subtitles spanning the frame, so they stay screen-centred even though
        # the maths sits right of centre to balance the plane on the left.
        # Before this the content all crowded the top half and the lower third
        # of the frame was dead.
        cap1 = self.caption("A detector integrates the energy over time"
                            ).next_to(title, DOWN, buff=0.32)

        self.play(FadeIn(cap1), Write(l1), run_time=1.89)
        self.wait(4.22)
        self.play(FadeIn(l2), run_time=1.08)
        self.wait(3.52)
        self.play(Write(l3), run_time=1.62)
        # x and y are orthogonal, so the cross term is simply not there.
        # Centred on the free right-hand column rather than left-aligned to the
        # block: left-aligned, this line runs off the frame.
        blind = self.conclusion(
            "No cross term: the total energy\nis blind to the correlation",
            color=theme.NEGATIVE)
        self.play(FadeIn(blind))
        self.wait(9.15)

        # --- Beat 2: so mix them — project onto a rotated direction -----------
        self.play(FadeOut(cap1), FadeOut(l1), FadeOut(l2), FadeOut(l3),
                  FadeOut(blind), run_time=1.08)

        # The analyzer direction, drawn in the plane as a geometric object.
        u = Arrow(plane.c2p(0, 0), plane.c2p(1.35, 1.35), buff=0,
                  color=theme.ACCENT_5, stroke_width=5,
                  max_tip_length_to_length_ratio=0.25)
        ul = MathTex(r"\hat{u}_\theta", color=theme.ACCENT_5,
                     font_size=theme.MATH_LABEL_SIZE).next_to(u.get_end(), UP, buff=0.1)
        pol_lab = self.annotation("A polarizer's axis", color=theme.ACCENT_5,
                                  column=(0, 4)).move_to(recall)
        self.play(FadeIn(u), FadeIn(ul), FadeOut(recall), FadeIn(pol_lab),
                  run_time=0.94)

        m1 = MathTex(r"\hat{u}_\theta \;=\; \cos\theta\,\hat{x} + \sin\theta\,\hat{y}",
                     font_size=theme.MATH_SIZE, color=theme.ACCENT_5)
        m2 = MathTex(r"E_\theta \;=\; \mathbf{E}\cdot\hat{u}_\theta"
                     r"\;=\; E_x\cos\theta + E_y\sin\theta",
                     font_size=theme.MATH_SIZE, color=theme.FG)
        # Split across two lines rather than one long one: as a single line it
        # reached far enough left to sit on top of the transverse plane, and
        # splitting also lets the cross term arrive as its own beat.
        m3 = MathTex(r"I(\theta) \;=\; I_x\cos^2\theta + I_y\sin^2\theta",
                     font_size=theme.MATH_SIZE, color=theme.FG)
        m4 = MathTex(r"+\;2\cos\theta\sin\theta\,"
                     r"\mathrm{Re}\big\langle E_x E_y^{*}\big\rangle",
                     font_size=theme.MATH_SIZE, color=theme.FG)
        mblock = VGroup(m1, m2, m3, m4).arrange(
            DOWN, buff=0.5, aligned_edge=LEFT).set_x(1.7).set_y(0.1)
        cap2 = self.caption(
            "Project onto û, which is exactly what a polarizer does"
            ).next_to(title, DOWN, buff=0.32)

        self.play(FadeIn(cap2), FadeIn(m1), run_time=1.22)
        self.wait(3.17)
        self.play(FadeIn(m2), run_time=1.22)
        self.wait(3.17)
        self.play(Write(m3), run_time=1.89)
        self.wait(2.4)

        m4.set_color(theme.HIGHLIGHT)
        box = SurroundingRectangle(m4, color=theme.HIGHLIGHT,
                                   buff=0.13, corner_radius=0.08)
        self.play(Write(m4), run_time=1.5)
        self.play(Indicate(m4, color=theme.HIGHLIGHT), Create(box))
        self.wait(6.0)

        punch = self.conclusion("The invisible field becomes measurable numbers")
        self.play(FadeIn(punch))
        self.wait(8.8)
