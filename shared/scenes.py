"""Reusable base Scene classes.

Subclass these instead of manim.Scene to inherit the shared background color
and common helpers (titled intros, consistent transitions, etc.).
"""

from __future__ import annotations

from manim import (
    DEGREES,
    DOWN,
    ITALIC,
    RIGHT,
    UP,
    FadeIn,
    FadeOut,
    Scene,
    Text,
    ThreeDScene,
    VGroup,
    Write,
)

from . import theme
from .compose import Compose


class Typography:
    """The three text roles every scene in the series uses.

    Each scene opens with a Title Case title pinned to the top and lands on a
    sentence case takeaway pinned to the bottom; everything else is a caption.
    Going through these helpers rather than hand-rolling Text() is what keeps
    size, face and colour consistent from scene to scene.
    """

    #: Widest a line may be before it risks running off a 14.22-unit frame.
    SAFE_WIDTH = 12.8
    #: Usable width for the column grid, and the space kept between columns.
    CONTENT_WIDTH = 13.2
    COLUMN_GUTTER = 0.55

    @classmethod
    def column(cls, i, n, span=1):
        """Centre x and usable width of column `i` of `n` (0-based).

        Off-centre captions belong to a column, not to a hand-picked x. Two
        captions sized to their own text and parked near their own drawings
        will happily reach into each other; giving each one a column and
        shrinking it to fit means neighbouring text can never collide, however
        the wording changes later.
        """
        w = cls.CONTENT_WIDTH / n
        x = -cls.CONTENT_WIDTH / 2 + w * i + w * span / 2
        return x, w * span - cls.COLUMN_GUTTER

    @classmethod
    def _fit(cls, mob):
        """Shrink a line that would overrun the frame.

        A guard, not a licence to write long lines: prose that trips this is
        usually just too wordy. But silent clipping at the frame edge is much
        worse than a slightly smaller line, and it is invisible until someone
        watches that exact second of the render.
        """
        if mob.width > cls.SAFE_WIDTH:
            f = cls.SAFE_WIDTH / mob.width
            mob.scale(f)
            mob._typography_shrink = f
        return mob

    def _text_block(self, text, size, color, line_buff=0.2):
        """Build one or more lines, centred on each other.

        A single multi-line Text is left-aligned inside its own block, which
        looks like a centring bug when the lines differ in length. Splitting
        into one Text per line and arranging them lets `arrange` centre them.
        """
        lines = str(text).split("\n")
        if len(lines) == 1:
            return Text(lines[0], font=theme.FONT, font_size=size, color=color)
        return VGroup(*[
            Text(line, font=theme.FONT, font_size=size, color=color)
            for line in lines
        ]).arrange(DOWN, buff=line_buff)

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
        return self._fit(self._text_block(
            text, theme.CONCLUSION_SIZE, color or theme.HIGHLIGHT,
        )).to_edge(DOWN, buff=theme.CONCLUSION_TO_EDGE)

    def caption(self, text: str, color=None, size=None, column=None,
                below=None, above=None, buff=0.3):
        """Sentence case supporting text.

        `column=(i, n)` or `(i, n, span)` centres the line on column i of an
        n-column grid and shrinks it to fit that column, so captions serving
        different panels can never run into one another.

        Use `below=`/`above=` for vertical placement rather than calling
        `.next_to()` on the result: next_to sets BOTH coordinates, so it
        silently undoes the column's x and the caption drifts back over its
        neighbour (and, in one case here, straight off the frame edge). Doing
        it inside means the column is always applied last and always wins.
        """
        mob = self._text_block(text, size or theme.BODY_SIZE,
                               color or theme.MUTED)
        if below is not None:
            mob.next_to(below, DOWN, buff=buff)
        if above is not None:
            mob.next_to(above, UP, buff=buff)
        return self._in_column(mob, column) if column else self._fit(mob)

    def definition(self, term: str, body, term_color=None):
        """A centred, dictionary-style definition card.

            Polarization  def.
            the shape the electric field traces
            in the plane across the beam

        The house format for defining a term: the word in bold, an italic
        "def." beside it, and the body centred underneath. Every line is a
        separate Text so `arrange` can centre them on each other; a single
        multi-line Text is left-aligned inside its own block.

        `body` is a list of lines, or one string split on newlines.
        """
        head = Text(term, font=theme.FONT, font_size=theme.TITLE_SIZE,
                    weight="BOLD", color=term_color or theme.FG)
        marker = Text("def.", font=theme.FONT, font_size=theme.BODY_SIZE,
                      slant=ITALIC, color=theme.MUTED)
        marker.next_to(head, RIGHT, buff=0.32, aligned_edge=DOWN)
        header = VGroup(head, marker)

        if isinstance(body, str):
            body = body.split("\n")
        lines = VGroup(*[
            Text(line, font=theme.FONT, font_size=theme.CONCLUSION_SIZE,
                 color=theme.FG)
            for line in body
        ]).arrange(DOWN, buff=0.3)

        return VGroup(header, lines).arrange(DOWN, buff=0.6)

    def annotation(self, text: str, color=None, column=None):
        """Small sentence case label sitting on a drawing."""
        mob = self._text_block(text, theme.LABEL_SIZE, color or theme.MUTED)
        return self._in_column(mob, column) if column else mob

    @classmethod
    def _in_column(cls, mob, column):
        x, width = cls.column(*column)
        if mob.width > width:
            f = width / mob.width
            mob.scale(f)
            mob._typography_shrink = f
        return mob.set_x(x)

    @classmethod
    def fit_columns(cls, mobs, columns):
        """Place a row of captions in their columns at ONE shared size.

        Fitting each caption to its own column independently keeps them apart
        but leaves them visibly different sizes, which reads as sloppy rather
        than deliberate. Scale the whole set by the single worst-case factor
        instead, so they stay in step with each other.
        """
        factor = min(
            [1.0] + [cls.column(*c)[1] / m.width
                     for m, c in zip(mobs, columns) if m.width > 0])
        for mob, col in zip(mobs, columns):
            mob.scale(factor).set_x(cls.column(*col)[0])
            mob._typography_shrink = factor
        return mobs


class BaseScene(Compose, Scene, Typography):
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
