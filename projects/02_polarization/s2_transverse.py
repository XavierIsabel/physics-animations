"""S2 — Look down the beam: the field is just (Ex, Ey).

Render with (from the repo root):

    uv run manim render projects/02_polarization/s2_transverse.py S2Transverse -pql
"""

from __future__ import annotations

from manim import ThreeDAxes, Text, UP, DEGREES, rate_functions

from shared.scenes import Base3DScene
from shared.em import EMWave
from shared import theme


class S2Transverse(Base3DScene):
    def construct(self):
        self.side_view()
        axes = ThreeDAxes(x_range=[-2, 2], y_range=[-2, 2], z_range=[-4, 4])
        wave = EMWave(axes, amplitude=1.3, k=2.0)
        self.add(axes, wave)
        self.play(wave.phase.animate.set_value(8 * 3.14159), run_time=2,
                  rate_func=rate_functions.linear)

        label = Text("rotate to look down the beam (+z)", font=theme.FONT,
                     font_size=theme.BODY_SIZE, color=theme.FG).to_edge(UP)
        self.add_fixed_in_frame_mobjects(label)
        # Rotate camera to end-on; the wave flattens into the (Ex,Ey) plane.
        self.move_camera(phi=0 * DEGREES, theta=-90 * DEGREES, run_time=3)
        self.wait(0.5)
        two = Text("the field here = (Eₓ, E_y)", font=theme.FONT,
                   font_size=theme.BODY_SIZE, color=theme.HIGHLIGHT).to_edge(UP)
        self.add_fixed_in_frame_mobjects(two)
        self.remove(label)
        self.play(wave.phase.animate.set_value(20 * 3.14159), run_time=3,
                  rate_func=rate_functions.linear)
        self.wait(0.5)
