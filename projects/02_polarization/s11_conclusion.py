"""S11 — What we learned (conclusion).

A calm recap of the whole arc: field too fast to watch -> our chosen basis ->
polarization is a correlation -> read out by energy -> definite is real, drift
is statistical (DOP) -> phase/amplitude/sphere -> one face of coherence. Lands
on the master correlation <E_i* E_j>.
"""

from __future__ import annotations

from manim import (
    Text, Tex, MathTex, VGroup, FadeIn, FadeOut, Write, DOWN, LEFT, RIGHT,
)

from shared.scenes import BaseScene
from shared import theme


class S11Conclusion(BaseScene):
    def construct(self):
        title = self.pin_title("what we learned")
        self.play(FadeIn(title))

        lines = [
            ("a field too fast to watch", theme.ACCENT_1),
            ("we chose a basis: Ex and Ey", theme.FG),
            ("polarization is a correlation of the components", theme.HIGHLIGHT),
            ("made measurable by energy detection", theme.ACCENT_2),
            ("definite → real;   drifting → statistical (P)", theme.ACCENT_4),
            ("phase → shape,  amplitude → angle,  a point on the sphere", theme.FG),
        ]
        group = VGroup(*[
            Text(txt, font=theme.FONT, font_size=28, color=col) for txt, col in lines
        ]).arrange(DOWN, buff=0.34, aligned_edge=LEFT).shift(LEFT * 0.4 + DOWN * 0.2)

        for t in group:
            self.play(FadeIn(t, shift=RIGHT * 0.25), run_time=0.7)
            self.wait(0.6)
        self.wait(1.2)
        self.play(FadeOut(group))

        # Finale: it was all one object.
        corr = MathTex(r"\langle E_i^{*}\,E_j\rangle", font_size=72, color=theme.FG)
        punch = Tex(r"polarization is one face of the \emph{coherence of light}",
                    font_size=36, color=theme.HIGHLIGHT)
        slices = Tex(r"component \; $\cdot$ \; time \; $\cdot$ \; space",
                     font_size=30, color=theme.MUTED)
        final = VGroup(corr, punch, slices).arrange(DOWN, buff=0.5)
        self.play(Write(corr))
        self.wait(0.6)
        self.play(FadeIn(punch))
        self.play(FadeIn(slices))
        self.wait(2.5)
