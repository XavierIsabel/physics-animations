"""Reusable custom mobjects shared across animation projects.

These are small, composable building blocks styled with the shared theme.
Add anything you find yourself re-creating in more than one project here.
"""

from __future__ import annotations

from manim import DOWN, Dot, Text, VGroup

from . import theme


class LabeledDot(VGroup):
    """A dot with a text label placed next to it."""

    def __init__(self, label: str, color=theme.ACCENT_1, direction=DOWN, **kwargs):
        super().__init__(**kwargs)
        self.dot = Dot(color=color, radius=0.08)
        self.label = Text(label, font=theme.FONT, font_size=theme.LABEL_SIZE, color=theme.FG)
        self.label.next_to(self.dot, direction, buff=0.15)
        self.add(self.dot, self.label)
