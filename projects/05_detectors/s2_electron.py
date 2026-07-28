"""Ep III.1 S2 - How do you weigh one electron?

The episode's obstruction. One photon frees exactly one electron, and one
electron is smaller than the noise of anything you can connect it to.

The argument is carried by a RESCALE, not by a caption. The electron's charge is
first drawn on an axis that runs to two electrons, where it is a perfectly
respectable bar. Then the axis is rescaled to hold the amplifier's noise, and
the viewer watches their electron collapse into the baseline while the noise
fills the panel. "Draw both to the same scale" is a thing that happens on
screen, and the collapse is the whole obstruction. The axis-top readout is
placed prominently rather than tucked in a corner, because it is the only thing
telling the viewer that the electron shrank because the RULER changed and not
because the electron did.

The hiss comes from `_parts.hiss_trace`, generated once at import, so S4 can
show the identical noise and make its own point: it did not change, it stopped
mattering.

Render:  uv run manim render projects/05_detectors/s2_electron.py S2Electron -pql
"""

from __future__ import annotations

import pathlib
import sys

import numpy as np
from manim import (
    DOWN, UP,
    Arrow, Dot, FadeIn, FadeOut, Line, Polygon, Rectangle, VGroup,
    ValueTracker, always_redraw, rate_functions,
)

from shared import theme
from shared.scenes import BaseScene

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _parts as P                                                # noqa: E402

# The chain runs across the top band, the comparison sits below it.
# Two columns: the chain and its noise on the left, the comparison on the right.
BEAM_Y = 1.95
SLAB_X, AMP_X = -5.85, -3.60
LABEL_Y = 1.05
HISS_Y = -0.45                # the trace sits well clear of the caption band

PY0, PH = -2.40, 3.05         # baseline and full height of the electron axis
E_X, H_X = 2.45, 5.15         # bar centres
BAR_W = 1.10
HISS_E = 3000.0               # electrons rms of amplifier noise
AXIS_START, AXIS_END = 2.0, 3500.0


