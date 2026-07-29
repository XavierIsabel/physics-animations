"""The forward-reference card: the series device for mid-episode promises.

An episode sometimes owes the viewer something it will not pay off in-episode
("a later episode shows where it stops"). A promise with no address does not
reassure: it reads as hand-waving. This is the one device that gives such a
promise a destination.

The end-of-episode case is already solved, and solved differently: the closing
teaser quotes a beat the viewer has *already watched*, so it reads as "more of
that". A mid-episode tease cannot do that, because it points forward at
something not yet seen. It therefore needs a genuinely new image, which is
exactly why it has to be small, framed and brief.

What pulls a viewer out of an explanation is CONTEXT SWITCHING, not duration.
Every rule below follows from that one fact.

1. Overlay, never cut away. The card slides into a corner while the main
   animation keeps running underneath. Stop the scene and it reads as an ad
   break; let it run and it reads as a margin note. This is the biggest lever
   and the one not to compromise on, which is why `over()` takes the scene's
   own ongoing animation and plays it through all three beats.
2. Identical every time: same corner, same size, same border treatment. A
   recurring device costs attention ONCE, EVER; after the first the viewer
   recognises the shape and may choose to look or not. That saving is the
   whole economy of the device, and an instance 10% larger or in a different
   corner gets re-parsed as new information and throws it away. Hence one
   helper here rather than a hand-rolled card per scene, and hence every
   geometry constant below is module level, not an argument.
3. Give it an address. "Later" does not reassure; a named episode does. The
   reassurance comes from the debt having a destination, not from admitting it
   exists. Picture, about three words, and the episode.
4. Land it on the sentence boundary where the promise is spoken. That is the
   natural breath in the narration; placed mid-argument the card competes,
   placed on the clause it costs nothing. That is the caller's job.
5. Frame it as marginal: a visible border in MUTED, distinct from the diagram's
   palette. The frame is what says "aside" without a word doing that work.
6. Cap at two or three per episode. Four and the device becomes noise, and the
   reassurance inverts into "this series keeps deferring things".
7. About 2.5 to 3 s: enough to read three words, short enough not to compete.

Where the corner comes from
---------------------------
Bottom right, sitting just above the takeaway band. The three-band layout
(title top, content middle, takeaway bottom) leaves the two bottom corners as
the only reliably quiet screen space, because the pinned title and the pinned
takeaway are both centred and the content is usually centred too.

Bottom RIGHT rather than bottom left for two reasons: the house layout puts a
scene's supporting visual on the LEFT and its mathematics right of centre, so
the left corner is the more contested one; and a card that points onward reads
better in the direction of reading.

`BASE_Y` is set so the card's bottom edge clears the top of a pinned takeaway
(`to_edge(DOWN, buff=0.45)` at size 32 puts a single line at roughly
y = -3.55 to -3.15). It is checked by `tests/test_promise.py`, because the
whole device depends on the geometry being the same everywhere and a silent
collision with a takeaway is exactly the sort of thing that ships.
"""

from __future__ import annotations

from manim import (
    DOWN,
    RIGHT,
    UP,
    Animation,
    Line,
    RoundedRectangle,
    Square,
    Text,
    ThreeDScene,
    VGroup,
    config,
    rate_functions,
)

from . import theme

# --- Geometry. Identical for every card in the series; see rule 2. -----------
#: Width is set by the LABEL, not chosen: three words at the annotation size
#: (22) run to about 2.6 units, and the alternative to fitting them is setting
#: the card's only real line in type smaller than anything else in the series.
#: Height is set by the PICTURE: at the first size tried the thumbnail read as
#: a scatter of marks rather than an experiment, which defeats the point of
#: showing a new image at all. It is still about 5% of the frame's area.
CARD_W, CARD_H = 2.95, 2.10
#: Thumbnail height inside the card, normalised so callers need not match it.
THUMB_H = 1.00
#: Gap from the right frame edge. Kept larger than compose.EDGE_MARGIN (0.10)
#: so the card never trips the off-frame auditor.
MARGIN_RIGHT = 0.32
#: The card's BOTTOM edge. Above the pinned takeaway band, not on it.
BASE_Y = -2.85
PAD = 0.15

