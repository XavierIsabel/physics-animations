"""Ep III.1 S11 - When does gain start hurting?

The reversal. Gain is free money below the crossover and pure cost above it, and
the same operating point can be walked from one side to the other without buying
anything.

Every number on screen comes from `shared.detect.snr`, evaluated live rather
than written down:

  at 0.3 e-/pixel/frame:  no gain 0.19,  with gain 0.39   (gain roughly doubles)
  at 100 e-/pixel/frame:  no gain 9.89,  with gain 7.07   (gain costs 1/sqrt(2))

The second pair is the whole scene. "Gain hurts" is not a slogan: it is 9.89
becoming 7.07 while nothing else about the camera changed. `F = 2` for a
well-developed avalanche, and Appendix A's convention has F multiplying
VARIANCE, so the penalty comes out as sqrt(2) rather than 2 (tests/test_detect.py
checks that snr(eta=0.8, F=2) equals snr(eta=0.4, F=1) exactly, which is the
"same as halving your quantum efficiency" claim).

The plot is `_parts.noise_curves`, identical to S10's, so this crossing is
provably the one the viewer already watched.

Render:  uv run manim render projects/05_detectors/s11_gain.py S11Gain -pql
"""

from __future__ import annotations

import pathlib
import sys

import numpy as np
from manim import (
    DOWN, UP,
    Arrow, DashedLine, Dot, FadeIn, FadeOut, Line, VGroup, ValueTracker,
    always_redraw, rate_functions,
)

from shared import theme
from shared.detect import crossover_flux, snr
from shared.scenes import BaseScene

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _parts as P                                                # noqa: E402

SIGMA_R = 1.5
F_GAIN = 2.0                       # a well-developed avalanche, variance sense
N_CROSS = crossover_flux(SIGMA_R)  # 2.25 e-/pixel/frame
N_LOW, N_HIGH = 0.3, 100.0

READ_X = P.NP_X0 + 1.70            # the readout lives in the plot's empty
READ_Y = P.NP_Y0 + 3.30            # upper-left corner


def snr_pair(n):
    """(without gain, with gain) at n detected electrons per pixel per frame."""
    return (snr(n, F=1.0, sigma_r=SIGMA_R),
            snr(n, F=F_GAIN, sigma_r=0.0))


class S11Gain(BaseScene):
    def construct(self):
        title = self.pin_title("When Does Gain Start Hurting?")
        self.play(FadeIn(title), run_time=0.9)

        cap = self.caption("The same crossing, with a number on it")
        cap.next_to(title, DOWN, buff=0.34)

        axes = P.noise_axes()
        read, shot, total = P.noise_curves(SIGMA_R)
        ticks = VGroup()
        for n, s in ((1, "1"), (100, "100"), (10_000, "10,000")):
            x = float(P.np_x(n))
            ticks.add(Line([x, P.NP_Y0, 0], [x, P.NP_Y0 - 0.13, 0],
                           color=theme.MUTED, stroke_width=2))
            ticks.add(self.annotation(s, color=theme.MUTED).scale(0.78)
                      .move_to([x, P.NP_Y0 - 0.40, 0]))
        xlab = self.annotation("electrons per pixel per frame →",
                               color=theme.MUTED)
        xlab.scale(0.9).move_to([P.NP_X0 + P.NP_W - 2.0, P.NP_Y0 + 0.40, 0])

        cross_x = float(P.np_x(N_CROSS))
        crossing = VGroup(
            DashedLine([cross_x, P.NP_Y0, 0], [cross_x, P.NP_Y0 + P.NP_H - 0.20, 0],
                       color=theme.MUTED, stroke_width=2, dash_length=0.12),
        )
        cross_lab = self.annotation(
            f"read noise {SIGMA_R} e⁻\nso they cross at {N_CROSS:.2f} e⁻",
            color=theme.FG).scale(0.92)
        cross_lab.move_to([P.NP_X0 + P.NP_W - 1.85, P.NP_Y0 + P.NP_H - 0.45, 0])

        self.play(FadeIn(cap), FadeIn(axes), FadeIn(ticks), FadeIn(xlab),
                  FadeIn(read), FadeIn(shot), FadeIn(total), run_time=1.2)
        self.play(FadeIn(crossing), FadeIn(cross_lab), run_time=0.8)
        self.wait(9.6)

        # ---- an operating point, and a switch labelled "gain" ---------------
        op = ValueTracker(N_LOW)
        gain_on = ValueTracker(0.0)

        marker = always_redraw(lambda: Dot(
            [float(P.np_x(op.get_value())),
             float(P.np_y(np.sqrt(op.get_value() + SIGMA_R ** 2))), 0],
            radius=0.11, color=theme.ACCENT_1))

        readout = always_redraw(lambda: self.annotation(
            self._readout_text(op.get_value(), gain_on.get_value()),
            color=theme.FG).scale(0.95).move_to([READ_X, READ_Y, 0]))

        cap2 = self.caption("Below the crossing, gain is free money")
        cap2.next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap2, shift=UP * 0.25),
                  run_time=0.8)
        cap = cap2
        self.add(marker, readout)
        self.wait(2.2)
        self.play(gain_on.animate.set_value(1.0), run_time=1.0)
        self.wait(8.8)

        # ---- and above it, the same switch costs you --------------------------
        cap3 = self.caption("Above it, the same switch costs you")
        cap3.next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap3, shift=UP * 0.25),
                  gain_on.animate.set_value(0.0), run_time=0.9)
        cap = cap3
        self.play(op.animate.set_value(N_HIGH), run_time=2.0,
                  rate_func=rate_functions.ease_in_out_sine)
        self.wait(3.0)
        self.play(gain_on.animate.set_value(1.0), run_time=1.0)
        self.wait(11.2)

        # ---- and you can walk yourself across the line -----------------------
        cap4 = self.caption("And the crossing is not a property of your sample")
        cap4.next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap4, shift=UP * 0.25),
                  gain_on.animate.set_value(0.0), run_time=0.9)
        cap = cap4
        self.play(op.animate.set_value(N_LOW), run_time=1.4)
        self.wait(3.0)

        moves = (("bin 2 × 2", 4.0), ("halve the frame rate", 2.0))
        note = None
        for label, factor in moves:
            new = self.annotation(label, color=theme.ACCENT_1).scale(0.95)
            new.move_to([cross_x - 1.35, P.NP_Y0 + 0.42, 0])
            if note is None:
                self.play(FadeIn(new), run_time=0.6)
            else:
                self.play(FadeOut(note, shift=UP * 0.2),
                          FadeIn(new, shift=UP * 0.2), run_time=0.6)
            note = new
            self.play(op.animate.set_value(op.get_value() * factor),
                      run_time=1.5, rate_func=rate_functions.ease_in_out_sine)
            self.wait(4.4)

        self.wait(5.2)

        takeaway = self.conclusion("Above the crossover, gain is dead weight")
        self.play(FadeIn(takeaway), run_time=0.9)
        self.wait(3.0)

        for m in (marker, readout):
            m.clear_updaters()

    def _readout_text(self, n, gain):
        plain, gained = snr_pair(n)
        if gain < 0.5:
            return (f"signal {n:.2f} e⁻\nsignal to noise {plain:.2f}\n"
                    f"gain off")
        verdict = "better" if gained > plain else "worse"
        return (f"signal {n:.2f} e⁻\nsignal to noise {plain:.2f}\n"
                f"with gain {gained:.2f}   ({verdict})")
