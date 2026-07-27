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


class Typography:
    """The three text roles every scene in the series uses.

    Each scene opens with a Title Case title pinned to the top and lands on a
    sentence case takeaway pinned to the bottom; everything else is a caption.
    Going through these helpers rather than hand-rolling Text() is what keeps
    size, face and colour consistent from scene to scene.
    """

    #: Widest a line may be before it risks running off a 14.22-unit frame.
    SAFE_WIDTH = 12.8

    @classmethod
    def _fit(cls, mob):
        """Shrink a line that would overrun the frame.

        A guard, not a licence to write long lines: prose that trips this is
        usually just too wordy. But silent clipping at the frame edge is much
        worse than a slightly smaller line, and it is invisible until someone
        watches that exact second of the render.
        """
        if mob.width > cls.SAFE_WIDTH:
            mob.scale(cls.SAFE_WIDTH / mob.width)
        return mob

    def pin_title(self, title: str):
        """Title Case, pinned top. The scene's heading for its whole duration."""
        return self._fit(Text(
            title,
            font=theme.FONT,
            font_size=theme.TITLE_SIZE,
            color=theme.FG,
        )).to_edge(UP, buff=theme.TITLE_TO_EDGE)

    def conclusion(self, text: str, color=None):
        """Sentence case, pinned bottom. The line the scene lands on."""
        return self._fit(Text(
            text,
            font=theme.FONT,
            font_size=theme.CONCLUSION_SIZE,
            color=color or theme.HIGHLIGHT,
        )).to_edge(DOWN, buff=theme.CONCLUSION_TO_EDGE)

    def caption(self, text: str, color=None, size=None):
        """Sentence case supporting text, positioned by the caller."""
        return self._fit(Text(
            text,
            font=theme.FONT,
            font_size=size or theme.BODY_SIZE,
            color=color or theme.MUTED,
        ))

    def annotation(self, text: str, color=None):
        """Small sentence case label sitting on a drawing."""
        return Text(
            text,
            font=theme.FONT,
            font_size=theme.LABEL_SIZE,
            color=color or theme.MUTED,
        )


class BaseScene(Scene, Typography):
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


class Base3DScene(ThreeDScene, Typography):
    """ThreeDScene with the shared background and camera-pose helpers.

    The Typography helpers return plain screen-space mobjects, so a 3D scene
    must still hand them to add_fixed_in_frame_mobjects itself.
    """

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