# --- Timing (rule 7). Three beats that add to TOTAL. -------------------------
# Each part is a whole number of frames at 15 fps, and therefore also at 60 fps
# (one 15 fps frame is exactly four 60 fps frames). This is not fussiness:
# manim rounds every play() UP to a whole frame, so a card that replaces one
# 5.0 s play with five shorter ones silently LENGTHENS the beat. The first cut
# of this device did exactly that and added 0.13 s to a scene whose pacing note
# records three previous mis-pacings. Keep these on the grid.
SLIDE = 0.40                             # 6 frames at 15 fps
HOLD = 2.00                              # 30 frames
TOTAL = SLIDE + HOLD + SLIDE             # 2.80 s, inside the 2.5 to 3 s window

# --- Type. The card is its own object, so its sizes are named here, derived
# from the theme scale rather than picked, so a theme change carries through.
LABEL_SIZE = theme.LABEL_SIZE            # 22, the annotation role
DEST_SIZE = theme.LABEL_SIZE - 4         # 18, quieter than the label


def _rest_center():
    """Screen position of the card at rest, in the fixed corner."""
    x = config.frame_width / 2 - MARGIN_RIGHT - CARD_W / 2
    y = BASE_Y + CARD_H / 2
    return x * RIGHT + y * UP


def _parked_center():
    """Just off the right edge, where the card slides from and back to."""
    return _rest_center() + RIGHT * (config.frame_width / 2 + CARD_W / 2
                                     - _rest_center()[0] + 0.25)


class PromiseCard(VGroup):
    """A framed thumbnail naming the episode that pays off a promise.

    Build it with `promise_card()`. Show it with `over()`, which is the only
    entry point that guarantees rule 1: it plays the scene's own animation
    through all three beats, so the card can never pause the explanation.
    """

    SLIDE = SLIDE
    HOLD = HOLD
    TOTAL = TOTAL

    def __init__(self, thumbnail, label: str, destination: str, **kwargs):
        super().__init__(**kwargs)

        # Rule 5: a visible MUTED border is what says "aside". The fill is the
        # page background rather than nothing, so the card reads as a plane
        # ABOVE the scene instead of a hole cut through it; the animation
        # running underneath is meant to be covered here, not shown through.
        self.panel = RoundedRectangle(
            corner_radius=0.10,
            width=CARD_W,
            height=CARD_H,
            stroke_color=theme.MUTED,
            stroke_width=2,
            fill_color=theme.BG,
            fill_opacity=0.96,
        )

        self.label = Text(label, font=theme.FONT, font_size=LABEL_SIZE,
                          color=theme.FG)
        self.destination = Text(destination, font=theme.FONT,
                                font_size=DEST_SIZE, color=theme.MUTED)

        inner_w = CARD_W - 2 * PAD
        inner_h = CARD_H - 2 * PAD

        # The thumbnail is drawn at whatever size suits its own geometry, so
        # normalise it here rather than asking every caller to get it right.
        if thumbnail.height > 0:
            thumbnail.set(height=THUMB_H)
        if thumbnail.width > inner_w:
            thumbnail.scale(inner_w / thumbnail.width)

        content = VGroup(thumbnail, self.label,
                         self.destination).arrange(DOWN, buff=0.13)

        # Shrink to fit, and record the factor the way the typography helpers
        # do, so `compose.py` reports a card whose label is too long instead of
        # quietly setting it in tiny type.
        factor = min(1.0, inner_w / content.width, inner_h / content.height)
        if factor < 1.0:
            content.scale(factor)
        for text in (self.label, self.destination):
            text._typography_shrink = factor

        content.move_to(self.panel.get_center())
        self.thumbnail = thumbnail
        self.add(self.panel, content)

        self.move_to(_parked_center())

    # --- placement ----------------------------------------------------------
    def attach(self, scene):
        """Put the card on screen, parked off the right edge.

        A 3-D scene must hand screen-space mobjects to
        `add_fixed_in_frame_mobjects` itself, or the card is projected as world
        geometry and swings with the camera. Doing it here means no caller can
        forget, and it is why this helper is usable from both scene bases.
        """
        if isinstance(scene, ThreeDScene):
            scene.add_fixed_in_frame_mobjects(self)
        else:
            scene.add(self)
        return self

    def slide_in(self) -> Animation:
        return self.animate(rate_func=rate_functions.ease_out_cubic).move_to(
            _rest_center())

    def slide_out(self) -> Animation:
        return self.animate(rate_func=rate_functions.ease_in_cubic).move_to(
            _parked_center())

    # --- the only sanctioned way to show it ---------------------------------
    def over(self, scene, under=None):
        """Slide in, hold, slide out, over `under` seconds of scene animation.

        `under` is a callable taking a number of seconds and returning the
        animations the scene would have been playing anyway for that long, e.g.

            card.over(self, lambda s: [wave.travel(s)])

        Rule 1 is the point: the explanation must keep running underneath. Pass
        `under=None` only when the scene moves by itself (an updater already
        running); a card that freezes the frame reads as an ad break and throws
        away everything the device is for.

        Costs exactly `TOTAL` seconds, so a scene's pacing is unchanged as long
        as the caller takes those seconds out of a beat it already had.
        """
        self.attach(scene)
        for seconds, make in ((SLIDE, self.slide_in),
                              (HOLD, None),
                              (SLIDE, self.slide_out)):
            # Built inside the loop: `.animate` snapshots the mobject when the
            # builder is created, so a slide_out() made up front would animate
            # from the parked position it had before sliding in.
            anims = [make()] if make else []
            anims += list(under(seconds)) if under else []
            if anims:
                scene.play(*anims, run_time=seconds)
            else:
                scene.wait(seconds)
        scene.remove(self)
        return self


