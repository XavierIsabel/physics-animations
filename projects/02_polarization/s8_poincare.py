"""S7 — Every polarization state is one point on (or in) the Poincaré sphere.

Render with (from the repo root):

    uv run manim render projects/02_polarization/s7_poincare.py S7Poincare -pql
"""

from __future__ import annotations

import numpy as np
from manim import (
    Create, FadeIn, FadeOut, Text, Dot3D, TracedPath, ValueTracker,
    DEGREES, UP, DOWN,
)

from shared.scenes import Base3DScene
from shared.em import PoincareSphere
from shared import optics, theme


class S8Poincare(Base3DScene):
    def construct(self):
        self.set_camera_orientation(phi=65 * DEGREES, theta=-45 * DEGREES)

        title = self.pin_title("What Is the Poincaré Sphere?")
        self.add_fixed_in_frame_mobjects(title)
        self.play(FadeIn(title), run_time=1.08)

        sphere = PoincareSphere(radius=2.0)
        self.play(Create(sphere.sphere), Create(sphere.axes), run_time=2.7)

        # Axis-end labels. shared.em.PoincareSphere draws the S1/S2/S3 axes as
        # bare colored lines with no text (kept as-is; not editing shared/), so
        # label them here.
        #
        # They go on the NEGATIVE ends of S1 and S2 on purpose: the plotted
        # states H and +45 sit exactly on the positive ends of those two axes,
        # and an axis label there lands on the state's own label whatever the
        # camera does. S3 keeps its positive end, because the circular state
        # plotted below sits at -S3.
        axis_labels = [
            ((-1, 0, 0), "S1", theme.ACCENT_1),
            ((0, -1, 0), "S2", theme.ACCENT_2),
            ((0, 0, 1), "S3", theme.ACCENT_3),
        ]
        labels = []
        for direction, name, col in axis_labels:
            pos = np.array(direction) * sphere.radius * 1.36
            lbl = self.annotation(name, color=col).move_to(pos)
            self.add_fixed_orientation_mobjects(lbl)
            labels.append(lbl)
        self.play(*[FadeIn(l) for l in labels], run_time=0.81)

        # Each state carries an explicit 3D label offset. add_state()'s default
        # nudges every label the same way, which stacks them where states sit
        # close together and pushes them onto the axes.
        states = [
            (np.array([1, 0], dtype=complex), theme.ACCENT_1, "H",
             np.array([0.30, 0, -0.52])),                                      # S1+
            (np.array([1, 1], dtype=complex) / np.sqrt(2), theme.ACCENT_2, "+45",
             np.array([0, 0.30, 0.52])),                                       # S2+
            (np.array([1, 1j], dtype=complex) / np.sqrt(2), theme.ACCENT_3, "circ",
             np.array([0.62, 0, -0.30])),                                      # -S3
        ]
        for v, col, name, off in states:
            J = optics.jones_to_coherence(v)
            point = PoincareSphere.stokes_to_point(
                optics.coherence_to_stokes(J), sphere.radius)
            dot = sphere.add_state(J, color=col)          # dot only, no label
            lbl = self.annotation(name, color=col).move_to(point + off)
            self.add_fixed_orientation_mobjects(lbl)
            self.play(FadeIn(dot), FadeIn(lbl), run_time=0.54)

        # Unpolarized state sits at the center of the sphere (P = 0). Its label
        # goes out along a diagonal: all three axes cross the centre, so any
        # on-axis offset would sit on a line.
        J_unpol = np.eye(2, dtype=complex) * 0.5
        dot_u = sphere.add_state(J_unpol, color=theme.MUTED)
        lbl_u = self.annotation("unpol").move_to(np.array([0.46, 0.46, -0.78]))
        self.add_fixed_orientation_mobjects(lbl_u)
        self.play(FadeIn(dot_u), FadeIn(lbl_u), run_time=0.54)

        # --- One moving point ties S6, S7 and S5 back to the sphere -----------
        # The state is the Jones vector (cos a, sin a * e^{i d}) -- `a` is the
        # amplitude knob from S7, `d` the phase knob from S6 -- scaled down to
        # radius P by the drift of S5.
        alpha = ValueTracker(np.pi / 4)     # equal amplitudes -> +45 linear
        delta = ValueTracker(0.0)           # in phase
        pol = ValueTracker(1.0)             # degree of polarization

        def state_point():
            a, d = alpha.get_value(), delta.get_value()
            v = np.array([np.cos(a), np.sin(a) * np.exp(1j * d)], dtype=complex)
            S = optics.coherence_to_stokes(optics.jones_to_coherence(v))
            return PoincareSphere.stokes_to_point(S, sphere.radius) * pol.get_value()

        mover = Dot3D(state_point(), radius=0.1, color=theme.HIGHLIGHT)
        mover.add_updater(lambda m: m.move_to(state_point()))
        trail = TracedPath(state_point, stroke_color=theme.HIGHLIGHT,
                           stroke_width=3, dissipating_time=2.0)
        self.add(mover, trail)
        self.play(FadeIn(mover), run_time=0.81)

        def beat(text, color, *anims, run_time=3.51):
            cap = self.conclusion(text, color=color)
            self.add_fixed_in_frame_mobjects(cap)
            self.play(FadeIn(cap), run_time=0.68)
            self.play(*anims, run_time=run_time)
            self.wait(1.48)
            self.play(FadeOut(cap), run_time=0.54)

        # Phase opens the ellipse: equator -> pole (S6).
        beat("Phase turns the shape: equator to pole", theme.ACCENT_2,
             delta.animate.set_value(np.pi / 2))
        # Unwind the phase first, uncaptioned -- this is the same knob running
        # backwards, so labelling it "amplitude" would point at the wrong one.
        self.play(delta.animate.set_value(0.0), run_time=2.43)
        # Amplitude swings the angle along the equator (S7). alpha lands on
        # exactly 0, not near it: that is the Jones vector (1, 0), which is the
        # H state already plotted, so the moving dot finishes precisely on it.
        beat("Amplitude turns the angle: around the equator", theme.ACCENT_4,
             alpha.animate.set_value(0.0))
        # Drift pulls the state inward, toward unpolarized (S5).
        # Likewise P lands on exactly 0, which puts the dot on the origin --
        # where the unpolarized state sits. Stopping at 0.05 left it visibly
        # short of the centre.
        beat("Depolarization means moving inward, toward P = 0", theme.NEGATIVE,
             pol.animate.set_value(0.0), run_time=4.05)

        mover.clear_updaters()
        self.remove(trail)
        self.begin_ambient_camera_rotation(rate=0.2)
        self.wait(9.24)
        self.stop_ambient_camera_rotation()
