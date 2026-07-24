"""S3 — Second moments -> the coherence matrix J.

Render with (from the repo root):

    uv run manim render projects/02_polarization/s3_coherence.py S3Coherence -pql
"""

from __future__ import annotations

import numpy as np
from manim import NumberPlane, Create, FadeIn, Text, UP, DOWN

from shared.scenes import BaseScene
from shared.em import CovarianceCloud, MatrixField
from shared import optics, theme


class S3Coherence(BaseScene):
    def construct(self):
        title = self.pin_title("we only measure averages — so, correlations")
        plane = NumberPlane(x_range=[-4, 4], y_range=[-3, 3],
                            background_line_style={"stroke_color": theme.MUTED,
                                                   "stroke_opacity": 0.25})
        self.play(Create(plane), FadeIn(title))

        # Elliptical partially-polarized state.
        v = np.array([1.1, 0.7j], dtype=complex)
        J = optics.jones_to_coherence(v)
        cloud = CovarianceCloud.from_coherence(plane, J, n=350)
        self.play(FadeIn(cloud.scatter, run_time=1.5))
        self.play(Create(cloud.ellipse))

        matrix = MatrixField().scale(0.8).to_edge(DOWN)
        cap = Text("J = ⟨Eᵢ Eⱼ*⟩ : the coherence matrix", font=theme.FONT,
                   font_size=theme.LABEL_SIZE, color=theme.HIGHLIGHT).next_to(matrix, UP)
        self.play(FadeIn(matrix), FadeIn(cap))
        self.wait(1.5)
