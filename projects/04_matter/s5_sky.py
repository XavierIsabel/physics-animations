"""Ep2 S5 — The sky at 90 degrees to the sun, which is S4's null taken outside.

The simplest possible use of the null: one scatterer, one observer. Sunlight
arrives along +x and drives the molecule in the two directions across the beam,
y (in the page) and z (out of it). The observer sits along -y, straight below.

  * the y drive points STRAIGHT AT the observer, so by S4 it sends them nothing;
  * the z drive is broadside to them, so it arrives in full.

One of the two transverse directions is simply switched off by geometry, and
what reaches the ground is polarized. That is the whole scene, and it needs no
algebra.

Be honest about the number
--------------------------
For an ideal single dipole scatterer the DOP at 90 degrees is exactly 1.000
(I_par = cos^2(theta) against I_perp = 1, giving 0.000, 0.600, 1.000 at 0, 60
and 90 degrees). The real sky peaks at about 0.75 to 0.80, because multiple
scattering, aerosols and light bouncing off the ground all feed the other
component back in. The narration says "strongly polarized", never "perfectly",
and the analyser on screen is driven by the ideal single-scatter model, which
the caption states.

Render:  uv run manim render projects/04_matter/s5_sky.py S5Sky -pql
"""

from __future__ import annotations

import numpy as np
from manim import (
    Arrow, Circle, DashedVMobject, Dot, DoubleArrow, FadeIn, FadeOut, Line,
    Rectangle, VGroup, ValueTracker, always_redraw, rate_functions,
    DOWN, LEFT, RIGHT, UP,
)

from shared.scenes import BaseScene
from shared import theme

# The whole sky diagram sits lower than it first did. At y = 1.85 the molecule
# label and the "aimed straight at you" label both ran into the caption band,
# the second at 99% overlap, which the composition auditor caught.
SUN = np.array([-5.75, 1.35, 0.0])
MOL = np.array([-2.25, 1.35, 0.0])
EYE = np.array([-2.25, -2.45, 0.0])
VIEW_C = np.array([3.15, 0.15, 0.0])
VIEW_R = 1.4


