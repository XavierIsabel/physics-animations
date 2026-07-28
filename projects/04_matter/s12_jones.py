"""Ep2 S12 — Now, and only now, the bookkeeping: a Jones matrix.

Fourteen minutes into the episode and after every mechanism it encodes. For one
fixed piece of matter in one fixed geometry the whole of S3 to S9 is a linear
map taking two components in to two components out, and there turn out to be
only two things it can do:

  * delay one axis against the other (S8's wave plate), which on the Poincare
    sphere is a RIGID ROTATION -- the whole ball turning;
  * pass one axis more than the other (S9's polarizer), which SLIDES every
    point across the surface toward one favoured state.

Both are staged so that the surface-preserving property is visible, because
S13 spends exactly that: |S| is on screen throughout and never leaves 1.00.
Stating it in S13 instead of showing it here would turn the episode's
impossibility result into an assertion.

Episode 1's sphere returns unchanged, including its axis labels on the negative
S1/S2 ends -- that placement exists because states plotted on the positive ends
collide with them, and it is not worth rediscovering.

Render:  uv run manim render projects/04_matter/s12_jones.py S12Jones -pql
"""

from __future__ import annotations

import numpy as np
from manim import (
    DEGREES, Dot3D, FadeIn, FadeOut, MathTex, ValueTracker, VGroup,
    rate_functions, DOWN, UP,
)

from shared.scenes import Base3DScene
from shared.em import PoincareSphere
from shared import optics, theme

RADIUS = 2.0
# A ring of pure states spread over the sphere, so a rigid rotation is
# distinguishable from a slide: one point could do either.
SEEDS = [
    np.array([1.0, 0.0]),
    np.array([1.0, 1.0]) / np.sqrt(2),
    np.array([1.0, 1j]) / np.sqrt(2),
    np.array([np.cos(0.6), np.sin(0.6) * np.exp(0.8j)]),
    np.array([np.cos(1.1), np.sin(1.1) * np.exp(-1.9j)]),
    np.array([np.cos(0.35), np.sin(0.35) * np.exp(2.6j)]),
    np.array([np.cos(1.35), np.sin(1.35) * np.exp(0.25j)]),
]


class S12Jones(Base3DScene):
    def construct(self):
        self.set_camera_orientation(phi=68 * DEGREES, theta=-52 * DEGREES)

        title = self.pin_title("Can One Matrix Hold All of This?")
        self.add_fixed_in_frame_mobjects(title)
        self.play(FadeIn(title), run_time=1.0)

        sphere = PoincareSphere(radius=RADIUS)
        self.play(FadeIn(sphere.sphere), FadeIn(sphere.axes), run_time=2.0)
        # All three labels on the NEGATIVE ends. Ep 1 put S1 and S2 there
        # because plotted states collide with them on the positive ends; S3
        # additionally projects into the caption band at the top of the frame,
        # and the diattenuator crowds the positive S1 end by design.
        for direction, name, col in [((-1, 0, 0), "S1", theme.ACCENT_1),
                                     ((0, -1, 0), "S2", theme.ACCENT_2),
                                     ((0, 0, -1), "S3", theme.ACCENT_3)]:
            lbl = self.annotation(name, color=col).move_to(
                np.array(direction) * RADIUS * 1.36)
            self.add_fixed_orientation_mobjects(lbl)

        delta = ValueTracker(0.0)      # retardance
        pull = ValueTracker(1.0)       # diattenuation: transmission of the y axis

        def element():
            return np.diag([1.0, pull.get_value() * np.exp(-1j * delta.get_value())])

        def point(v):
            w = element() @ v
            S = optics.coherence_to_stokes(optics.jones_to_coherence(w))
            return PoincareSphere.stokes_to_point(S, RADIUS)

        dots = []
        for v in SEEDS:
            d = Dot3D(point(v), radius=0.085, color=theme.HIGHLIGHT)
            d.add_updater(lambda m, v=v: m.move_to(point(v)))
            dots.append(d)
        self.add(*dots)
        self.play(*[FadeIn(d) for d in dots], run_time=1.0)

        # |S| is the whole point of the scene, so it is on screen throughout.
        length = MathTex(r"|\vec{S}| = 1.00", font_size=theme.MATH_SIZE,
                         color=theme.ACCENT_2)
        # Parked left, clear of both the sphere's lower pole and the takeaway.
        length.move_to(np.array([-4.75, -1.55, 0]))
        self.add_fixed_in_frame_mobjects(length)

        def beat(text, *anims, run_time=6.0, hold=3.0):
            cap = self.caption(text).next_to(title, DOWN, buff=0.34)
            self.add_fixed_in_frame_mobjects(cap)
            self.play(FadeIn(cap), run_time=0.8)
            if anims:
                self.play(*anims, run_time=run_time,
                          rate_func=rate_functions.ease_in_out_sine)
            self.wait(hold)
            self.play(FadeOut(cap), run_time=0.6)

        self.play(FadeIn(length), run_time=0.7)
        beat("A wave plate delays one axis against the other",
             delta.animate.set_value(np.pi), run_time=8.0, hold=3.2)
        beat("On the sphere that is the whole ball turning",
             delta.animate.set_value(2 * np.pi), run_time=7.0, hold=3.0)

        # Unwind first, uncaptioned: this is the same knob running backwards,
        # so labelling it as the next element would point at the wrong one.
        self.play(delta.animate.set_value(0.0), run_time=2.2)

        beat("A polarizer passes one axis more than the other",
             pull.animate.set_value(0.12), run_time=8.0, hold=3.6)
        beat("That drags every point across the surface, never into it",
             hold=4.0)

        jones = MathTex(r"\begin{pmatrix} J_{xx} & J_{xy} \\"
                        r" J_{yx} & J_{yy} \end{pmatrix}",
                        font_size=theme.MATH_SIZE, color=theme.FG)
        jones.to_edge(UP, buff=1.55).shift(np.array([4.6, 0, 0]))
        jones_lab = self.annotation("two by two, complex", color=theme.MUTED)
        jones_lab.next_to(jones, DOWN, buff=0.28)
        self.add_fixed_in_frame_mobjects(jones, jones_lab)
        self.play(FadeIn(jones), FadeIn(jones_lab), run_time=1.2)
        self.wait(3.4)

        takeaway = self.conclusion("Every fixed element is a rotation, a pull, or both")
        self.add_fixed_in_frame_mobjects(takeaway)
        self.play(FadeIn(takeaway), run_time=0.9)
        self.begin_ambient_camera_rotation(rate=0.14)
        self.wait(6.1)
        self.stop_ambient_camera_rotation()
