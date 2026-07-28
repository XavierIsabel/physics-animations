"""Ep III.1 S8 - What if you have plenty of light?

The third escape, and the scene that separates two things people routinely
conflate: quantum efficiency and sensitivity.

The whole scene turns on a comparison that has to be run twice, with opposite
results, or it is just an assertion:

* Give both detectors PLENTY of photons and the photodiode wins outright, on
  the QE bars: ~90% against ~30%.
* Give both detectors ONE photon and the photodiode loses completely. Its single
  electron disappears into the hiss (the same hiss from S2, at the same scale);
  the tube's million-electron pulse towers over it.

Same two devices, same axis, opposite verdicts. That is what "these are
different properties" means, and running it in both directions is the only way
to show it rather than say it.

Render:  uv run manim render projects/05_detectors/s8_photodiode.py S8Photodiode -pql
"""

from __future__ import annotations

import pathlib
import sys

import numpy as np
from manim import (
    DOWN, RIGHT, UP,
    Arrow, Dot, FadeIn, FadeOut, Line, Rectangle, RoundedRectangle, VGroup,
    rate_functions,
)

from shared import theme
from shared.scenes import BaseScene

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _parts as P                                                # noqa: E402

QE_DIODE, QE_PMT = 0.90, 0.30
GAIN_PMT = 1.0e6
HISS_E = 3000.0

JX, JY = -3.05, 1.15                  # the junction diagram
BX0, BH = -0.30, 2.05                 # QE bars: baseline and full height
B_X = (2.55, 5.15)


