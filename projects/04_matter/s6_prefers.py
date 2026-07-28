"""Ep2 S6 — Why a reflection is always richer in one polarization.

Nothing new is introduced here: it is S3 (charges driven every which way) and
S4 (a dipole radiates nothing along its own axis) applied at a surface.

Split the driven charges into the two families and look at each from where the
reflection goes:

  * ACROSS the page: always broadside to the reflected ray, so always full
    brightness, at every angle;
  * IN the page: driven perpendicular to the transmitted ray, so as the
    geometry swings the reflected direction rotates toward their axis and they
    dim as cos^2(theta + theta_t).

The sweep deliberately runs PAST Brewster and on toward grazing, because the
reflected DOP is not monotonic: 0.09 at 15 deg, 0.83 at 45, exactly 1 at 56.31,
then back down to 0.20 by 85. Stopping at the peak would imply it climbs with
angle for ever.

"s" and "p" are kept off screen. "Across the page" and "in the page" say the
same thing without a lookup, and this episode has no need of the labels.

Render:  uv run manim render projects/04_matter/s6_prefers.py S6Prefers -pql
"""

from __future__ import annotations

import pathlib
import sys

import numpy as np
from manim import (
    FadeIn, FadeOut, Rectangle, VGroup, ValueTracker, always_redraw,
    rate_functions, DOWN, LEFT, UP,
)

from shared.scenes import BaseScene
from shared import optics, theme

# manim executes a scene file as a script, and "04_matter" is not a valid
# package name, so a relative import is not available. Putting this file's own
# directory on the path is the least surprising way to share the interface
# geometry with S7 rather than duplicating it and letting the two drift.
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _interface as IF                                          # noqa: E402


BAR_X, BAR_W = 2.05, 3.2


class S6Prefers(BaseScene):
    def construct(self):
        title = self.pin_title("Why Does a Reflection Prefer One Polarization?")
        self.play(FadeIn(title), run_time=1.0)

        th = ValueTracker(np.radians(28.0))

        surf = IF.surface()
        rays = always_redraw(lambda: IF.ray_group(th.get_value()))
        s_dip = IF.s_dipoles()
        p_dip = always_redraw(lambda: IF.p_dipoles(th.get_value()))

        cap = self.caption(
            "Unpolarized light drives the charges every which way"
        ).next_to(title, DOWN, buff=0.34)
        self.play(FadeIn(cap), FadeIn(surf), run_time=1.1)
        self.add(rays)
        self.play(FadeIn(rays), run_time=1.0)
        self.wait(6.0)

        # ---- the two families ------------------------------------------------
        cap2 = self.caption(
            "Split them: across the page, and in it"
        ).next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap2, shift=UP * 0.25),
                  run_time=0.9)
        cap = cap2
        self.add(p_dip)
        self.play(FadeIn(s_dip), FadeIn(p_dip), run_time=1.1)
        self.wait(5.0)

        # ---- what each sends toward the reflection ---------------------------
        def bar(y, value_fn, color, label):
            bg = Rectangle(width=BAR_W, height=0.34, stroke_color=theme.MUTED,
                           stroke_width=2, stroke_opacity=0.5)
            bg.move_to([BAR_X + BAR_W / 2, y, 0])
            fill = always_redraw(lambda: Rectangle(
                width=max(1e-3, BAR_W * value_fn()), height=0.34,
                stroke_width=0, fill_color=color, fill_opacity=0.85
            ).align_to(bg, LEFT).set_y(y))
            lab = self.annotation(label, color=color)
            lab.move_to([BAR_X + BAR_W / 2, y + 0.46, 0])
            return bg, fill, lab

        s_bg, s_fill, s_lab = bar(1.35, lambda: 1.0, theme.ACCENT_2,
                                  "across the page: always broadside")
        p_bg, p_fill, p_lab = bar(0.05, lambda: IF.p_brightness(th.get_value()),
                                  theme.NEGATIVE, "in the page: dims as it turns")

        dop = always_redraw(lambda: self.annotation(
            f"polarization of the reflection: "
            f"{optics.reflected_dop(th.get_value(), IF.N1, IF.N2):.2f}",
            color=theme.HIGHLIGHT).move_to([BAR_X + BAR_W / 2, -1.15, 0]))
        angle_lab = always_redraw(lambda: self.annotation(
            f"incidence {np.degrees(th.get_value()):.0f}°", color=theme.MUTED
        ).move_to([BAR_X + BAR_W / 2, -1.72, 0]))

        cap3 = self.caption(
            "Now look at each from where the reflection goes"
        ).next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap3, shift=UP * 0.25),
                  run_time=0.9)
        cap = cap3
        self.add(s_fill, p_fill, dop, angle_lab)
        self.play(FadeIn(s_bg), FadeIn(s_lab), FadeIn(p_bg), FadeIn(p_lab),
                  FadeIn(dop), FadeIn(angle_lab), run_time=1.2)
        self.wait(6.4)

        # ---- the sweep: past Brewster, and on toward grazing ------------------
        self.play(th.animate.set_value(optics.brewster_angle(IF.N1, IF.N2)),
                  run_time=8.0, rate_func=rate_functions.ease_in_out_sine)
        self.wait(5.0)
        # PAST the peak on purpose: the in-page family comes back, and so does
        # the other polarization. A sweep that stopped here would be a lie of
        # omission about how reflection behaves near grazing.
        self.play(th.animate.set_value(np.radians(84.0)),
                  run_time=7.0, rate_func=rate_functions.ease_in_out_sine)
        self.wait(6.3)

        takeaway = self.conclusion(
            "The reflection is always richer in one polarization")
        self.play(FadeIn(takeaway), run_time=0.9)
        self.play(th.animate.set_value(np.radians(40.0)),
                  run_time=5.0, rate_func=rate_functions.ease_in_out_sine)
        self.wait(3.0)
