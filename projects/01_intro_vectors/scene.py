"""Example project: introducing vectors on a coordinate plane.

Render with (from the repo root):

    uv run manim render projects/01_intro_vectors/scene.py IntroVectors -pql

Flags: -p preview when done, -q l/m/h/k = quality, --format=gif for a GIF.
This scene demonstrates pulling color/scene/mobject helpers from `shared`.
"""

from __future__ import annotations

from manim import (
    Arrow,
    Create,
    GrowArrow,
    NumberPlane,
    ORIGIN,
    Text,
    UP,
    VGroup,
)

from shared import theme
from shared.mobjects import LabeledDot
from shared.scenes import BaseScene


class IntroVectors(BaseScene):
    def construct(self):
        self.title_card("Vectors", "arrows with magnitude and direction")

        # A themed coordinate plane.
        plane = NumberPlane(
            x_range=[-6, 6, 1],
            y_range=[-4, 4, 1],
            background_line_style={"stroke_color": theme.MUTED, "stroke_opacity": 0.3},
            axis_config={"stroke_color": theme.FG},
        )
        title = self.pin_title("A vector as an arrow from the origin")
        self.play(Create(plane), run_time=1.5)
        self.play(Create(title))

        # Two example vectors drawn from the origin, colored from the accent ramp.
        v1 = Arrow(ORIGIN, plane.c2p(3, 2), buff=0, color=theme.accent(0))
        v2 = Arrow(ORIGIN, plane.c2p(-2, 3), buff=0, color=theme.accent(2))

        tip1 = LabeledDot("(3, 2)", color=theme.accent(0)).move_to(plane.c2p(3, 2))
        tip2 = LabeledDot("(-2, 3)", color=theme.accent(2), direction=UP).move_to(
            plane.c2p(-2, 3)
        )

        self.play(GrowArrow(v1))
        self.play(Create(tip1))
        self.play(GrowArrow(v2))
        self.play(Create(tip2))
        self.wait(0.5)

        # Vector addition: tip-to-tail.
        v2_shifted = Arrow(
            plane.c2p(3, 2), plane.c2p(1, 5), buff=0, color=theme.accent(2)
        )
        vsum = Arrow(ORIGIN, plane.c2p(1, 5), buff=0, color=theme.HIGHLIGHT)
        sum_label = Text(
            "v₁ + v₂", font=theme.FONT, font_size=theme.LABEL_SIZE, color=theme.HIGHLIGHT
        ).next_to(plane.c2p(1, 5), UP, buff=0.2)

        self.play(v2.animate.become(v2_shifted))
        self.play(GrowArrow(vsum), Create(sum_label))
        self.wait(1.5)

        self.play(*[m.animate.set_opacity(0) for m in VGroup(plane, v1, v2, vsum, tip1, tip2, sum_label, title)])
