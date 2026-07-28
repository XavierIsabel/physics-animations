"""Ep4 S6 — Let each entry connect two points: J -> W, and back again.

Two points ride on the beam with a correlation link between them. The 2x2
matrix hovering over the pair is the cross-spectral density W: every entry now
connects r1 to r2 rather than living at a single point. Wolf's degree of
coherence eta reads out live as the points move -- the closer they are, the
better they march together. Slide r2 onto r1 and the link folds to a point:
W collapses back into the coherence matrix J we started with.

Episode 4 of the series (see SERIES-PLAN.md). Numbering is gapped on purpose:
scenes 2-4 belong before this one and scene 7 (why it matters) after.

Render with (from the repo root):

    uv run manim render projects/03_coherence/s6_unified.py S6Unified -pql
"""

from __future__ import annotations

import numpy as np
from manim import (
    Create, FadeIn, FadeOut, Transform, Tex, MathTex, Matrix,
    Dot, Circle, Rectangle, Line, ArcBetweenPoints, DecimalNumber,
    always_redraw, ValueTracker, rate_functions,
    UP, DOWN, LEFT, RIGHT,
)

from shared.scenes import BaseScene
from shared import theme


# eta is NOT computed from a simulated field here -- it is the Gaussian
# Schell-model form |mu(r1,r2)| = exp(-(r1-r2)^2 / delta^2) evaluated directly.
# That is the right functional form for a GSM beam and is monotonic, so it
# reads cleanly as a "how aligned are these two points" dial, but unlike S5's
# P (which is measured off the simulated ensemble) this number is asserted,
# not derived. Said plainly so nobody mistakes it for a computation.
COH_LENGTH = 4.5

X1 = -3.4          # r1 sits still
BEAM_Y = 0.15


