"""S2 — The field is two phasors (our choice of basis).

What we KNOW: the electric field is transverse (perpendicular to propagation).
From that we DECIDE to pick an (x, y) basis and represent the field by two
orthogonal phasor components Ex and Ey.

A *definite* relationship between the two phasors is a *definite, real*
polarization state. Circular light (|Ex| = |Ey|, 90 deg out of phase) is fully
determined -- P = 1 -- not statistical. It is only too fast to watch directly
(S1); the statistics come later, from drift (S4).
"""

from __future__ import annotations

import numpy as np
from manim import (
    NumberPlane, Arrow, Circle, Tex, MathTex, VGroup, Create, FadeIn, FadeOut,
    Write, always_redraw, ValueTracker, RIGHT, UP, DOWN, LEFT,
)

from shared.scenes import BaseScene
from shared import theme


class S2Phasors(BaseScene):
    def construct(self):
        title = self.pin_title("the field is two phasors — our choice of basis")
        self.play(FadeIn(title))

        plane = NumberPlane(
            x_range=[-2.2, 2.2], y_range=[-2.2, 2.2],
            background_line_style={"stroke_color": theme.MUTED, "stroke_opacity": 0.2},
        ).scale(0.95)
        xlab = Tex("$x$", color=theme.FG, font_size=30).next_to(plane.c2p(2.2, 0), RIGHT, buff=0.08)
        ylab = Tex("$y$", color=theme.FG, font_size=30).next_to(plane.c2p(0, 2.2), UP, buff=0.08)
        self.play(Create(plane), FadeIn(xlab), FadeIn(ylab))

        # --- Part A: two orthogonal phasor components -> E --------------------
        ex = Arrow(plane.c2p(0, 0), plane.c2p(1.5, 0), buff=0, color=theme.ACCENT_1)
        ey = Arrow(plane.c2p(0, 0), plane.c2p(0, 1.0), buff=0, color=theme.ACCENT_2)
        e_res = Arrow(plane.c2p(0, 0), plane.c2p(1.5, 1.0), buff=0, color=theme.HIGHLIGHT)
        exl = MathTex("E_x", color=theme.ACCENT_1, font_size=32).next_to(ex, DOWN, buff=0.1)
        eyl = MathTex("E_y", color=theme.ACCENT_2, font_size=32).next_to(ey, LEFT, buff=0.1)

        setup = Tex(r"$\mathbf{E}$ is transverse $\Rightarrow$ we \emph{choose} $(x,y)$",
                    color=theme.MUTED, font_size=32).to_edge(DOWN, buff=1.15)
        rep = MathTex(r"\mathbf{E} = E_x\,\hat{x} + E_y\,\hat{y}", font_size=38).to_edge(DOWN, buff=0.55)
        rep.set_color(theme.FG)
        rep[0][2:4].set_color(theme.ACCENT_1)
        rep[0][6:8].set_color(theme.ACCENT_2)

        self.play(FadeIn(setup))
        self.play(Create(ex), FadeIn(exl))
        self.play(Create(ey), FadeIn(eyl))
        self.play(Create(e_res), Write(rep))
        self.wait(0.8)
        self.play(FadeOut(VGroup(ex, ey, e_res, exl, eyl, rep, setup)))

        # --- Part B: a definite relationship = a real, determined polarization -
        r = float(np.linalg.norm(plane.c2p(1.7, 0) - plane.c2p(0, 0)))
        circle = Circle(radius=r, color=theme.ACCENT_3, stroke_width=3).move_to(plane.c2p(0, 0))
        ang = ValueTracker(0.0)
        vec = always_redraw(lambda: Arrow(
            plane.c2p(0, 0),
            plane.c2p(1.7 * np.cos(ang.get_value()), 1.7 * np.sin(ang.get_value())),
            buff=0, color=theme.HIGHLIGHT))

        defn = Tex(r"a \emph{definite} relationship $=$ a definite polarization",
                   color=theme.FG, font_size=32).to_edge(DOWN, buff=1.15)
        circ = Tex(r"circular: $|E_x|=|E_y|$, $90^\circ$ out of phase $\;\Rightarrow\; P=1$",
                   color=theme.ACCENT_3, font_size=30).to_edge(DOWN, buff=0.6)
        self.play(FadeIn(defn), FadeIn(circ), Create(circle))
        self.add(vec)
        self.play(ang.animate.set_value(4 * np.pi), run_time=3.5)

        real = Tex(r"real \& fully determined --- a fast detector would track it exactly",
                   color=theme.HIGHLIGHT, font_size=30).to_edge(UP, buff=1.0)
        self.play(FadeIn(real))
        self.wait(1.2)
