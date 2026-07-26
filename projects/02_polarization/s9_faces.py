"""S8 — Fresnel-Arago hook, then polarization/temporal/spatial as one correlation.

Render with (from the repo root):

    uv run manim render projects/02_polarization/s8_faces.py S8Faces -pql
"""

from __future__ import annotations

import numpy as np
from manim import Create, FadeIn, FadeOut, Text, Transform, UP, DOWN

from shared.scenes import BaseScene
from shared.em import TwoBeamInterference, CorrelationSlices
from shared import theme


class S9Faces(BaseScene):
    def construct(self):
        # --- Fresnel-Arago cold open: laws 1 & 2 (observation only) ---
        title = self.pin_title("a clue: polarization controls interference")
        tbi = TwoBeamInterference(angle1=0.0, angle2=0.0)
        self.play(FadeIn(title), FadeIn(tbi))
        obs = Text("parallel → fringes", font=theme.FONT, font_size=theme.BODY_SIZE,
                   color=theme.POSITIVE).to_edge(DOWN)
        self.play(FadeIn(obs))
        self.wait(1.0)

        # Clean fringe transition: build the orthogonal-polarization target
        # state as a second TwoBeamInterference and Transform into it, rather
        # than snapping angles with .set_angles() (which mutates in place via
        # .become() with no interpolation). This makes the visibility drop
        # from cos^2(0) = 1 to cos^2(pi/2) = 0 read as a smooth wash-out of
        # the fringe contrast instead of an instant cut.
        orthogonal = TwoBeamInterference(angle1=0.0, angle2=np.pi / 2)
        obs2 = Text("perpendicular → no fringes", font=theme.FONT,
                    font_size=theme.BODY_SIZE, color=theme.NEGATIVE).to_edge(DOWN)
        self.play(
            Transform(tbi.fringes, orthogonal.fringes),
            Transform(tbi.arrows, orthogonal.arrows),
            FadeOut(obs), FadeIn(obs2),
            run_time=1.5,
        )
        self.wait(1.0)
        self.play(FadeOut(tbi), FadeOut(obs2))

        # --- The reveal: three faces of one correlation ---
        title2 = self.pin_title("polarization, temporal & spatial coherence: one object")
        master = Text("⟨Eᵢ*(r₁,t) Eⱼ(r₂,t+τ)⟩", font=theme.FONT,
                      font_size=theme.TITLE_SIZE, color=theme.FG)
        self.play(FadeOut(title), FadeIn(title2), FadeIn(master))
        self.play(master.animate.to_edge(UP, buff=1.4))
        slices = CorrelationSlices().next_to(master, DOWN, buff=0.8)
        self.play(Create(slices))
        caption = Text("vary component → polarization · vary τ → temporal · vary r → spatial",
                       font=theme.FONT, font_size=theme.LABEL_SIZE, color=theme.MUTED).to_edge(DOWN)
        self.play(FadeIn(caption))
        self.wait(2.0)
