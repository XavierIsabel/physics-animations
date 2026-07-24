"""S10 — Conceptual frontier: eta vs mu, coherence–polarization nonseparability."""
from manim import FadeIn, Create, Text, MathTex, UP, DOWN
from shared.scenes import BaseScene
from shared.mobjects import Card
from shared import theme


class S10Frontier(BaseScene):
    def construct(self):
        title = self.pin_title("the 2×2 matrix is still a frontier")
        self.play(FadeIn(title))

        c1 = Card("two 'degrees of coherence'",
                  "Wolf η  vs  EM μ (Tervo–Setälä–Friberg)",
                  width=6.0, color=theme.ACCENT_1).shift(UP * 1.3)
        c2 = Card("coherence–polarization nonseparability",
                  "the CP matrix factorizes like an entangled state",
                  width=6.0, color=theme.ACCENT_3).shift(DOWN * 1.6)
        self.play(FadeIn(c1))
        self.play(FadeIn(c2))
        closing = Text("classical light, quantum-information language",
                       font=theme.FONT, font_size=theme.LABEL_SIZE,
                       color=theme.MUTED).to_edge(DOWN)
        self.play(FadeIn(closing))
        self.wait(2.5)
