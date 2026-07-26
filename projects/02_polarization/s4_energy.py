"""S4 — We read it out with energy: (a+b)^2 as an area.

A square-law detector measures energy -- the *square* of the field. And a square
of a sum decomposes geometrically: a square of side (a+b) tiles into a^2, b^2,
and two a*b rectangles. Those cross-term rectangles ARE the correlation between
the two components. Rotate the analyzer and the amber cross-term area grows and
shrinks -- the correlation, read out as measurable energy.
"""

from __future__ import annotations

import numpy as np
from manim import (
    Rectangle, Line, Arrow, Tex, VGroup,
    Create, FadeIn, always_redraw, ValueTracker, rate_functions,
    DEGREES, RIGHT, DOWN, LEFT,
)

from shared.scenes import BaseScene
from shared import theme


class S4Energy(BaseScene):
    def construct(self):
        title = self.pin_title("we read it out with energy")
        law = Tex(r"a detector measures \emph{energy} --- the square of the field",
                  font_size=34, color=theme.FG).next_to(title, DOWN, buff=0.15)
        self.play(FadeIn(title), FadeIn(law))

        A = 2.4
        t = ValueTracker(10 * DEGREES)          # analyzer angle: mixes the two components
        C = np.array([-5.0, -2.4, 0])           # bottom-left corner of the square

        def ab():
            return A * np.cos(t.get_value()), A * np.sin(t.get_value())

        def rect(w, h, cx, cy, color, op):
            return Rectangle(width=max(w, 1e-3), height=max(h, 1e-3),
                             stroke_color=theme.BG, stroke_width=1,
                             fill_color=color, fill_opacity=op).move_to(C + np.array([cx, cy, 0]))

        def square():
            a, b = ab()
            asq = rect(a, a, a / 2, a / 2, theme.ACCENT_1, 0.6)          # a^2
            bsq = rect(b, b, a + b / 2, a + b / 2, theme.ACCENT_2, 0.6)  # b^2
            ab1 = rect(b, a, a + b / 2, a / 2, theme.HIGHLIGHT, 0.55)    # a*b
            ab2 = rect(a, b, a / 2, a + b / 2, theme.HIGHLIGHT, 0.55)    # a*b
            return VGroup(asq, ab1, ab2, bsq)

        sq = always_redraw(square)
        self.play(Create(sq), run_time=1.2)

        # A rotating analyzer that sets how the two components combine.
        pol_c = np.array([3.2, 0.6, 0])
        beam = Arrow(pol_c + LEFT * 2.4, pol_c + LEFT * 0.6, buff=0, color=theme.ACCENT_1)
        analyzer = always_redraw(lambda: Line(
            pol_c + 0.7 * np.array([np.cos(t.get_value() + np.pi / 2),
                                    np.sin(t.get_value() + np.pi / 2), 0]),
            pol_c - 0.7 * np.array([np.cos(t.get_value() + np.pi / 2),
                                    np.sin(t.get_value() + np.pi / 2), 0]),
            color=theme.FG, stroke_width=6))
        det = Rectangle(width=0.6, height=0.9, color=theme.ACCENT_4,
                        fill_color=theme.ACCENT_4, fill_opacity=0.3).move_to(pol_c + RIGHT * 1.8)
        beam2 = Arrow(pol_c + RIGHT * 0.6, det.get_left(), buff=0, color=theme.HIGHLIGHT)
        self.play(Create(beam), Create(analyzer), Create(beam2), FadeIn(det))

        # Legend tying colors to intensities / correlation.
        leg = VGroup(
            self._legend_row(theme.ACCENT_1, r"$a^2 = I_x$"),
            self._legend_row(theme.ACCENT_2, r"$b^2 = I_y$"),
            self._legend_row(theme.HIGHLIGHT, r"$2ab = 2\,\mathrm{Re}\langle E_x E_y^{*}\rangle$"),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(det, DOWN, buff=0.9).shift(LEFT * 0.6)
        self.play(FadeIn(leg))

        # Rotate the analyzer: the amber cross-term area grows toward 45 deg.
        self.play(t.animate.set_value(45 * DEGREES), run_time=3, rate_func=rate_functions.smooth)
        punch = Tex(r"the cross term is the \emph{correlation} --- an area you can measure",
                    font_size=32, color=theme.HIGHLIGHT).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(punch))
        self.wait(1.5)

    def _legend_row(self, color, label):
        swatch = Rectangle(width=0.36, height=0.36, stroke_width=0,
                           fill_color=color, fill_opacity=0.7)
        txt = Tex(label, font_size=30, color=theme.FG).next_to(swatch, RIGHT, buff=0.2)
        return VGroup(swatch, txt)