class S2Electron(BaseScene):
    def construct(self):
        title = self.pin_title("How Do You Weigh One Electron?")
        self.play(FadeIn(title), run_time=0.9)

        cap = self.caption("One photon frees exactly one electron")
        cap.next_to(title, DOWN, buff=0.34)

        # ---- photon in, electron out ---------------------------------------
        slab = Rectangle(width=0.55, height=1.25, stroke_color=theme.MUTED,
                         stroke_width=2, fill_color=theme.MUTED,
                         fill_opacity=0.08).move_to([SLAB_X, BEAM_Y, 0])
        photon = Dot([-6.85, BEAM_Y, 0], radius=0.075, color=theme.HIGHLIGHT)
        electron = Dot([SLAB_X, BEAM_Y, 0], radius=0.075, color=theme.ACCENT_2)
        e_lab = self.annotation("1 electron\n1.6 × 10⁻¹⁹ C", color=theme.ACCENT_2)
        e_lab.move_to([SLAB_X, LABEL_Y - 0.16, 0])

        self.play(FadeIn(cap), FadeIn(slab), FadeIn(photon), run_time=0.9)
        self.play(photon.animate.move_to([SLAB_X, BEAM_Y, 0]), run_time=1.0,
                  rate_func=rate_functions.linear)
        self.remove(photon)
        self.play(FadeIn(electron, scale=2.0), run_time=0.5)
        self.play(FadeIn(e_lab), run_time=0.7)
        self.wait(9.4)

        # ---- a wire and an amplifier, because you have to -------------------
        cap2 = self.caption("Something has to turn it into a number")
        cap2.next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap2, shift=UP * 0.25),
                  run_time=0.8)
        cap = cap2

        wire = Line([SLAB_X + 0.30, BEAM_Y, 0], [AMP_X - 0.42, BEAM_Y, 0],
                    color=theme.MUTED, stroke_width=3)
        amp = Polygon([AMP_X - 0.42, BEAM_Y + 0.58, 0],
                      [AMP_X - 0.42, BEAM_Y - 0.58, 0],
                      [AMP_X + 0.66, BEAM_Y, 0],
                      stroke_color=theme.MUTED, stroke_width=2.5,
                      fill_color=theme.MUTED, fill_opacity=0.07)
        amp_lab = self.annotation("amplifier", color=theme.MUTED)
        amp_lab.move_to([AMP_X + 0.05, LABEL_Y, 0])

        self.play(FadeIn(wire), run_time=0.6)
        self.play(electron.animate.move_to([AMP_X - 0.42, BEAM_Y, 0]),
                  run_time=1.1, rate_func=rate_functions.linear)
        self.play(FadeIn(amp), FadeIn(amp_lab), run_time=0.8)
        self.wait(8.8)

        # ---- the hiss it brings with it -------------------------------------
        cap3 = self.caption("Every amplifier has its own hiss")
        cap3.next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap3, shift=UP * 0.25),
                  run_time=0.8)
        cap = cap3

        # Amplitude 0.15, not 0.40: at 0.40 the trace spiked into the caption
        # band and swamped the bar comparison, which is the actual content.
        hiss = P.hiss_trace(-6.45, -0.85, HISS_Y, 0.15,
                            colour=theme.NEGATIVE, width=1.4)
        hiss_lab = self.annotation("about 3,000 electrons", color=theme.NEGATIVE)
        hiss_lab.move_to([-3.65, HISS_Y - 1.02, 0])
        self.play(FadeIn(hiss), run_time=0.9)
        self.play(FadeIn(hiss_lab), run_time=0.6)
        self.wait(5.8)

        # ---- now draw both to the same scale --------------------------------
        cap4 = self.caption("Now draw both to the same scale")
        cap4.next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap4, shift=UP * 0.25),
                  run_time=0.8)
        cap = cap4

        top = ValueTracker(AXIS_START)     # electrons at the top of the axis
        show_hiss = ValueTracker(0.0)

        axis = Line([E_X - 1.45, PY0, 0], [H_X + 1.45, PY0, 0],
                    color=theme.MUTED, stroke_width=2)

        def bar(value, x, colour):
            h = float(np.clip(value / top.get_value(), 0.0, 1.0)) * PH
            if h <= 0:
                return VGroup()
            return Rectangle(width=BAR_W, height=h, stroke_width=0,
                             fill_color=colour, fill_opacity=0.85
                             ).move_to([x, PY0 + h / 2, 0])

        e_bar = always_redraw(lambda: bar(1.0, E_X, theme.ACCENT_2))
        h_bar = always_redraw(
            lambda: bar(HISS_E * show_hiss.get_value(), H_X, theme.NEGATIVE))

        # The ruler, stated large and on its own: the electron shrinks because
        # THIS changed, not because the electron did.
        ruler = always_redraw(lambda: self.annotation(
            f"axis top\n{top.get_value():,.0f} electrons", color=theme.MUTED
        ).move_to([(E_X + H_X) / 2, PY0 + 3.90, 0]))

        e_tag = self.annotation("your electron", color=theme.ACCENT_2)
        e_tag.move_to([E_X, PY0 - 0.40, 0])
        h_tag = self.annotation("amplifier hiss", color=theme.NEGATIVE)
        h_tag.move_to([H_X, PY0 - 0.40, 0])

        self.play(FadeIn(axis), FadeIn(e_tag), run_time=0.7)
        self.add(e_bar, h_bar, ruler)
        self.wait(2.8)

        # The rescale IS the argument. Nothing is redrawn by hand.
        self.play(FadeIn(h_tag), show_hiss.animate.set_value(1.0),
                  top.animate.set_value(AXIS_END),
                  run_time=3.6, rate_func=rate_functions.ease_in_out_sine)
        self.wait(3.2)

        arrow = Arrow([E_X, PY0 + 1.05, 0], [E_X, PY0 + 0.12, 0],
                      buff=0.05, color=theme.ACCENT_2, stroke_width=3,
                      max_tip_length_to_length_ratio=0.24)
        gone = self.annotation("it is still there", color=theme.ACCENT_2)
        gone.move_to([E_X, PY0 + 1.42, 0])
        self.play(FadeIn(arrow), FadeIn(gone), run_time=0.8)
        self.wait(4.6)

        takeaway = self.conclusion(
            "One electron is smaller than the noise of anything you connect to it")
        self.play(FadeIn(takeaway), run_time=0.9)
        self.wait(3.8)

        for m in (e_bar, h_bar, ruler):
            m.clear_updaters()
