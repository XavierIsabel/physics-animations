"""S1b — What polarization actually is, and why it is worth measuring.

A definition card sitting between "light is too fast to watch" (S1) and "why
we follow E rather than B" (S2). S2 onwards use the word constantly, so it is
worth spending one quiet scene saying plainly what it means before the
machinery starts.

Uses the shared dictionary-style `definition()` helper, so any later scene that
needs to define a term looks identical to this one.

Numbered s1b rather than renumbering s2..s11: the scenes are cross-referenced by
number in SCRIPT.md, VISUAL-PLAN.md, the Makefile and build_series.sh, and
shifting ten files to insert one is a lot of churn for no gain.

Render with (from the repo root):

    uv run manim render projects/02_polarization/s1b_definition.py S1bDefinition -pql
"""

from __future__ import annotations

from manim import FadeIn, VGroup, DOWN

from shared.scenes import BaseScene
from shared import theme


class S1bDefinition(BaseScene):
    def construct(self):
        title = self.pin_title("Why Do We Measure Polarization?")
        self.play(FadeIn(title))

        card = self.definition(
            "Polarization",
            ["the shape the electric field traces",
             "in the plane across the beam"])
        why = self.caption(
            "It records how the light was made",
            color=theme.HIGHLIGHT, size=theme.CONCLUSION_SIZE)
        why2 = self.caption(
            "and everything it met on the way",
            color=theme.HIGHLIGHT, size=theme.CONCLUSION_SIZE)

        # Everything on this card is centred, including each line of the body.
        VGroup(card, VGroup(why, why2).arrange(DOWN, buff=0.25)).arrange(
            DOWN, buff=1.0).move_to(DOWN * 0.25)

        self.play(FadeIn(card), run_time=1.62)
        self.wait(10.24)
        self.play(FadeIn(why), FadeIn(why2), run_time=1.35)
        self.wait(11.81)
