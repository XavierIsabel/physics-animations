"""Ep III.1 S3 - What are your only three options?

The trichotomy, forced rather than listed. S2 ended on one electron against a
noise floor of thousands, and that shape has exactly three places to attack it:
make the electron bigger before the wire, collect many before reading, or raise
the arrival rate at the front.

The cards are laid out in the ARGUMENT's order (multiply, accumulate, more
light), not in the glasses' order, and each carries its own labelled glass. The
canonical row is deliberately not shown here: showing it out of order would read
as a mistake, and showing it in order would put the argument backwards. A row is
a row and three cards are three cards.

Render:  uv run manim render projects/05_detectors/s3_options.py S3Options -pql
"""

from __future__ import annotations

import pathlib
import sys

import numpy as np
from manim import (
    DOWN, UP,
    Arrow, Dot, FadeIn, FadeOut, Line, Rectangle, RoundedRectangle, VGroup,
)

from shared import theme
from shared.scenes import BaseScene

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _parts as P                                                # noqa: E402

CARD_X = (-4.45, 0.0, 4.45)
CARD_Y = 0.05
CARD_W, CARD_H = 4.05, 2.35
GLASS_Y = -2.55

# card title, which glass it claims (index into P.GLASSES)
ROUTES = (
    ("multiply it", 2),           # milk: the faintest, so a cascade
    ("accumulate them", 1),       # olive oil: middling, so a bucket
    ("use more light", 0),        # tonic water: plenty, so nothing fancy
)


class S3Options(BaseScene):
    def construct(self):
        title = self.pin_title("What Are Your Only Three Options?")
        self.play(FadeIn(title), run_time=0.9)

        cap = self.caption("One electron, against a noise floor of thousands")
        cap.next_to(title, DOWN, buff=0.34)

        # ---- the problem, carried over from S2 ------------------------------
        prob_y = 2.05
        e_dot = Dot([-0.95, prob_y, 0], radius=0.075, color=theme.ACCENT_2)
        hiss = P.hiss_trace(-0.35, 2.55, prob_y, 0.17,
                            colour=theme.NEGATIVE, width=1.4)
        ratio = self.annotation("1  vs  3,000", color=theme.MUTED)
        ratio.move_to([-2.75, prob_y, 0])

        self.play(FadeIn(cap), FadeIn(e_dot), FadeIn(hiss), FadeIn(ratio),
                  run_time=1.0)
        self.wait(6.6)

        # ---- three branches --------------------------------------------------
        cap2 = self.caption("Three places to attack it, and no others")
        cap2.next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap2, shift=UP * 0.25),
                  run_time=0.8)
        cap = cap2

        for i, (name, gi) in enumerate(ROUTES):
            x = CARD_X[i]
            card = RoundedRectangle(
                width=CARD_W, height=CARD_H, corner_radius=0.14,
                stroke_color=theme.MUTED, stroke_width=2,
                fill_color=theme.MUTED, fill_opacity=0.04,
            ).move_to([x, CARD_Y, 0])
            branch = Arrow([-0.6 + x * 0.10, prob_y - 0.42, 0],
                           [x, CARD_Y + CARD_H / 2 + 0.06, 0],
                           buff=0.06, color=theme.MUTED, stroke_width=2.5,
                           max_tip_length_to_length_ratio=0.10)
            label = self.annotation(name, color=theme.HIGHLIGHT)
            label.move_to([x, CARD_Y + CARD_H / 2 - 0.42, 0])
            art = self._route_art(i, [x, CARD_Y - 0.36, 0])
            self.play(FadeIn(branch), FadeIn(card), FadeIn(label),
                      FadeIn(art), run_time=0.8)
            self.wait(5.4)

        # ---- and which one is right depends on the glass --------------------
        cap3 = self.caption("Which one is right depends on how much light you have")
        cap3.next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap3, shift=UP * 0.25),
                  run_time=0.8)
        cap = cap3

        glasses = VGroup()
        names = VGroup()
        for i, (_, gi) in enumerate(ROUTES):
            glasses.add(P.glass(gi, [CARD_X[i], GLASS_Y, 0]).scale(0.78))
            names.add(self.annotation(P.GLASSES[gi][0], color=theme.MUTED)
                      .scale(0.9)
                      .move_to([CARD_X[i], GLASS_Y - 0.92, 0]))
        self.play(FadeIn(glasses), FadeIn(names), run_time=1.0)
        self.wait(6.4)

        takeaway = self.conclusion(
            "Three escapes, and every detector ever built is one of them")
        self.play(FadeIn(takeaway), run_time=0.9)
        self.wait(2.6)

    def _route_art(self, which, centre):
        """A small diagram per route, each attacking a different part of S2."""
        c = np.asarray(centre, dtype=float)
        g = VGroup()
        if which == 0:
            # one electron fans into many, before the wire
            g.add(Dot(c + [-1.35, 0, 0], radius=0.07, color=theme.ACCENT_2))
            for k, dy in enumerate(np.linspace(-0.52, 0.52, 5)):
                g.add(Line(c + [-1.22, 0, 0], c + [0.05, dy, 0],
                           color=theme.ACCENT_2, stroke_width=1.6,
                           stroke_opacity=0.55))
            for dy in np.linspace(-0.58, 0.58, 9):
                g.add(Dot(c + [0.55, dy * 0.92, 0], radius=0.055,
                          color=theme.ACCENT_2))
        elif which == 1:
            # electrons dropping into a well and staying there
            g.add(P.well(c + [0.35, -0.08, 0], w=0.95, h=1.15))
            g.add(P.well_fill(c + [0.35, -0.08, 0], 0.62, w=0.95, h=1.15))
            for dx in (-1.15, -0.75, -0.35):
                g.add(Dot(c + [dx, 0.62, 0], radius=0.055,
                          color=theme.ACCENT_2))
        else:
            # simply more arriving
            rng = np.random.default_rng(5)
            for _ in range(26):
                g.add(Dot(c + [rng.uniform(-1.5, 1.5),
                               rng.uniform(-0.62, 0.62), 0],
                          radius=0.055, color=theme.HIGHLIGHT,
                          fill_opacity=0.9))
        return g
