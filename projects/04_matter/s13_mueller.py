"""Ep2 S13 — The impossibility that forces Mueller.

S12 showed both things a Jones matrix can do, and both kept every point on the
SURFACE of the sphere. That is not a coincidence of those two examples: if the
input state is pure then J has rank 1, so M J M^dagger has rank at most 1, so
its determinant is zero and P is exactly 1. Verified over 4000 random Jones
matrices on random pure states in tests/test_stokes.py: max |P - 1| = 3.3e-15.
There is no "usually" here.

And yet Episode 1 watched P fall from 1 to 0.06 through tissue -- the point
sinking into the middle of the ball. No Jones matrix describes milk. What is
needed is not a map of the surface at all: it has to act on the four measured
energies directly and be able to shrink the ball. That is a Mueller matrix.

The scene puts the two side by side in one object: the same dot, first skating
over the shell under arbitrary Jones matrices, then sinking straight through
it. The trail is what carries the argument, so it persists.

Render:  uv run manim render projects/04_matter/s13_mueller.py S13Mueller -pql
"""

from __future__ import annotations

import numpy as np
from manim import (
    DEGREES, Dot3D, FadeIn, FadeOut, MathTex, TracedPath, ValueTracker,
    rate_functions, DOWN, UP,
)

from shared.scenes import Base3DScene
from shared.em import PoincareSphere
from shared import optics, theme

RADIUS = 2.0
STATE = np.array([np.cos(0.62), np.sin(0.62) * np.exp(0.9j)])
P_TISSUE = 0.06                 # Episode 1's verified figure, quoted not guessed


class S13Mueller(Base3DScene):
    def construct(self):
        self.set_camera_orientation(phi=68 * DEGREES, theta=-52 * DEGREES)

        title = self.pin_title("Why Isn't One Matrix Enough?")
        self.add_fixed_in_frame_mobjects(title)
        self.play(FadeIn(title), run_time=1.0)

        sphere = PoincareSphere(radius=RADIUS)
        self.play(FadeIn(sphere.sphere), FadeIn(sphere.axes), run_time=2.0)
        for direction, name, col in [((-1, 0, 0), "S1", theme.ACCENT_1),
                                     ((0, -1, 0), "S2", theme.ACCENT_2),
                                     ((0, 0, -1), "S3", theme.ACCENT_3)]:
            lbl = self.annotation(name, color=col).move_to(
                np.array(direction) * RADIUS * 1.36)
            self.add_fixed_orientation_mobjects(lbl)

        delta = ValueTracker(0.0)
        pull = ValueTracker(1.0)
        pol = ValueTracker(1.0)          # degree of polarization

        def place():
            M = np.diag([1.0, pull.get_value() * np.exp(-1j * delta.get_value())])
            J = optics.jones_to_coherence(M @ STATE)
            S = optics.coherence_to_stokes(J)
            return PoincareSphere.stokes_to_point(S, RADIUS) * pol.get_value()

        dot = Dot3D(place(), radius=0.1, color=theme.HIGHLIGHT)
        dot.add_updater(lambda m: m.move_to(place()))
        trail = TracedPath(place, stroke_color=theme.HIGHLIGHT, stroke_width=4)
        self.add(dot, trail)
        self.play(FadeIn(dot), run_time=0.8)

        readout = MathTex(r"P = 1.00", font_size=theme.MATH_SIZE,
                          color=theme.ACCENT_2)
        readout.move_to(np.array([-4.75, -1.55, 0]))
        self.add_fixed_in_frame_mobjects(readout)
        live = readout

        def set_readout(value, colour):
            nonlocal live
            new = MathTex(f"P = {value:.2f}", font_size=theme.MATH_SIZE,
                          color=colour).move_to(np.array([-4.75, -1.55, 0]))
            self.add_fixed_in_frame_mobjects(new)
            self.play(FadeOut(live), FadeIn(new), run_time=0.6)
            live = new

        def caption_beat(text):
            cap = self.caption(text).next_to(title, DOWN, buff=0.34)
            self.add_fixed_in_frame_mobjects(cap)
            self.play(FadeIn(cap), run_time=0.8)
            return cap

        # ---- Beat 1: throw arbitrary Jones matrices at it --------------------
        cap = caption_beat("Throw any fixed element at it, in any order")
        self.play(FadeIn(readout), run_time=0.6)
        for d, t in ((np.pi * 0.8, 1.0), (np.pi * 0.8, 0.35),
                     (np.pi * 1.7, 0.35), (np.pi * 1.7, 0.9),
                     (np.pi * 0.3, 0.2)):
            self.play(delta.animate.set_value(d), pull.animate.set_value(t),
                      run_time=3.1, rate_func=rate_functions.ease_in_out_sine)
        self.wait(5.0)

        cap2 = caption_beat("It never once leaves the surface")
        self.play(FadeOut(cap), run_time=0.5)
        cap = cap2
        self.wait(7.0)

        # ---- Beat 2: but Episode 1 watched it sink --------------------------
        cap3 = caption_beat("But we watched this happen in tissue")
        self.play(FadeOut(cap), run_time=0.5)
        cap = cap3
        self.play(pol.animate.set_value(P_TISSUE), run_time=9.0,
                  rate_func=rate_functions.ease_in_out_sine)
        set_readout(P_TISSUE, theme.NEGATIVE)
        self.wait(5.0)

        cap4 = caption_beat("Nothing that keeps the surface can do that")
        self.play(FadeOut(cap), run_time=0.5)
        cap = cap4
        self.wait(7.2)

        # ---- Beat 3: so the object has to be bigger --------------------------
        mueller = MathTex(
            r"\begin{pmatrix} m_{00} & m_{01} & m_{02} & m_{03} \\"
            r" m_{10} & m_{11} & m_{12} & m_{13} \\"
            r" m_{20} & m_{21} & m_{22} & m_{23} \\"
            r" m_{30} & m_{31} & m_{32} & m_{33} \end{pmatrix}"
            r"\begin{pmatrix} S_0 \\ S_1 \\ S_2 \\ S_3 \end{pmatrix}",
            font_size=theme.MATH_SIZE * 0.6, color=theme.FG)
        # Small and far right: at 0.72 scale and x = 3.55 both the matrix and
        # its caption ran back across the sphere, and the caption reached the
        # frame edge. 3-D scenes are not audited, so this is an eyeball catch.
        mueller.move_to(np.array([4.85, 1.25, 0]))
        m_lab = self.annotation("on the four energies", color=theme.MUTED)
        m_lab.next_to(mueller, DOWN, buff=0.3)
        self.add_fixed_in_frame_mobjects(mueller, m_lab)
        self.play(FadeIn(mueller), FadeIn(m_lab), run_time=1.4)
        self.wait(7.4)

        takeaway = self.conclusion("An ensemble of geometries needs a bigger object")
        self.add_fixed_in_frame_mobjects(takeaway)
        self.play(FadeIn(takeaway), run_time=0.9)
        self.begin_ambient_camera_rotation(rate=0.13)
        self.wait(7.6)
        self.stop_ambient_camera_rotation()
