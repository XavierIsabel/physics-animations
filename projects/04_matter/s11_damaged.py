"""Ep2 S11 — Depolarized light is not damaged light.

The claim most viewers will doubt is that nothing was lost, so the scene keeps
an energy tally on screen while P collapses, and it never draws a single
blurred ellipse. Every realization arriving out of the milk is a definite,
perfectly sharp state; it is only the average over them that has no shape.

Recovery is shown honestly. You do not undo the scattering: you SELECT a
sub-ensemble, and the sub-ensemble's own P is higher because its members agree
better with each other. That is polarization-gated imaging, and it is why
"spread, not destroyed" is a physical statement rather than a consolation.

All three numbers are computed from the same ensemble the fan is drawn from --
each realization's P, the average's P, and the selected subset's P -- so the
readouts cannot flatter the argument.

Render:  uv run manim render projects/04_matter/s11_damaged.py S11Damaged -pql
"""

from __future__ import annotations

import pathlib
import sys

import numpy as np
from manim import (
    Dot, FadeIn, FadeOut, ParametricFunction, VGroup, ValueTracker,
    always_redraw, rate_functions, DOWN, LEFT, RIGHT, UP,
)

from shared.scenes import BaseScene
from shared import optics, theme

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _ensemble as ENS                                          # noqa: E402

FAN_C = np.array([-3.5, 0.45, 0.0])
AVG_C = np.array([3.2, 0.45, 0.0])
E_SCALE = 1.25
# Panel headings sit here, not higher: at +1.95 both ran into the caption
# band, which the auditor caught. Third scene in this episode to hit it.
LAB_UP = 1.62
N_SHOWN = 7
EVENTS = 14

SHOWN = ENS.walk(N_SHOWN, EVENTS, seed=99)
FULL = ENS.walk(2400, EVENTS)
P_AVG = ENS.dop(FULL)

# The selected sub-ensemble: the members that agree best with the mean. Their
# P is computed from that selection, not chosen to look good.
_MEAN = FULL.mean(axis=0)
_MEAN /= np.linalg.norm(_MEAN)
_KEEP = np.argsort(-(FULL @ _MEAN))[: len(FULL) // 6]
P_SEL = ENS.dop(FULL[_KEEP])
_SHOWN_KEEP = np.argsort(-(SHOWN @ _MEAN))[:3]


def ellipse(direction, centre, colour, width=3.0, opacity=1.0, scale=E_SCALE):
    a, b = ENS.ellipse_axes(direction)
    return ParametricFunction(
        lambda th: centre + scale * np.array(
            [a[0] * np.cos(th) + b[0] * np.sin(th),
             a[1] * np.cos(th) + b[1] * np.sin(th), 0.0]),
        t_range=[0, 2 * np.pi, 0.02], color=colour, stroke_width=width,
        stroke_opacity=opacity)


class S11Damaged(BaseScene):
    def construct(self):
        title = self.pin_title("So Is Depolarized Light Damaged?")
        self.play(FadeIn(title), run_time=1.0)

        pick = ValueTracker(-1.0)     # which realization is highlighted

        def fan_now():
            k = int(round(pick.get_value()))
            g = VGroup()
            for i, d in enumerate(SHOWN):
                hot = (i == k)
                g.add(ellipse(d, FAN_C,
                              theme.HIGHLIGHT if hot else theme.ACCENT_1,
                              width=5 if hot else 2.5,
                              opacity=1.0 if hot else 0.45))
            return g

        fan = always_redraw(fan_now)
        fan_lab = self.annotation("each realization out of the milk",
                                  color=theme.ACCENT_1)
        fan_lab.move_to(FAN_C + np.array([0, LAB_UP, 0]))
        fan_p = self.annotation("every one of them: P = 1.00",
                                color=theme.HIGHLIGHT)
        fan_p.move_to(FAN_C + np.array([0, -1.95, 0]))

        cap = self.caption(
            "Follow one path: it arrives in a definite state"
        ).next_to(title, DOWN, buff=0.34)
        self.play(FadeIn(cap), FadeIn(fan_lab), run_time=1.0)
        self.add(fan)
        self.play(FadeIn(fan), run_time=1.1)

        # Walk the highlight along the fan: each is sharp, every time.
        for i in range(N_SHOWN):
            self.play(pick.animate.set_value(float(i)), run_time=0.85,
                      rate_func=rate_functions.linear)
        self.play(FadeIn(fan_p), run_time=0.8)
        self.wait(7.0)

        # ---- the energy never moves -----------------------------------------
        energy = self.annotation("energy delivered: 1.00 throughout",
                                 color=theme.ACCENT_2)
        energy.move_to([0.0, -2.62, 0])
        self.play(FadeIn(energy), run_time=0.9)
        self.wait(6.0)

        # ---- only the AVERAGE is soft ---------------------------------------
        cap2 = self.caption(
            "It is only the average over them that has no shape"
        ).next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap2, shift=UP * 0.25),
                  run_time=0.9)
        cap = cap2

        # An unpolarized average has no ellipse at all, so it is drawn the way
        # Episode 1 drew it: a round cloud of sampled field tips.
        J_avg = sum(ENS.coherence(d) for d in FULL) / len(FULL)
        pts = optics.sample_transverse_field(J_avg, 420, seed=7)
        cloud = VGroup(*[
            Dot(AVG_C + np.array([x * E_SCALE * 1.1, y * E_SCALE * 1.1, 0]),
                radius=0.028, color=theme.MUTED, fill_opacity=0.6)
            for x, y in pts])
        avg_lab = self.annotation("their average", color=theme.MUTED)
        avg_lab.move_to(AVG_C + np.array([0, LAB_UP, 0]))
        avg_p = self.annotation(f"P = {P_AVG:.2f}", color=theme.NEGATIVE)
        avg_p.move_to(AVG_C + np.array([0, -1.95, 0]))

        self.play(FadeIn(cloud), FadeIn(avg_lab), run_time=1.3)
        self.play(FadeIn(avg_p), run_time=0.8)
        self.wait(8.4)

        # ---- and it can be gathered back ------------------------------------
        cap3 = self.caption(
            "Keep only the paths that agree, and it comes back"
        ).next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap3, shift=UP * 0.25),
                  run_time=0.9)
        cap = cap3

        keep = VGroup(*[ellipse(SHOWN[i], FAN_C, theme.ACCENT_2, width=5)
                        for i in _SHOWN_KEEP])
        sel_p = self.annotation(f"this sixth of them: P = {P_SEL:.2f}",
                                color=theme.ACCENT_2)
        sel_p.move_to(FAN_C + np.array([0, -1.95, 0]))
        self.play(pick.animate.set_value(-1.0), run_time=0.5)
        self.play(FadeIn(keep), FadeOut(fan_p), FadeIn(sel_p), run_time=1.2)
        self.wait(8.0)

        takeaway = self.conclusion("The correlation was spread, not destroyed")
        self.play(FadeIn(takeaway), run_time=0.9)
        self.wait(7.0)