class S6Unified(BaseScene):
    def construct(self):
        title = self.pin_title("What Connects Polarization and Coherence?")
        defn = MathTex(r"W_{ij}(\mathbf{r}_1,\mathbf{r}_2,\omega)"
                       r"=\langle E_i^{*}(\mathbf{r}_1)\,E_j(\mathbf{r}_2)\rangle",
                       font_size=theme.MATH_LABEL_SIZE, color=theme.MUTED).next_to(title, DOWN, buff=0.25)
        self.play(FadeIn(title))
        self.play(FadeIn(defn))

        # --- The beam the two points live on ----------------------------------
        beam = Rectangle(width=12.6, height=1.1, stroke_width=0,
                         fill_color=theme.ACCENT_1, fill_opacity=0.07)
        beam.move_to(UP * BEAM_Y)
        axis = Line(LEFT * 6.3 + UP * BEAM_Y, RIGHT * 6.3 + UP * BEAM_Y,
                    color=theme.MUTED, stroke_width=1, stroke_opacity=0.3)
        self.play(FadeIn(beam), Create(axis), run_time=1.24)

        x2 = ValueTracker(3.4)

        def p1():
            return np.array([X1, BEAM_Y, 0])

        def p2():
            return np.array([x2.get_value(), BEAM_Y, 0])

        def sep():
            return abs(x2.get_value() - X1)

        def eta():
            return float(np.exp(-(sep() / COH_LENGTH) ** 2))

        d1 = Dot(p1(), radius=0.09, color=theme.ACCENT_1)
        d2 = always_redraw(lambda: Dot(p2(), radius=0.09, color=theme.ACCENT_2))
        l1 = MathTex(r"\mathbf{r}_1", font_size=theme.MATH_LABEL_SIZE,
                     color=theme.ACCENT_1).next_to(d1, DOWN, buff=0.25)
        l2 = always_redraw(lambda: MathTex(r"\mathbf{r}_2", font_size=theme.MATH_LABEL_SIZE,
                                           color=theme.ACCENT_2)
                           .move_to(p2() + DOWN * 0.45))
        self.play(FadeIn(d1), FadeIn(l1), run_time=0.75)
        self.add(d2, l2)
        self.wait(0.62)

        # --- The correlation link: brighter the better the two points agree ---
        def link():
            if sep() < 0.09:                       # degenerate: the pair merged
                return Circle(radius=0.22, color=theme.HIGHLIGHT,
                              stroke_width=5).move_to(p1())
            e = eta()
            return ArcBetweenPoints(p1(), p2(), angle=-0.75,
                                    color=theme.HIGHLIGHT,
                                    stroke_width=2 + 6 * e,
                                    stroke_opacity=0.25 + 0.75 * e)

        arc = always_redraw(link)
        self.add(arc)
        self.wait(1.23)

        # --- The 2x2 W matrix rides above the pair ----------------------------
        Wmat = Matrix([[r"W_{xx}", r"W_{xy}"], [r"W_{yx}", r"W_{yy}"]], h_buff=1.6)
        Wmat.set_color(theme.FG).scale(0.8)
        # Rides above the pair, but low enough to clear the definition line and
        # high enough to clear the apex of the correlation arc.
        Wmat.add_updater(lambda m: m.move_to(
            np.array([(X1 + x2.get_value()) / 2, BEAM_Y + 1.5, 0])))
        self.play(FadeIn(Wmat), run_time=1.24)
        self.wait(1.85)

        # --- Wolf's degree of coherence, read out live ------------------------
        eta_lab = MathTex(r"\eta =", font_size=theme.MATH_SIZE,
                          color=theme.HIGHLIGHT).move_to(np.array([-0.75, -2.1, 0]))
        eta_num = DecimalNumber(eta(), num_decimal_places=2, font_size=theme.MATH_SIZE,
                                color=theme.HIGHLIGHT)
        eta_num.add_updater(lambda m: m.set_value(eta())
                            .next_to(eta_lab, RIGHT, buff=0.18))
        self.play(FadeIn(eta_lab), FadeIn(eta_num), run_time=0.99)

        cap = self.conclusion(
            "η measures how coherent the two points are spatially",
            color=theme.MUTED)
        self.play(FadeIn(cap))
        self.wait(3.39)

        # --- Bring the points together: eta climbs, the link tightens ---------
        self.play(x2.animate.set_value(0.4), run_time=4.35,
                  rate_func=rate_functions.smooth)
        self.wait(2.77)
        self.play(x2.animate.set_value(X1), run_time=4.35,
                  rate_func=rate_functions.smooth)
        self.wait(1.54)

        # --- Collapse: W(r,r) is just J ---------------------------------------
        Wmat.clear_updaters()
        eta_num.clear_updaters()
        # r2 now sits exactly on r1; drop its (duplicate) dot and label so one
        # point remains, and rename it from r1 to plain r.
        self.remove(d2, l2)
        rlab = MathTex(r"\mathbf{r}", font_size=theme.MATH_LABEL_SIZE,
                       color=theme.HIGHLIGHT).move_to(p1() + DOWN * 0.45)
        self.play(Transform(l1, rlab), d1.animate.set_color(theme.HIGHLIGHT),
                  run_time=0.99)
        Jmat = Matrix([[r"J_{xx}", r"J_{xy}"], [r"J_{yx}", r"J_{yy}"]], h_buff=1.6)
        Jmat.set_color(theme.HIGHLIGHT).scale(0.8).move_to(Wmat.get_center())
        # Indices swap on W, and that is not a typo. This project defines
        # J_ij = <E_i E_j*> (conjugate on the second index) but W_ij =
        # <E_i*(r1) E_j(r2)> (conjugate on the first), which are the two
        # standard orderings. So at coincident points W_ji(r,r) = <E_j* E_i>
        # = <E_i E_j*> = J_ij exactly, whereas W_ij(r,r) would be its
        # conjugate. Writing "J_ij = W_ij(r,r)" -- as an earlier cut did --
        # is off by a transpose under our own conventions.
        jdefn = MathTex(r"J_{ij}(\mathbf{r})=W_{ji}(\mathbf{r},\mathbf{r},\omega)"
                        r"=\langle E_i\,E_j^{*}\rangle",
                        font_size=theme.MATH_SIZE, color=theme.HIGHLIGHT).move_to(defn.get_center())
        self.play(Transform(Wmat, Jmat), Transform(defn, jdefn), run_time=1.87)
        self.wait(2.31)

        punch = self.conclusion("Polarization is coherence at a single point")
        self.play(FadeOut(cap), FadeIn(punch))
        self.wait(4.62)