class S5Sky(BaseScene):
    def construct(self):
        title = self.pin_title("Why Does the Sky Come Out Polarized?")
        self.play(FadeIn(title), run_time=1.0)

        # ---- the geometry ----------------------------------------------------
        sun = Dot(SUN, radius=0.26, color=theme.HIGHLIGHT)
        sun_lab = self.annotation("sun", color=theme.HIGHLIGHT)
        sun_lab.next_to(sun, UP, buff=0.22)
        beam = Arrow(SUN + np.array([0.4, 0, 0]), MOL - np.array([0.28, 0, 0]),
                     buff=0, color=theme.ACCENT_1, stroke_width=5,
                     max_tip_length_to_length_ratio=0.1)
        mol = Dot(MOL, radius=0.13, color=theme.ACCENT_1)
        mol_lab = self.annotation("one molecule", color=theme.MUTED)
        mol_lab.next_to(mol, UP, buff=0.24)
        eye = Dot(EYE, radius=0.13, color=theme.FG)
        eye_lab = self.annotation("you", color=theme.FG)
        # To the side, not below: below, it crowded the takeaway.
        eye_lab.next_to(eye, LEFT, buff=0.24)
        # The right angle is the entire content of the scene, so it is marked.
        sight = DashedVMobject(Line(MOL + np.array([0, -0.28, 0]),
                                    EYE + np.array([0, 0.28, 0]),
                                    color=theme.MUTED, stroke_width=2),
                               num_dashes=20)
        right_angle = VGroup(
            Line(MOL + np.array([0.0, -0.42, 0]), MOL + np.array([0.42, -0.42, 0]),
                 color=theme.MUTED, stroke_width=2),
            Line(MOL + np.array([0.42, -0.42, 0]), MOL + np.array([0.42, 0.0, 0]),
                 color=theme.MUTED, stroke_width=2))

        cap = self.caption(
            "Sunlight drives it both ways across the beam"
        ).next_to(title, DOWN, buff=0.34)
        self.play(FadeIn(cap), FadeIn(sun), FadeIn(sun_lab), FadeIn(beam),
                  FadeIn(mol), FadeIn(mol_lab), run_time=1.3)
        self.play(FadeIn(eye), FadeIn(eye_lab), FadeIn(sight),
                  FadeIn(right_angle), run_time=1.0)
        self.wait(6.0)

        # ---- the two transverse drives ---------------------------------------
        # y: in the page, pointing along the line of sight -> by S4 it sends the
        # observer nothing. z: out of the page, broadside -> it arrives in full.
        drive_y = DoubleArrow(MOL + np.array([0, -0.75, 0]),
                              MOL + np.array([0, 0.75, 0]), buff=0,
                              color=theme.NEGATIVE, stroke_width=5,
                              max_tip_length_to_length_ratio=0.16,
                              tip_length=0.2)
        drive_z = VGroup(
            Circle(radius=0.23, color=theme.ACCENT_2, stroke_width=4).move_to(MOL),
            Dot(MOL, radius=0.06, color=theme.ACCENT_2))
        # Both drive labels sit level with or below the molecule, clear of
        # "one molecule" above it. Placed higher they ran into it: only just
        # far enough apart to slip under the auditor's overlap threshold, and
        # plainly colliding on screen.
        y_lab = self.annotation("aimed straight at you", color=theme.NEGATIVE)
        y_lab.move_to(MOL + np.array([1.95, 0.18, 0]))
        z_lab = self.annotation("across your view", color=theme.ACCENT_2)
        z_lab.move_to(MOL + np.array([1.95, -0.98, 0]))

        cap2 = self.caption(
            "One of the two points straight at you"
        ).next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap2, shift=UP * 0.25),
                  run_time=0.9)
        cap = cap2
        self.play(FadeIn(drive_y), FadeIn(y_lab), run_time=1.0)
        self.wait(4.4)
        self.play(FadeIn(drive_z), FadeIn(z_lab), run_time=1.0)
        self.wait(4.4)

        # Only the broadside drive reaches the ground: S4's null, applied.
        down = Arrow(MOL + np.array([0, -0.9, 0]), EYE + np.array([0, 0.36, 0]),
                     buff=0, color=theme.ACCENT_2, stroke_width=5,
                     max_tip_length_to_length_ratio=0.09)
        self.play(FadeIn(down), run_time=1.0)
        self.play(drive_y.animate.set_opacity(0.22),
                  y_lab.animate.set_opacity(0.35), run_time=1.0)
        self.wait(6.1)

        # ---- what arrives, through a rotating analyser -----------------------
        cap3 = self.caption(
            "so what arrives is polarized, one way only"
        ).next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap3, shift=UP * 0.25),
                  run_time=0.9)
        cap = cap3

        ring = Circle(radius=VIEW_R, color=theme.MUTED, stroke_width=2,
                      stroke_opacity=0.4).move_to(VIEW_C)
        ring_lab = self.annotation("looking up at that patch", color=theme.MUTED)
        ring_lab.move_to(VIEW_C + np.array([0, VIEW_R + 0.44, 0]))
        pol = Line(VIEW_C + np.array([-VIEW_R * 0.9, 0, 0]),
                   VIEW_C + np.array([VIEW_R * 0.9, 0, 0]),
                   color=theme.ACCENT_2, stroke_width=5)

        ang = ValueTracker(0.0)
        analyser = always_redraw(lambda: Line(
            VIEW_C - VIEW_R * np.array([np.cos(ang.get_value()),
                                        np.sin(ang.get_value()), 0]),
            VIEW_C + VIEW_R * np.array([np.cos(ang.get_value()),
                                        np.sin(ang.get_value()), 0]),
            color=theme.ACCENT_5, stroke_width=4))
        # Malus on an ideal single-scatter state: this is the model, and the
        # caption says so rather than letting it pass as a sky measurement.
        readout = always_redraw(lambda: self.annotation(
            f"through the filter: {np.cos(ang.get_value()) ** 2:.2f}",
            color=theme.HIGHLIGHT).move_to(VIEW_C + np.array([0, -VIEW_R - 0.55, 0])))
        model_lab = self.annotation("ideal single scattering",
                                    color=theme.MUTED)
        model_lab.move_to(VIEW_C + np.array([0, -VIEW_R - 1.05, 0]))

        self.play(FadeIn(ring), FadeIn(ring_lab), FadeIn(pol), run_time=1.0)
        self.add(analyser, readout)
        self.play(FadeIn(analyser), FadeIn(model_lab), run_time=0.8)
        self.play(ang.animate.set_value(np.pi), run_time=8.0,
                  rate_func=rate_functions.linear)
        self.wait(2.2)

        takeaway = self.conclusion(
            "At 90° to the sun, one direction is aimed at you")
        self.play(FadeIn(takeaway), run_time=0.9)
        self.play(ang.animate.set_value(2 * np.pi), run_time=8.0,
                  rate_func=rate_functions.linear)
        self.wait(2.0)