class S8Photodiode(BaseScene):
    def construct(self):
        title = self.pin_title("What If You Have Plenty of Light?")
        self.play(FadeIn(title), run_time=0.9)

        cap = self.caption("A photon in, an electron out, and nothing else")
        cap.next_to(title, DOWN, buff=0.34)

        glass = P.glass(0, [-6.20, JY, 0]).scale(0.92)
        glass_lab = self.annotation("tonic water", color=theme.MUTED)
        glass_lab.scale(0.85).move_to([-6.20, JY - 1.28, 0])

        # ---- the junction ----------------------------------------------------
        bulk = Rectangle(width=3.30, height=1.90, stroke_color=theme.MUTED,
                         stroke_width=2, fill_color=theme.MUTED,
                         fill_opacity=0.06).move_to([JX, JY, 0])
        depletion = Rectangle(width=0.95, height=1.90, stroke_width=0,
                              fill_color=theme.ACCENT_5, fill_opacity=0.16
                              ).move_to([JX, JY, 0])
        field = VGroup(*[
            Arrow([JX + 0.42, JY + dy, 0], [JX - 0.42, JY + dy, 0], buff=0,
                  color=theme.ACCENT_5, stroke_width=2,
                  max_tip_length_to_length_ratio=0.16)
            for dy in (-0.55, 0.0, 0.55)])
        si_lab = self.annotation("silicon", color=theme.MUTED)
        si_lab.scale(0.85).move_to([JX, JY - 1.28, 0])

        self.play(FadeIn(cap), FadeIn(glass), FadeIn(glass_lab),
                  FadeIn(bulk), FadeIn(depletion), FadeIn(field),
                  FadeIn(si_lab), run_time=1.1)

        photon = Dot([-4.95, JY + 0.55, 0], radius=0.07, color=theme.HIGHLIGHT)
        self.play(FadeIn(photon), run_time=0.3)
        self.play(photon.animate.move_to([JX + 0.15, JY + 0.10, 0]),
                  run_time=0.8, rate_func=rate_functions.linear)
        self.remove(photon)

        electron = Dot([JX + 0.15, JY + 0.10, 0], radius=0.07,
                       color=theme.ACCENT_2)
        hole = Dot([JX + 0.15, JY + 0.10, 0], radius=0.07,
                   color=theme.ACCENT_3)
        self.play(FadeIn(electron), FadeIn(hole), run_time=0.4)
        self.play(electron.animate.move_to([JX - 1.45, JY + 0.10, 0]),
                  hole.animate.move_to([JX + 1.45, JY + 0.10, 0]),
                  run_time=1.1)
        self.wait(16.0)

        # ---- plenty of light: the photodiode wins --------------------------
        cap2 = self.caption("Given plenty of photons, the diode wins outright")
        cap2.next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap2, shift=UP * 0.25),
                  run_time=0.8)
        cap = cap2

        axis = Line([B_X[0] - 1.30, BX0, 0], [B_X[1] + 1.30, BX0, 0],
                    color=theme.MUTED, stroke_width=2)
        bars = VGroup()
        for x, qe, colour, name in (
                (B_X[0], QE_DIODE, theme.ACCENT_2, "photodiode"),
                (B_X[1], QE_PMT, theme.NEGATIVE, "photomultiplier")):
            h = qe * BH
            bars.add(Rectangle(width=1.05, height=h, stroke_width=0,
                               fill_color=colour, fill_opacity=0.85
                               ).move_to([x, BX0 + h / 2, 0]))
            bars.add(self.annotation(f"{qe * 100:.0f}%", color=colour)
                     .move_to([x, BX0 + h + 0.32, 0]))
            bars.add(self.annotation(name, color=theme.MUTED).scale(0.88)
                     .move_to([x, BX0 - 0.38, 0]))
        qe_lab = self.annotation("of arriving photons, how many convert",
                                 color=theme.MUTED)
        qe_lab.scale(0.9).move_to([(B_X[0] + B_X[1]) / 2, BX0 + BH + 0.40, 0])

        self.play(FadeIn(axis), run_time=0.5)
        self.play(FadeIn(bars), FadeIn(qe_lab), run_time=1.1)
        self.wait(15.0)

        # ---- one photon: the photodiode loses completely -------------------
        cap3 = self.caption("Now give each of them exactly one photon")
        cap3.next_to(title, DOWN, buff=0.34)
        old = VGroup(glass, glass_lab, bulk, depletion, field, si_lab,
                     electron, hole, axis, bars, qe_lab)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap3, shift=UP * 0.25),
                  FadeOut(old), run_time=1.0)
        cap = cap3

        panels = VGroup()
        for x, name, colour in ((-3.55, "photodiode", theme.ACCENT_2),
                                (3.55, "photomultiplier", theme.NEGATIVE)):
            panels.add(RoundedRectangle(
                width=6.20, height=3.05, corner_radius=0.14,
                stroke_color=theme.MUTED, stroke_width=2,
                fill_color=theme.MUTED, fill_opacity=0.03,
            ).move_to([x, 0.35, 0]))
            panels.add(self.annotation(name, color=colour)
                       .move_to([x, 2.12, 0]))
        self.play(FadeIn(panels), run_time=0.8)

        # One photon into each.
        ph = VGroup(Dot([-3.55, 2.55, 0], radius=0.075, color=theme.HIGHLIGHT),
                    Dot([3.55, 2.55, 0], radius=0.075, color=theme.HIGHLIGHT))
        self.play(FadeIn(ph), run_time=0.4)
        self.play(ph.animate.shift(DOWN * 1.30), run_time=0.7)
        self.remove(ph)

        # Both outputs on the SAME scale: the hiss from S2, unchanged.
        out_y = 0.10
        traces = VGroup()
        for x in (-3.55, 3.55):
            traces.add(P.hiss_trace(x - 2.70, x + 2.70, out_y, 0.17,
                                    colour=theme.NEGATIVE, width=1.3))
        diode_step = Line([-3.55, out_y, 0], [-3.55, out_y + 0.0009, 0],
                          color=theme.ACCENT_2, stroke_width=4)
        pmt_pulse = Line([3.55, out_y, 0], [3.55, out_y + 1.20, 0],
                         color=theme.HIGHLIGHT, stroke_width=5)

        self.play(FadeIn(traces), run_time=0.8)
        self.play(FadeIn(diode_step), FadeIn(pmt_pulse), run_time=0.8)

        notes = VGroup(
            self.annotation("1 electron, and you will never find it",
                            color=theme.ACCENT_2).scale(0.88)
            .move_to([-3.55, -1.30, 0]),
            self.annotation("1,000,000 electrons", color=theme.HIGHLIGHT)
            .scale(0.88).move_to([3.55, -1.30, 0]),
        )
        self.play(FadeIn(notes), run_time=0.8)
        self.wait(15.5)

        takeaway = self.conclusion(
            "Quantum efficiency and sensitivity are not the same property")
        self.play(FadeIn(takeaway), run_time=0.9)
        self.wait(4.0)
