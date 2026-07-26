"""S1 — Light is an EM wave, too fast to watch.

Render with (from the repo root):

    uv run manim render projects/02_polarization/s1_wave.py S1Wave -pql
"""

from __future__ import annotations

from manim import (
    ThreeDAxes, Create, FadeIn, FadeOut, Text, PI, UP, DOWN, rate_functions,
)

from shared.scenes import Base3DScene
from shared.em import EMWave
from shared import theme


class S1Wave(Base3DScene):
    def construct(self):
        self.side_view()
        # x is the propagation axis (long, horizontal); y (depth) and z (vertical)
        # carry the B and E amplitudes.
        # Set the axis *lengths*, not just the ranges. At the default z_length
        # the vertical axis projects up into the pinned top caption and strikes
        # through the text -- and shrinking z_range alone does not help, since
        # manim maps whatever range it is given onto the same screen length
        # (which only scales the wave up to compensate).
        axes = ThreeDAxes(x_range=[-4, 4], y_range=[-2, 2], z_range=[-2, 2],
                          x_length=9.0, y_length=4.0, z_length=4.0)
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
        self.wait(1.5)

        # Land the point on the blurred wave itself: we can never watch E(t).
        # (A detector panel was tried here and cut -- it added a prop without
        # adding an idea, and the blur already carries the whole point.)
        never = Text("we can never watch E(t) directly", font=theme.FONT,
                     font_size=theme.BODY_SIZE, color=theme.FG).to_edge(DOWN, buff=0.7)
        self.add_fixed_in_frame_mobjects(never)
        self.play(FadeIn(never))
        self.wait(2.5)
