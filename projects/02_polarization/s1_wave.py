"""S1 — Light is an EM wave, too fast to watch.

Render with (from the repo root):

    uv run manim render projects/02_polarization/s1_wave.py S1Wave -pql
"""

from __future__ import annotations

import numpy as np
from manim import (
    ThreeDAxes, Create, FadeIn, FadeOut, Text, Tex, MathTex, VGroup,
    Rectangle, Arrow, DecimalNumber,
    PI, UP, DOWN, LEFT, RIGHT, rate_functions,
)

from shared.scenes import Base3DScene
from shared.em import EMWave
from shared import theme


class S1Wave(Base3DScene):
    def construct(self):
        self.side_view()
        # x is the propagation axis (long, horizontal); y (depth) and z (vertical)
        # carry the B and E amplitudes.
        axes = ThreeDAxes(x_range=[-4, 4], y_range=[-2, 2], z_range=[-2, 2])
        wave = EMWave(axes, amplitude=1.3, k=2.0)
        self.play(Create(axes), run_time=1.0)
        self.play(Create(wave.e_curve), Create(wave.b_curve), run_time=1.5)

        label = Text("light = electromagnetic wave", font=theme.FONT,
                     font_size=theme.BODY_SIZE, color=theme.FG).to_edge(UP)
        self.add_fixed_in_frame_mobjects(label)
        self.play(wave.phase.animate.set_value(6 * PI),
                  run_time=3, rate_func=rate_functions.linear)

        # "Too fast to measure": ramp frequency up until it blurs.
        fast = Text("~5×10¹⁴ Hz — too fast to measure E(t)", font=theme.FONT,
                    font_size=theme.BODY_SIZE, color=theme.HIGHLIGHT).to_edge(UP)
        self.add_fixed_in_frame_mobjects(fast)
        self.remove(label)
        self.play(wave.phase.animate.set_value(120 * PI),
                  run_time=3, rate_func=rate_functions.ease_in_sine)
        self.wait(0.5)
        self.play(FadeOut(wave), FadeOut(axes), FadeOut(fast))

        # --- All a detector ever hands back is one steady number --------------
        # Screen-space overlay: this is a ThreeDScene, so the panel has to be
        # pinned to the frame or the camera pose would skew it.
        box = Rectangle(width=2.6, height=1.9, stroke_color=theme.ACCENT_4,
                        stroke_width=3, fill_color=theme.ACCENT_4,
                        fill_opacity=0.12).move_to(RIGHT * 3.1)
        beam = Arrow(LEFT * 4.6, box.get_left(), buff=0.1,
                     color=theme.ACCENT_1, stroke_width=5)
        det_lab = Text("detector", font=theme.FONT, font_size=theme.LABEL_SIZE,
                       color=theme.MUTED).next_to(box, DOWN, buff=0.25)
        readout = VGroup(
            MathTex(r"I =", font_size=52, color=theme.HIGHLIGHT),
            DecimalNumber(1.00, num_decimal_places=2, font_size=52,
                          color=theme.HIGHLIGHT),
        ).arrange(RIGHT, buff=0.2).move_to(box.get_center())
        panel = VGroup(beam, box, det_lab, readout)
        caption = Tex(r"all you ever get back is \emph{one steady number}",
                      font_size=36, color=theme.FG).to_edge(DOWN, buff=0.7)

        self.add_fixed_in_frame_mobjects(panel, caption)
        self.remove(panel, caption)          # re-added by the FadeIn below
        self.play(Create(beam), FadeIn(box), FadeIn(det_lab), run_time=1.0)
        self.play(FadeIn(readout), run_time=0.8)
        self.play(FadeIn(caption))
        self.wait(2.5)
