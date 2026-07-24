"""S7 — Every polarization state is one point on (or in) the Poincaré sphere.

Render with (from the repo root):

    uv run manim render projects/02_polarization/s7_poincare.py S7Poincare -pql
"""

from __future__ import annotations

import numpy as np
from manim import Create, FadeIn, Text, DEGREES, UP

from shared.scenes import Base3DScene
from shared.em import PoincareSphere
from shared import optics, theme


class S7Poincare(Base3DScene):
    def construct(self):
        self.set_camera_orientation(phi=65 * DEGREES, theta=-45 * DEGREES)

        title = Text("the Poincaré sphere", font=theme.FONT,
                     font_size=theme.BODY_SIZE, color=theme.FG).to_edge(UP)
        self.add_fixed_in_frame_mobjects(title)
        self.play(FadeIn(title), run_time=0.8)

        sphere = PoincareSphere(radius=2.0)
        self.play(Create(sphere.sphere), Create(sphere.axes), run_time=2)

        # Small axis-end labels: shared.em.PoincareSphere draws the S1/S2/S3
        # axes as bare colored lines with no text (kept as-is; not editing
        # shared/). Add labels here in the scene for readability.
        axis_labels = [
            ((1, 0, 0), "S1", theme.ACCENT_1),
            ((0, 1, 0), "S2", theme.ACCENT_2),
            ((0, 0, 1), "S3", theme.ACCENT_3),
        ]
        labels = []
        for direction, name, col in axis_labels:
            pos = np.array(direction) * sphere.radius * 1.3
            lbl = Text(name, font=theme.FONT, font_size=theme.LABEL_SIZE, color=col)
            lbl.move_to(pos)
            self.add_fixed_orientation_mobjects(lbl)
            labels.append(lbl)
        self.play(*[FadeIn(l) for l in labels], run_time=0.6)

        states = [
            (np.array([1, 0], dtype=complex), theme.ACCENT_1, "H"),                    # S1+
            (np.array([1, 1], dtype=complex) / np.sqrt(2), theme.ACCENT_2, "+45"),      # S2+
            (np.array([1, 1j], dtype=complex) / np.sqrt(2), theme.ACCENT_3, "circ"),    # S3
        ]
        # add_state() adds both the Dot3D and its Text label as children of the
        # `sphere` VGroup (not of the scene). Since only sphere.sphere and
        # sphere.axes were explicitly added to the scene above, we must
        # explicitly FadeIn every new child add_state() creates (dot + label)
        # or the labels silently never appear on screen.
        for v, col, name in states:
            J = optics.jones_to_coherence(v)
            before = len(sphere.submobjects)
            sphere.add_state(J, color=col, label=name)
            new_mobs = sphere.submobjects[before:]
            self.play(*[FadeIn(m) for m in new_mobs], run_time=0.4)

        # Unpolarized state sits at the center of the sphere (P = 0).
        J_unpol = np.eye(2, dtype=complex) * 0.5
        before = len(sphere.submobjects)
        sphere.add_state(J_unpol, color=theme.MUTED, label="unpol")
        new_mobs = sphere.submobjects[before:]
        self.play(*[FadeIn(m) for m in new_mobs], run_time=0.4)

        self.begin_ambient_camera_rotation(rate=0.2)
        self.wait(5)
        self.stop_ambient_camera_rotation()
