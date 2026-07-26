"""S2 — Why the electric field: a charge in matter is driven by E.

The wave's electric field shoves a charge back and forth (a big oscillation);
the magnetic force q v x B is a tiny perpendicular twitch, smaller by ~v/c. So
matter responds to E. For a plane wave B is just E rotated 90 degrees -- the same
polarization information -- but in a magnetic medium (mu a tensor) E and B
decouple and effects like Faraday rotation appear.
"""

from __future__ import annotations

import numpy as np
from manim import (
    Dot, Arrow, DoubleArrow, Tex, MathTex, VGroup, Ellipse,
    Create, FadeIn, FadeOut, always_redraw, ValueTracker, rate_functions,
    UP, DOWN, LEFT, RIGHT,
)

from shared.scenes import BaseScene
from shared import theme


class S2WhyElectric(BaseScene):
    def construct(self):
        title = self.pin_title("why the electric field, not the magnetic one?")
        self.play(FadeIn(title))

        # --- A charge driven by E (big) vs the magnetic twitch (tiny) --------
        base = LEFT * 3.2
        phase = ValueTracker(0.0)
        amp = 1.3

        def y():
            return amp * np.sin(phase.get_value())

        axis = DoubleArrow(base + DOWN * 1.7, base + UP * 1.7, buff=0,
                           color=theme.ACCENT_1, stroke_width=3)
        efield = MathTex(r"\mathbf{E}", color=theme.ACCENT_1, font_size=40).next_to(axis, UP, buff=0.15)
        electron = always_redraw(lambda: Dot(base + UP * y(), radius=0.18, color=theme.NEGATIVE))
        sign = always_redraw(lambda: MathTex("-", color=theme.BG, font_size=30).move_to(base + UP * y()))
        eforce = always_redraw(lambda: Arrow(
            base + UP * y(), base + UP * y() + UP * (0.9 * np.cos(phase.get_value())),
            buff=0, color=theme.ACCENT_1, stroke_width=6))
        bforce = always_redraw(lambda: Arrow(
            base + UP * y(), base + UP * y() + RIGHT * (0.18 * np.cos(phase.get_value())),
            buff=0, color=theme.HIGHLIGHT, stroke_width=3))

        self.play(Create(axis), FadeIn(efield))
        self.add(electron, sign, eforce, bforce)
        blab = MathTex(r"q\,\mathbf{v}\times\mathbf{B}\sim \tfrac{v}{c}\;(\text{tiny})",
                       color=theme.HIGHLIGHT, font_size=28).next_to(base, DOWN, buff=2.0)
        self.play(FadeIn(blab))
        self.play(phase.animate.set_value(6 * np.pi), run_time=4, rate_func=rate_functions.linear)
        drive = Tex(r"matter is driven by $\mathbf{E}$", color=theme.FG, font_size=34).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(drive))
        self.wait(0.6)
        self.play(FadeOut(VGroup(axis, efield, blab, drive)),
                  FadeOut(electron), FadeOut(sign), FadeOut(eforce), FadeOut(bforce))

        # --- Plane wave: B is E's 90-degree twin (same info) ------------------
        c = LEFT * 1.5 + UP * 0.2
        earrow = Arrow(c, c + UP * 1.3, buff=0, color=theme.ACCENT_1)
        barrow = Arrow(c, c + RIGHT * 1.3, buff=0, color=theme.ACCENT_3)
        el = MathTex(r"\mathbf{E}", color=theme.ACCENT_1).next_to(earrow, UP, buff=0.1)
        bl = MathTex(r"\mathbf{B}", color=theme.ACCENT_3).next_to(barrow, RIGHT, buff=0.1)
        twin = Tex(r"plane wave: $\mathbf{B}=\tfrac1c\,\hat{\mathbf{k}}\times\mathbf{E}$ --- same information",
                   color=theme.ACCENT_2, font_size=32).next_to(c, DOWN, buff=1.8)
        self.play(Create(earrow), Create(barrow), FadeIn(el), FadeIn(bl))
        self.play(FadeIn(twin))
        self.wait(0.6)

        # --- Caveat: in a magnetic medium they decouple (Faraday rotation) ----
        caveat = Tex(r"but in a magnetic medium ($\mu$ a tensor): "
                     r"$\mathbf{E}$, $\mathbf{B}$ decouple --- Faraday rotation",
                     color=theme.HIGHLIGHT, font_size=30).to_edge(DOWN, buff=0.4)
        rot = ValueTracker(0.0)
        far = always_redraw(lambda: Ellipse(width=1.4, height=0.6, color=theme.HIGHLIGHT,
                                             stroke_width=3).move_to(RIGHT * 4.0 + UP * 0.3)
                            .rotate(rot.get_value()))
        self.play(FadeIn(caveat), FadeIn(far))
        self.play(rot.animate.set_value(np.pi), run_time=2.5, rate_func=rate_functions.linear)
        self.wait(1.0)
