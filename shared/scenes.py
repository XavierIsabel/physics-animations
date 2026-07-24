"""Reusable base Scene classes.

Subclass these instead of manim.Scene to inherit the shared background color
and common helpers (titled intros, consistent transitions, etc.).
"""

from __future__ import annotations

from manim import (
    DEGREES,
    DOWN,
    UP,
    FadeIn,
    FadeOut,
    Scene,
    Text,
    ThreeDScene,
    Write,
)

from . import theme


class BaseScene(Scene):
    """Scene with the shared background applied automatically."""

    def setup(self):
        super().setup()
        self.camera.background_color = theme.BG

    def title_card(self, title: str, subtitle: str = "", hold: float = 1.0):
        """Fade in a centered title (and optional subtitle), hold, fade out."""
        title_mob = Text(
            title,
            font=theme.FONT,
            font_size=theme.TITLE_SIZE,
            color=theme.FG,
            weight="BOLD",
        )
        group = [title_mob]
        if subtitle:
            sub = Text(
                subtitle, font=theme.FONT, font_size=theme.BODY_SIZE, color=theme.MUTED
            )
            sub.next_to(title_mob, DOWN, buff=0.35)
            group.append(sub)

        self.play(Write(title_mob), run_time=1.0)
        if subtitle:
            self.play(FadeIn(group[1], shift=UP * 0.2))
        self.wait(hold)
        self.play(*[FadeOut(m) for m in group])

    def pin_title(self, title: str):
        """Return a title mobject pinned to the top edge (caller adds/animates it)."""
        return Text(
            title,
            font=theme.FONT,
            font_size=theme.BODY_SIZE,
            color=theme.MUTED,
        ).to_edge(UP, buff=theme.TITLE_TO_EDGE)


class Base3DScene(ThreeDScene):
    """ThreeDScene with the shared background and camera-pose helpers."""

    def setup(self):
        super().setup()
        self.camera.background_color = theme.BG

    def side_view(self, **kwargs):
        # Propagation is along +x (horizontal). A 3/4 view: +x reads left->right,
        # z (E) vertical, y (B) into depth.
        self.set_camera_orientation(phi=72 * DEGREES, theta=-72 * DEGREES, **kwargs)

    def face_beam(self, **kwargs):
        # Look straight down the +x propagation axis (end-on): the transverse
        # (y, z) plane faces the camera.
        self.set_camera_orientation(phi=90 * DEGREES, theta=0 * DEGREES, **kwargs)