def promise_card(thumbnail, label: str, destination: str) -> PromiseCard:
    """A forward-reference card: picture, about three words, and the episode.

    `label` is the promise in about three words, sentence case, no dash and no
    terminal period, like every other line in the series. `destination` names
    the episode that pays it off, because "later" is not an address.
    """
    return PromiseCard(thumbnail, label, destination)


# --- Thumbnails --------------------------------------------------------------
# One picture per destination beat, kept here rather than in a scene file: if
# two episodes ever point at the same beat they MUST show the same image, which
# is the same recognition argument as rule 2.

def beamsplitter_thumbnail() -> VGroup:
    """One photon at a beamsplitter, and only one detector fires.

    The image for I·2's closing beat, which asks which light may be treated as
    a wave at all. Every classical field, however its amplitude and phase
    jitter, sometimes gives two clicks at once; a single photon never does.
    That anticorrelation is the whole test, and it needs no formalism, so it is
    the right thing to show rather than a P function or a g2 curve.

    Drawn at roughly 2.4 x 1.2 units; the card normalises it to THUMB_H. The
    arms are long and the two detectors are far apart on purpose: at thumbnail
    size a compact version of this reads as a scatter of marks rather than as
    an experiment, and an unreadable picture is worse than none.
    """
    beam_y = -0.34
    split_x = -0.34
    g = VGroup()

    # Incoming photon, solid and the brightest thing here: this part is
    # definite, and it is the only beam that certainly exists.
    g.add(Line([-1.25, beam_y, 0], [split_x - 0.02, beam_y, 0],
               color=theme.ACCENT_1, stroke_width=4))

    # The beamsplitter, "/" so a left-to-right beam reflects upward.
    g.add(Line([split_x - 0.20, beam_y - 0.20, 0],
               [split_x + 0.20, beam_y + 0.20, 0],
               color=theme.FG, stroke_width=3))

    # Both outgoing arms are drawn faint: at this point they are two
    # possibilities, not two beams. Drawing them solid would say the photon
    # took both, which is exactly the misreading the beat exists to kill.
    g.add(Line([split_x + 0.16, beam_y, 0], [0.76, beam_y, 0],
               color=theme.ACCENT_1, stroke_width=3, stroke_opacity=0.40))
    g.add(Line([split_x, beam_y + 0.16, 0], [split_x, 0.30, 0],
               color=theme.ACCENT_1, stroke_width=3, stroke_opacity=0.40))

    # One detector fires, the other does not. Which one is random; that exactly
    # one ever does is the point, and it is carried by the fill alone so the
    # picture needs no key.
    fired = Square(side_length=0.32, stroke_color=theme.HIGHLIGHT,
                   stroke_width=2.5, fill_color=theme.HIGHLIGHT,
                   fill_opacity=1.0).move_to([split_x, 0.50, 0])
    quiet = Square(side_length=0.32, stroke_color=theme.MUTED,
                   stroke_width=2.5, fill_color=theme.BG,
                   fill_opacity=1.0).move_to([0.98, beam_y, 0])
    g.add(fired, quiet)
    return g
