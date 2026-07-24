"""Reusable custom mobjects shared across animation projects.

These are small, composable building blocks styled with the shared theme.
Add anything you find yourself re-creating in more than one project here.
"""

from __future__ import annotations

from manim import (
    DOWN,
    RIGHT,
    Circle,
    Dot,
    RoundedRectangle,
    Text,
    VGroup,
)

from . import theme


class LabeledDot(VGroup):
    """A dot with a text label placed next to it."""

    def __init__(self, label: str, color=theme.ACCENT_1, direction=DOWN, **kwargs):
        super().__init__(**kwargs)
        self.dot = Dot(color=color, radius=0.08)
        self.label = Text(label, font=theme.FONT, font_size=theme.LABEL_SIZE, color=theme.FG)
        self.label.next_to(self.dot, direction, buff=0.15)
        self.add(self.dot, self.label)


class Card(VGroup):
    """A rounded panel with a title and body text — handy for callouts."""

    def __init__(
        self,
        title: str,
        body: str = "",
        width: float = 4.0,
        color=theme.ACCENT_1,
        **kwargs,
    ):
        super().__init__(**kwargs)
        self.panel = RoundedRectangle(
            corner_radius=0.15,
            width=width,
            height=2.2,
            stroke_color=color,
            stroke_width=2,
            fill_color=theme.BG,
            fill_opacity=0.9,
        )
        self.title = Text(
            title, font=theme.FONT, font_size=theme.BODY_SIZE, color=color, weight="BOLD"
        )
        self.title.next_to(self.panel.get_top(), DOWN, buff=0.25)

        contents = [self.panel, self.title]
        if body:
            self.body = Text(
                body, font=theme.FONT, font_size=theme.LABEL_SIZE, color=theme.FG
            )
            self.body.next_to(self.title, DOWN, buff=0.2)
            contents.append(self.body)

        self.add(*contents)


class PulseDot(Dot):
    """A dot that can emit an expanding, fading ring (see .pulse())."""

    def __init__(self, color=theme.HIGHLIGHT, **kwargs):
        super().__init__(color=color, **kwargs)

    def ring(self, radius: float = 0.6):
        """Return a ring mobject sized around this dot for a pulse animation."""
        return Circle(radius=radius, stroke_color=self.get_color(), stroke_width=3).move_to(
            self.get_center()
        )
