"""Reusable base Scene classes.

Subclass these instead of manim.Scene to inherit the shared background color
and common helpers (titled intros, consistent transitions, etc.).
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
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
    rate_functions,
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

    def subtitle(self, text: str, title, color=None):
        """A caption sitting just under the scene's title."""
        return self.caption(text, color=color).next_to(
            title, DOWN, buff=theme.SUBTITLE_TO_TITLE)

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


@dataclass(frozen=True)
class MontagePacing:
    """Seconds spent on each thumbnail of a recap montage."""

    reveal: float   # thumbnail and caption fade in
    beat: float     # the thumbnail replays its scene's moment
    still: float    # held instead, for a thumbnail with no moment to replay
    settle: float   # pause before the next thumbnail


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

    def run_clock(self, clock, seconds, *also, rate=rate_functions.linear):
        """Play `seconds` of animation while `clock` advances by `seconds`.

        Tying the clock to run_time means a pacing change can never silently
        change how fast a wave moves: angular frequencies stay in rad/s.
        """
        self.play(clock.animate.set_value(clock.get_value() + seconds), *also,
                  run_time=seconds, rate_func=rate)

    def swap_subtitle(self, old, text: str, title, *also, color=None,
                      **play_kwargs):
        """Slide the subtitle up and out, the next one up and in; return the new one.

        `also` are animations played at the same time.
        """
        new = self.subtitle(text, title, color=color)
        shift = UP * theme.SUBTITLE_SHIFT
        self.play(FadeOut(old, shift=shift), FadeIn(new, shift=shift), *also,
                  **play_kwargs)
        return new

    def grid_position(self, i, n_cols, row_y):
        """Centre of cell `i` in a grid read left to right, then top to bottom.

        Columns come from the caption grid, so a caption fitted to column
        `i % n_cols` lines up with the thumbnail above it.
        """
        x, _ = self.column(i % n_cols, n_cols)
        return np.array([x, row_y[i // n_cols], 0])

    def play_recap_montage(self, thumbnails, n_cols, row_y, caption_drop, pacing):
        """Reveal a grid of thumbnails in order, each replaying its scene's moment.

        `thumbnails` is a list of (builder, caption). `builder(centre)` returns
        (group, beats), where each beat is (ValueTracker, target, rate_func)
        and all of a thumbnail's beats play together. Captions sit
        `caption_drop` below their thumbnail, all at one shared size. Returns
        each thumbnail grouped with its caption, updaters still attached.
        """
        captions = [self.caption(text, size=theme.LABEL_SIZE)
                    for _, text in thumbnails]
        self.fit_columns(captions, [(i % n_cols, n_cols)
                                    for i in range(len(thumbnails))])
        shown = []
        for i, ((builder, _), caption) in enumerate(zip(thumbnails, captions)):
            centre = self.grid_position(i, n_cols, row_y)
            caption.set_y(centre[1] - caption_drop)
            group, beats = builder(centre)
            self.play(FadeIn(group), FadeIn(caption), run_time=pacing.reveal)
            if beats:
                self.play(*[tracker.animate(rate_func=rate).set_value(target)
                            for tracker, target, rate in beats],
                          run_time=pacing.beat)
            else:
                self.wait(pacing.still)
            self.wait(pacing.settle)
            shown.append(VGroup(group, caption))
        return shown


class Base3DScene(ThreeDScene, Typography):
    """ThreeDScene with the shared background and camera-pose helpers.

    The Typography helpers return plain screen-space mobjects, so a 3D scene
    must still hand them to add_fixed_in_frame_mobjects itself.
    """

    def setup(self):
        super().setup()
        self.camera.background_color = theme.BG

    def side_view(self, **kwargs):
        """Three-quarter view of a beam along +x: x left to right, z (E) up, y (B) into depth."""
        self.set_camera_orientation(phi=72 * DEGREES, theta=-72 * DEGREES, **kwargs)
