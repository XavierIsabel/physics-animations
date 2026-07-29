"""Pins the forward-reference card's geometry.

The card's whole economy is that it looks the SAME every time, in a corner that
is reliably empty. Both of those are silent failures: a card that creeps 0.2
units into a pinned takeaway, or that a later theme change pushes past the frame
edge, renders perfectly and is only caught by someone watching that exact
second. So the clearances are checked here against the REAL typography helpers
and the real longest lines in the series, not against copied numbers.

`compose.py` cannot do this job: S1, the one place the card is used today, is a
`Base3DScene`, which does not mix in `Compose`, so the auditor never runs there
at all.
"""

from __future__ import annotations

from shared import compose, promise, theme
from shared.promise import beamsplitter_thumbnail, promise_card
from shared.scenes import Typography

#: The longest takeaway and title actually in the series today. If a future
#: scene beats these, this test should be updated with the new worst case.
LONGEST_TAKEAWAY = "The randomness is in the light, not in the instrument"
LONGEST_TITLE = "Both E and B Have a Polarization, So Why Track E?"

#: What S1 shows, and the size the label has to survive at.
S1_LABEL = "Never two clicks"
#: No leading "Episode": the narration that triggers the card has just said the
#: word, so the card's job is only to say WHICH one.
S1_DESTINATION = "I·2 · Coherence"


def _card():
    return promise_card(beamsplitter_thumbnail(), S1_LABEL, S1_DESTINATION)


def _at_rest():
    card = _card()
    card.move_to(promise._rest_center())
    return card


def _box(mob):
    return (mob.get_left()[0], mob.get_right()[0],
            mob.get_bottom()[1], mob.get_top()[1])


# --- the frame --------------------------------------------------------------

def test_card_at_rest_is_inside_the_frame_by_more_than_the_audit_margin():
    # Not merely on-screen: clear of the margin compose.py calls "clipped", so
    # the device can never be the thing that makes an audit fail.
    left, right, bottom, top = _box(_at_rest())
    half_w, half_h = promise.config.frame_width / 2, promise.config.frame_height / 2
    assert right < half_w - compose.EDGE_MARGIN
    assert left > -half_w + compose.EDGE_MARGIN
    assert top < half_h - compose.EDGE_MARGIN
    assert bottom > -half_h + compose.EDGE_MARGIN


def test_parked_position_is_entirely_off_frame():
    # The slide has to come from outside, not from a visible position just
    # inside the edge, or it reads as a jump rather than an arrival.
    card = _card()  # built parked
    assert card.get_left()[0] > promise.config.frame_width / 2


# --- the two pinned bands it must not touch ---------------------------------

def test_card_clears_the_pinned_takeaway():
    typo = Typography()
    takeaway = typo.conclusion(LONGEST_TAKEAWAY)
    card = _at_rest()
    # They do overlap horizontally (the takeaway is centred and wide), so the
    # clearance that matters is vertical and it must be a real gap.
    assert card.get_bottom()[1] > takeaway.get_top()[1] + 0.15


def test_card_clears_the_pinned_title():
    typo = Typography()
    title = typo.pin_title(LONGEST_TITLE)
    card = _at_rest()
    assert card.get_top()[1] < title.get_bottom()[1] - 0.15


# --- the text actually fits -------------------------------------------------

def test_s1_card_text_is_not_shrunk_below_the_audit_threshold():
    # compose.py calls a shrink below 80% "too long"; the card records its own
    # factor the same way, so a label that no longer fits is reported rather
    # than silently set in tiny type.
    card = _card()
    for text in (card.label, card.destination):
        assert text._typography_shrink >= 0.8


def test_label_and_destination_do_not_overlap():
    card = _at_rest()
    assert compose._overlap_area(_box(card.label),
                                 _box(card.destination)) == 0.0


def test_contents_stay_inside_the_panel():
    card = _at_rest()
    panel = _box(card.panel)
    for part in (card.thumbnail, card.label, card.destination):
        left, right, bottom, top = _box(part)
        assert left >= panel[0] and right <= panel[1]
        assert bottom >= panel[2] and top <= panel[3]


# --- the rules that are numbers ---------------------------------------------

def test_total_duration_is_in_the_sanctioned_window():
    # Rule 7: long enough to read three words, short enough not to compete.
    assert 2.5 <= promise.TOTAL <= 3.0
    assert promise.TOTAL == promise.SLIDE * 2 + promise.HOLD


def test_each_beat_is_a_whole_frame():
    # manim rounds every play() UP to a whole frame, so a card that turns one
    # long play into three shorter ones can only ever make a scene LONGER. Off
    # the grid this cost 0.13 s on a scene with a mis-pacing history. 15 fps is
    # the binding case: a whole 15 fps frame is exactly four 60 fps frames.
    for seconds in (promise.SLIDE, promise.HOLD, promise.TOTAL):
        frames = seconds * 15
        assert abs(frames - round(frames)) < 1e-9, f"{seconds}s is not whole frames"


def test_border_is_muted_so_the_card_reads_as_an_aside():
    # Rule 5: the frame is what says "aside" without a word doing that work,
    # which only works if it is distinct from the diagram's accent palette.
    card = _card()
    assert card.panel.get_stroke_color() == theme.MUTED
    assert card.panel.get_stroke_color() not in theme.ACCENTS
