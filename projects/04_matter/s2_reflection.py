"""Ep2 S2 — The reflection is radiated backwards by the same charges.

S1 drew only the forward half of each wavelet, on purpose: the backward half is
this scene's reveal. Nothing here ever turns round at the surface, because
nothing does. The charges the incident wave is already driving radiate in both
directions, and the leftward sum is the reflected beam.

The slab deliberately runs off the right edge of the frame. A drawn back
surface would raise the question of what reflects off *it*, and the answer
(interference between the two surface contributions, i.e. thin-film colour) is
a different scene. Semi-infinite keeps the claim to one mechanism.

Computed vs asserted, per the repo's rule
-----------------------------------------
The mechanism is drawn; the reflected AMPLITUDE is asserted. At normal
incidence r = (n1 - n2)/(n1 + n2) = -0.2 for air to glass, so 4% of the energy
comes back and the sign flip is real. Deriving that number from the drawn
backward sum is the Ewald-Oseen calculation, which needs the self-consistent
internal field and a convergence factor, and is well beyond what this scene
claims. Getting it visibly wrong would be worse than not deriving it, so the
scene shows the mechanism and quotes the coefficient.

Colour carries the argument: green is radiation the charges made. The reflected
wave is drawn green because it is nothing else -- unlike S1's transmitted
field, which is blue because it is the incident wave plus the radiation.

Render:  uv run manim render projects/04_matter/s2_reflection.py S2Reflection -pql
"""

from __future__ import annotations

import numpy as np
from manim import (
    Arc, DashedVMobject, Dot, FadeIn, FadeOut, Line, ParametricFunction,
    Rectangle, VGroup, ValueTracker, always_redraw, rate_functions,
    DOWN, UP,
)

from shared.scenes import BaseScene
from shared import theme

LAM = 4.0
K = 2 * np.pi / LAM
OMEGA = 2.2
C = OMEGA / K
N_GLASS = 1.5
R_FRESNEL = (1.0 - N_GLASS) / (1.0 + N_GLASS)      # -0.2: 4% of the energy

XL, XR = -6.6, 6.6
X0 = -0.5                      # front surface; the slab runs off frame right
SLAB_LO, SLAB_HI = 0.45, 1.95
BASE_Y, AMP_Y = -1.5, 0.85
COLS = np.arange(-0.3, 5.9, 0.4)
ROWS = np.array([0.85, 1.20, 1.55])
R_MAX = 1.15
ARC_HALF = 60 * np.pi / 180
BACK_COLS = COLS[:4]           # only the surface layers get a drawn wavelet
# Far enough OFF FRAME that every arc is culled on the way out. Stopping the
# front inside the frame left a fan of wavelets frozen at the right edge for
# the rest of the scene, which reads as a rendering fault rather than as a
# wave that has moved on.
X_END = 7.2


