"""Ep III.1 S14 - What did we learn?

Formalism arrives here and nowhere earlier. The SNR expression is the episode's
one hero equation, and it appears only once all three of its denominator terms
have been watched happening:

    F eta N   the light's own randomness      S9, S10
    F D t     heat                            S7
    sigma_r^2 the readout                     S2, S6

Each term lights up with the scene it belongs to, so the equation reads as
bookkeeping for something already understood rather than as a definition being
introduced. That is the same placement Episode II.1 gave Jones and Mueller.

The equation is built from separate MathTex arguments rather than one string,
so the three terms are addressable submobjects. Splitting a single MathTex and
indexing glyphs is the trap recorded in the skill's gotchas: TeX emits glyphs
out of source order, so index-based colouring lands on the wrong character.

The teaser points at interferometry, per SERIES-PLAN.md. It does NOT point at
two-photon absorption, which is shelved.

Render:  uv run manim render projects/05_detectors/s14_recap.py S14Recap -pql
"""

from __future__ import annotations

import pathlib
import sys

from manim import (
    DOWN, UP,
    FadeIn, FadeOut, MathTex, RoundedRectangle, VGroup,
)

from shared import theme
from shared.scenes import BaseScene

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _parts as P                                                # noqa: E402

EQ_Y = 1.35

# (submobject index, colour, the gloss, where it was watched)
TERMS = (
    (1, theme.HIGHLIGHT, "the light's own randomness: a floor, not a fault"),
    (3, theme.ACCENT_5, "heat, which cooling fights"),
    (5, theme.NEGATIVE, "the readout, which gain fights"),
)


class S14Recap(BaseScene):
    def construct(self):
        title = self.pin_title("What Did We Learn?")
        self.play(FadeIn(title), run_time=0.9)

        cap = self.caption("Photons in, electrons out, and one expression for it")
        cap.next_to(title, DOWN, buff=0.34)

        eq = MathTex(
            r"\mathrm{SNR} \;=\; \frac{\eta N}{\sqrt{",
            r"F\eta N",
            r"\;+\;",
            r"F D t",
            r"\;+\;",
            r"\sigma_r^2",
            r"}}",
            font_size=theme.MATH_DISPLAY_SIZE,
        ).move_to([0, EQ_Y, 0])

        self.play(FadeIn(cap), run_time=0.7)
        self.play(FadeIn(eq), run_time=1.2)
        self.wait(8.4)

        # ---- each term, with the scene it came from --------------------------
        gloss = None
        for idx, colour, text in TERMS:
            new = self.caption(text, color=colour)
            new.move_to([0, -0.95, 0])
            anims = [eq[idx].animate.set_color(colour)]
            if gloss is None:
                anims.append(FadeIn(new))
            else:
                anims += [FadeOut(gloss, shift=UP * 0.2),
                          FadeIn(new, shift=UP * 0.2)]
            self.play(*anims, run_time=0.9)
            gloss = new
            self.wait(6.4)

        # ---- whichever is largest is the only one worth fixing ---------------
        cap2 = self.caption("Whichever term is largest is the only one worth fixing")
        cap2.next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap2, shift=UP * 0.25),
                  FadeOut(gloss), run_time=0.9)
        cap = cap2
        self.wait(5.2)

        # ---- back to where it started ----------------------------------------
        cap3 = self.caption("But the sample fixed your budget before you arrived")
        cap3.next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap3, shift=UP * 0.25),
                  eq.animate.scale(0.44).move_to([0, 1.72, 0]), run_time=1.1)
        cap = cap3

        row = P.glass_row([0, -0.75, 0], gap=3.15, scale=1.20)
        names = VGroup(*[
            self.annotation(P.GLASSES[i][0], color=theme.MUTED)
            .move_to([(i - 1) * 3.15, -2.20, 0]) for i in range(3)])
        self.play(FadeIn(row), FadeIn(names), run_time=1.1)
        self.wait(6.8)

        # ---- teaser -----------------------------------------------------------
        teaser_title = self.pin_title("How Do You Get the Phase Back?")
        card = RoundedRectangle(width=8.4, height=2.55, corner_radius=0.16,
                                stroke_color=theme.ACCENT_1, stroke_width=2.5,
                                fill_color=theme.ACCENT_1, fill_opacity=0.05
                                ).move_to([0, 0.45, 0])
        quote = self.caption(
            "To count photons at all, the detector squared\n"
            "the field and threw the phase away",
            color=theme.FG)
        quote.move_to([0, 0.45, 0])

        self.play(FadeOut(row), FadeOut(names), FadeOut(eq), FadeOut(cap),
                  run_time=0.9)
        self.play(FadeOut(title), FadeIn(teaser_title), run_time=0.8)
        self.play(FadeIn(card), FadeIn(quote), run_time=1.0)
        self.wait(4.6)

        takeaway = self.conclusion("There is a way. It needs a second beam")
        self.play(FadeIn(takeaway), run_time=0.9)
        self.wait(4.2)
