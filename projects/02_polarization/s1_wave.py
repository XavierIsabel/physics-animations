"""S1 — Light is an EM wave, too fast to watch.

Render with (from the repo root):

    uv run manim render projects/02_polarization/s1_wave.py S1Wave -pql
"""

from __future__ import annotations

from manim import (
    ThreeDAxes, Create, FadeIn, FadeOut, MathTex, PI, UP, DOWN, rate_functions,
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

        # Name the two curves, colour-matched to them (blue E / pink B is the
        # code used across the whole series, so colour carries the association)
        # and parked in empty screen space above and below the wave.
        #
        # Offsetting B along +y -- into its own oscillation plane, which would
        # have been the tidy choice -- does not work: at this 3/4 camera the
        # depth axis projects almost along the screen horizontal, so the label
        # slides sideways into the curves instead of away from them. Only z
        # buys real clearance, and both labels sit beyond the 1.3 amplitude so
        # the waves never sweep through them.
        e_lab = MathTex(r"\mathbf{E}", font_size=theme.MATH_LABEL_SIZE,
                        color=wave.e_color).move_to(axes.c2p(-3.1, 0, 1.9))
        b_lab = MathTex(r"\mathbf{B}", font_size=theme.MATH_LABEL_SIZE,
                        color=wave.b_color).move_to(axes.c2p(-3.2, 0.6, -2.15))
        self.add_fixed_orientation_mobjects(e_lab, b_lab)
        self.play(FadeIn(e_lab), FadeIn(b_lab), run_time=0.6)

        # Title stays put; the line underneath it does the moving.
        title = self.pin_title("Light You Cannot Watch")
        first = self.conclusion("Light is an electromagnetic wave",
                                color=theme.FG)
        self.add_fixed_in_frame_mobjects(title, first)
        self.remove(title, first)
        self.play(FadeIn(title), FadeIn(first))
        self.play(wave.phase.animate.set_value(6 * PI),
                  run_time=3, rate_func=rate_functions.linear)

        # "Too fast to measure": ramp frequency up until it blurs.
        fast = self.conclusion("About 5×10¹⁴ times a second: too fast to measure E(t)")
        self.add_fixed_in_frame_mobjects(fast)
        self.remove(fast)
        self.play(FadeOut(first), FadeIn(fast))
        self.play(wave.phase.animate.set_value(120 * PI),
                  run_time=3, rate_func=rate_functions.ease_in_sine)
        self.wait(1.5)

        # Land the point on the blurred wave itself: we can never watch E(t).
        # (A detector panel was tried here and cut -- it added a prop without
        # adding an idea, and the blur already carries the whole point.)
        never = self.conclusion("We can never watch E(t) directly")
        self.add_fixed_in_frame_mobjects(never)
        self.remove(never)
        self.play(FadeOut(fast), FadeIn(never))
        self.wait(2.5)
