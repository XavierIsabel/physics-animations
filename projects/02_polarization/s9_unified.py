"""S9 — Generalize J to the cross-spectral density matrix W; J = W(r,r).

Render with (from the repo root):

    uv run manim render projects/02_polarization/s9_unified.py S9Unified -pql
"""

from __future__ import annotations

from manim import FadeIn, FadeOut, Create, Text, Dot, MathTex, UP, DOWN, LEFT, RIGHT

from shared.scenes import BaseScene
from shared.em import MatrixField
from shared import theme


class S9Unified(BaseScene):
    def construct(self):
        title = self.pin_title("let each entry connect two points: J → W")
        r1 = Dot(LEFT * 3, color=theme.ACCENT_1)
        r2 = Dot(RIGHT * 3, color=theme.ACCENT_2)
        l1 = Text("r₁", font=theme.FONT, font_size=theme.LABEL_SIZE).next_to(r1, DOWN)
        l2 = Text("r₂", font=theme.FONT, font_size=theme.LABEL_SIZE).next_to(r2, DOWN)
        self.play(FadeIn(title), FadeIn(r1), FadeIn(r2), FadeIn(l1), FadeIn(l2))

        W = MathTex(r"W_{ij}(\mathbf{r}_1,\mathbf{r}_2,\omega)=\langle E_i^*(\mathbf{r}_1)E_j(\mathbf{r}_2)\rangle")
        W.set_color(theme.FG).move_to(UP * 1.5)
        self.play(FadeIn(W))

        eta = MathTex(r"\eta=\frac{\mathrm{tr}\,W_{12}}{\sqrt{\mathrm{tr}\,W_{11}\,\mathrm{tr}\,W_{22}}}")
        eta.set_color(theme.ACCENT_4).next_to(W, DOWN, buff=0.6)
        self.play(FadeIn(eta))
        self.wait(0.8)

        collapse = MathTex(r"\mathbf{r}_1=\mathbf{r}_2=\mathbf{r}\;\Rightarrow\;J(\mathbf{r})=W(\mathbf{r},\mathbf{r},\omega)")
        collapse.set_color(theme.HIGHLIGHT).to_edge(DOWN)
        self.play(r2.animate.move_to(r1.get_center()), l2.animate.next_to(r1, UP),
                  FadeIn(collapse))
        self.wait(2.0)