class S2Reflection(BaseScene):
    def construct(self):
        title = self.pin_title("So Where Does the Reflection Come From?")
        self.play(FadeIn(title), run_time=1.0)

        t = ValueTracker(0.0)
        front = ValueTracker(XL)

        def run(seconds, *extra, rate=rate_functions.linear):
            self.play(t.animate.set_value(t.get_value() + seconds), *extra,
                      run_time=seconds, rate_func=rate)

        def sweep(to):
            """Advance the front at exactly c, with scene time in step."""
            secs = (to - front.get_value()) / C
            self.play(front.animate.set_value(to),
                      t.animate.set_value(t.get_value() + secs),
                      run_time=secs, rate_func=rate_functions.linear)

        slab = Rectangle(width=(XR + 0.4) - X0, height=SLAB_HI - SLAB_LO,
                         stroke_color=theme.MUTED, stroke_width=2,
                         stroke_opacity=0.5,
                         fill_color=theme.ACCENT_5, fill_opacity=0.06)
        slab.move_to([(X0 + XR + 0.4) / 2, (SLAB_LO + SLAB_HI) / 2, 0])
        surface = Line([X0, SLAB_LO - 0.15, 0], [X0, SLAB_HI + 0.15, 0],
                       color=theme.FG, stroke_width=3, stroke_opacity=0.7)

        charges = always_redraw(lambda: VGroup(*[
            Dot([cx, cy + (0.17 * np.cos(OMEGA * t.get_value() - K * cx)
                           if front.get_value() >= cx else 0.0), 0],
                radius=0.075, color=theme.ACCENT_1)
            for cx in COLS for cy in ROWS]))

        incident = always_redraw(lambda: (
            VGroup() if front.get_value() <= XL + 0.05 else ParametricFunction(
                lambda x: np.array([x, BASE_Y + AMP_Y * np.cos(
                    OMEGA * t.get_value() - K * x), 0]),
                t_range=[XL, min(front.get_value(), XR), 0.02],
                color=theme.ACCENT_1, stroke_width=4)))

        cap = self.caption(
            "The same charges, still being driven"
        ).next_to(title, DOWN, buff=0.34)
        self.play(FadeIn(cap), FadeIn(slab), FadeIn(surface), run_time=1.1)
        self.add(charges, incident)
        sweep(X0)

        # ---- Beat 2: they radiate backwards as well --------------------------
        cap2 = self.caption(
            "and they radiate backwards as well as forwards"
        ).next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap2, shift=UP * 0.25),
                  run_time=0.9)
        cap = cap2

        def arcs(direction):
            """Wavelet arcs opening right (+1) or left (-1).

            Identical radii either way: a charge radiates both directions at
            once, so the backward half is not a second, later event. Its
            leading edge sits at 2*x_s - x_front, which recedes leftwards at
            exactly c, and for the surface layer that edge IS the front of the
            reflected beam drawn below. Only the surface layers are drawn going
            back, because deeper contributions arrive with a phase spread of
            2k times the depth and drawing them all turns the surface into a
            thicket.
            """
            def build():
                g = VGroup()
                xf = front.get_value()
                cols = BACK_COLS if direction < 0 else COLS
                start = np.pi - ARC_HALF if direction < 0 else -ARC_HALF
                for sx in cols:
                    r = xf - sx
                    if r <= 0.04 or r > R_MAX:
                        continue
                    for sy in ROWS:
                        g.add(Arc(radius=r, start_angle=start,
                                  angle=2 * ARC_HALF, arc_center=[sx, sy, 0],
                                  color=theme.ACCENT_2, stroke_width=4.0,
                                  stroke_opacity=max(0.25,
                                                     0.95 * (1 - r / R_MAX))))
                return g
            return always_redraw(build)

        forward, backward = arcs(+1), arcs(-1)
        self.add(forward, backward)
        self.play(FadeIn(forward), FadeIn(backward), run_time=0.7)

        # ---- Beat 3: their sum is the reflected beam -------------------------
        # Travels LEFT, exists only outside the glass, and its leading edge is
        # 2*X0 - front: the same edge the surface wavelets have, because it is
        # made of them. Drawn green because it is made ENTIRELY of what the
        # charges radiated, unlike S1's transmitted field (incident + radiated,
        # so blue).
        reflected = always_redraw(lambda: (
            VGroup() if front.get_value() <= X0 + 0.05 else ParametricFunction(
                lambda x: np.array([x, BASE_Y + AMP_Y * R_FRESNEL * np.cos(
                    OMEGA * t.get_value() + K * (x - X0)), 0]),
                t_range=[max(XL, 2 * X0 - front.get_value()), X0, 0.02],
                color=theme.ACCENT_2, stroke_width=4.5)))
        self.add(reflected)
        sweep(X_END)

        cap3 = self.caption(
            "Their backward sum is the reflected beam"
        ).next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap3, shift=UP * 0.25),
                  run_time=0.9)
        cap = cap3

        lab = self.annotation("reflected: 4% of the energy",
                              color=theme.ACCENT_2)
        lab.move_to([-3.9, BASE_Y - AMP_Y - 0.55, 0])
        self.play(FadeIn(lab), run_time=0.8)
        run(13.0)

        takeaway = self.conclusion(
            "Reflected light is new light, made by the surface")
        self.play(FadeIn(takeaway), run_time=0.9)
        run(12.1)
        self.wait(1.8)
