"""Ep III.1 S10 - So what does winning look like?

S9 established a floor that belongs to the light. This scene draws what that
does to the goal: you are not trying to build a detector with no noise, you are
trying to push the detector's own noise below the light's.

Three curves, and the third is the one that matters:

  read  = sigma_r, flat, the same whether one photon arrives or a million
  shot  = sqrt(N), slope one half
  total = sqrt(N + sigma_r^2), which is what you actually measure

The total is drawn last and in the foreground colour because it is the only one
you can observe. It visibly hugs the red line on the left and the amber line on
the right, and the handover happens where they cross -- so "shot-noise limited"
arrives as a name for something already watched rather than as a definition.

Axes come from `_parts.noise_curves`, shared with S11, so the crossover S11 puts
a number on is provably this crossing.

Render:  uv run manim render projects/05_detectors/s10_winning.py S10Winning -pql
"""

from __future__ import annotations

import pathlib
import sys

import numpy as np
from manim import (
    DOWN, UP,
    DashedLine, Dot, FadeIn, FadeOut, Line, Polygon, VGroup,
)

from shared import theme
from shared.detect import crossover_flux
from shared.scenes import BaseScene

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _parts as P                                                # noqa: E402

SIGMA_R = 1.5
N_CROSS = crossover_flux(SIGMA_R)      # 2.25 electrons


class S10Winning(BaseScene):
    def construct(self):
        title = self.pin_title("So What Does Winning Look Like?")
        self.play(FadeIn(title), run_time=0.9)

        cap = self.caption("Not less noise: the detector's noise below the light's")
        cap.next_to(title, DOWN, buff=0.34)

        axes = P.noise_axes()
        xlab = self.annotation("photons detected →", color=theme.MUTED)
        xlab.scale(0.9).move_to([P.NP_X0 + P.NP_W - 1.45, P.NP_Y0 + 1.95, 0])
        ylab = self.annotation("noise", color=theme.MUTED)
        ylab.scale(0.9).move_to([P.NP_X0 - 0.55, P.NP_Y0 + P.NP_H - 0.15, 0])

        ticks = VGroup()
        for n, s in ((1, "1"), (100, "100"), (10_000, "10,000")):
            x = float(P.np_x(n))
            ticks.add(Line([x, P.NP_Y0, 0], [x, P.NP_Y0 - 0.13, 0],
                           color=theme.MUTED, stroke_width=2))
            ticks.add(self.annotation(s, color=theme.MUTED).scale(0.78)
                      .move_to([x, P.NP_Y0 - 0.40, 0]))

        self.play(FadeIn(cap), FadeIn(axes), FadeIn(xlab), FadeIn(ylab),
                  FadeIn(ticks), run_time=1.0)
        self.wait(6.4)

        read, shot, total = P.noise_curves(SIGMA_R)

        read_lab = self.annotation(f"the detector's own noise, {SIGMA_R} e⁻",
                                   color=theme.NEGATIVE)
        read_lab.scale(0.9).move_to(
            [float(P.np_x(0.7)), float(P.np_y(SIGMA_R)) - 0.52, 0])
        self.play(FadeIn(read), FadeIn(read_lab), run_time=1.0)
        self.wait(6.6)

        shot_lab = self.annotation("the light's own randomness, √N",
                                   color=theme.HIGHLIGHT)
        shot_lab.scale(0.9).move_to(
            [float(P.np_x(6000)), float(P.np_y(np.sqrt(6000))) + 0.52, 0])
        self.play(FadeIn(shot), FadeIn(shot_lab), run_time=1.2)
        self.wait(5.4)

        # ---- what you actually measure ---------------------------------------
        cap2 = self.caption("What you measure is whichever of them is larger")
        cap2.next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap2, shift=UP * 0.25),
                  run_time=0.8)
        cap = cap2

        self.play(FadeIn(total), run_time=1.4)

        cross_x = float(P.np_x(N_CROSS))
        crossing = VGroup(
            DashedLine([cross_x, P.NP_Y0, 0],
                       [cross_x, P.NP_Y0 + P.NP_H - 0.30, 0],
                       color=theme.MUTED, stroke_width=2, dash_length=0.12),
            Dot([cross_x, float(P.np_y(SIGMA_R)), 0], radius=0.09,
                color=theme.FG),
        )
        self.play(FadeIn(crossing), run_time=0.7)
        self.wait(4.2)

        left = self.annotation("your instrument\nis the problem",
                               color=theme.NEGATIVE)
        left.scale(0.92).move_to([cross_x - 2.30, P.NP_Y0 + 2.55, 0])
        right = self.annotation("the instrument has\nbecome invisible",
                                color=theme.HIGHLIGHT)
        right.scale(0.92).move_to([cross_x + 4.55, P.NP_Y0 + 0.55, 0])
        self.play(FadeIn(left), run_time=0.7)
        self.wait(3.6)
        self.play(FadeIn(right), run_time=0.7)
        self.wait(9.4)

        # ---- and only now does it get a name ---------------------------------
        cap3 = self.caption("And only then does collecting more photons help")
        cap3.next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap3, shift=UP * 0.25),
                  run_time=0.8)
        cap = cap3

        named = self.annotation("shot-noise limited", color=theme.HIGHLIGHT)
        named.move_to([cross_x + 3.35, P.NP_Y0 + 2.55, 0])
        self.play(FadeIn(named), run_time=0.8)
        self.wait(9.6)

        takeaway = self.conclusion(
            "You have won when the detector has become invisible")
        self.play(FadeIn(takeaway), run_time=0.9)
        self.wait(3.8)
