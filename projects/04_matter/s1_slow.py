"""Ep2 S1 — Why light is slow in glass, when between the atoms there is vacuum.

The obstruction the scene is built on: glass is a sparse lattice of charges
with vacuum in between, and in vacuum light goes at c. Nothing in there is
slow. So "slower" cannot be a property of any wave in the picture; it has to be
a property of a SUM.

What is actually drawn
----------------------
The incident wave drives every charge it reaches, and each driven charge
radiates. The field at depth x is the incident wave plus everything radiated by
the charges before it, which for a stack of thin sheets is the recursion

    A(x + dx) = A(x) * (1 - i (n-1) k dx)

whose dx -> 0 limit is exp(-i (n-1) k x): a phase LAG that grows with depth, at
unchanged amplitude. The scene evaluates that recursion (not the closed form)
on a fine grid, so the curve on screen is literally the accumulated sum of what
the charges radiate rather than the answer written down. Its |A| creeps up by
about 0.09% across the slab, which is the first-order artifact of the recursion
and is invisible; the phase matches the closed form to under 0.01 deg.

The Huygens tangency is the proof of equal speed, and it is exact
----------------------------------------------------------------
Each charge starts radiating when the front reaches it, so a charge at x_s has
been radiating for (x_front - x_s)/c and its wavelet has radius x_front - x_s.
Its leading edge therefore sits at exactly x_front, whatever x_s is: **every
wavelet is tangent to the same advancing line**. That is what "each wavelet also
travels at c" looks like, and it falls out of the geometry rather than being
asserted with a caption.

Do NOT redraw this as absorb-and-re-emit. That is the relay picture, it would
randomize phase and direction, and it would destroy the beam. This is forced
scattering, coherent with the driver.

Numbers (verified in tests/test_slab.py): lambda = 4.0 screen units, n = 1.5,
slab 3.0 units, so the total lag is (n-1)kL = 2.3562 rad = 135.0 deg. Under
180 deg on purpose: a lag near half a period puts crests on troughs and reads
as ambiguous rather than as "behind".

Render:  uv run manim render projects/04_matter/s1_slow.py S1Slow -pql
"""

from __future__ import annotations

import numpy as np
from manim import (
    Arc, Arrow, DashedVMobject, Dot, FadeIn, FadeOut, Line, ParametricFunction,
    Rectangle, VGroup, ValueTracker, always_redraw, rate_functions,
    DOWN, LEFT, RIGHT, UP,
)

from shared.scenes import BaseScene
from shared import theme

LAM = 4.0                     # wavelength, screen units
K = 2 * np.pi / LAM
OMEGA = 2.2                   # rad/s on screen -> crests move at OMEGA/K
C = OMEGA / K                 # 1.910 units/s
N_GLASS = 1.5
X0, X1 = -1.0, 2.0            # slab, in the same x as the plot below it
XL, XR = -6.6, 6.6            # drawn extent

LAG = (N_GLASS - 1) * K * (X1 - X0)          # 2.3562 rad = 135 deg

# Physical strip (mechanism) sits above the field plot (consequence), sharing
# one x axis, so depth into the slab reads straight down onto the lag it causes.
SLAB_LO, SLAB_HI = 0.45, 1.95
BASE_Y, AMP_Y = -1.5, 0.85
# Columns are spaced so that, with wavelets culled at R_MAX, two or three are
# alive at once: a single arc cannot show a tangency, and the tangency is the
# whole argument. Every column radiates -- picking three left the screen empty
# of wavelets for most of the sweep.
COLS = np.arange(-0.85, 1.95, 0.4)
ROWS = np.array([0.85, 1.20, 1.55])
# A wavelet has to LOOK like a spreading circle. At +-40 deg an arc is nearly
# straight and the whole family read as vertical dashes hugging the front line,
# which is the one thing this beat must not look like. +-60 deg curves visibly;
# the radius and the row/column spacing are then set so three columns are alive
# at the pause and the tallest arc still clears the caption.
R_MAX = 1.15
ARC_HALF = 60 * np.pi / 180   # forward arc only; S2 adds the backward half
X_PAUSE = 2.3                 # the still where the tangency is read off


def _amplitude_grid(dx=1e-3):
    """A(x) by the sheet recursion -- the sum, not the closed form.

    The grid is built OUTWARDS FROM THE SLAB EDGES rather than as a linspace
    over the whole drawn range, so that X0 and X1 land exactly on grid points
    and the sheet count across the slab is exact. With a plain linspace the
    boundaries fell between samples, the recursion took about half a step too
    few, and the drawn curve lagged 134.975 deg where the model says 135.000.
    Invisible on screen, but it meant the curve was not quite the thing the
    scene claims to be evaluating; tests/test_slab.py caught it.
    """
    n_pre = int(round((X0 - XL) / dx))
    n_in = int(round((X1 - X0) / dx))
    n_post = int(round((XR - X1) / dx))
    xs = XL + dx * np.arange(n_pre + n_in + n_post + 1)
    step = 1 - 1j * (N_GLASS - 1) * K * dx
    sheets = np.clip(np.arange(xs.size) - n_pre, 0, n_in)
    return xs, step ** sheets


XS, AMP = _amplitude_grid()


def amp_at(x):
    return (np.interp(x, XS, AMP.real) + 1j * np.interp(x, XS, AMP.imag))


class S1Slow(BaseScene):
    def construct(self):
        title = self.pin_title("Why Does Light Slow Down in Glass?")
        self.play(FadeIn(title), run_time=1.0)

        t = ValueTracker(0.0)

        def run(seconds, *extra, rate=rate_functions.linear):
            """Advance scene time in step with wall time.

            Targets are derived from run_time so a pacing change can never
            silently halve the wave's speed: OMEGA stays literally rad/s.
            """
            self.play(t.animate.set_value(t.get_value() + seconds), *extra,
                      run_time=seconds, rate_func=rate)

        # ---- Beat 1: glass is mostly the gap ---------------------------------
        slab = Rectangle(width=X1 - X0, height=SLAB_HI - SLAB_LO,
                         stroke_color=theme.MUTED, stroke_width=2,
                         stroke_opacity=0.5,
                         fill_color=theme.ACCENT_5, fill_opacity=0.06)
        slab.move_to([(X0 + X1) / 2, (SLAB_LO + SLAB_HI) / 2, 0])
        band = Rectangle(width=X1 - X0, height=2 * AMP_Y + 0.5,
                         stroke_width=0, fill_color=theme.ACCENT_5,
                         fill_opacity=0.06)
        band.move_to([(X0 + X1) / 2, BASE_Y, 0])

        charges = VGroup()
        for cx in COLS:
            for cy in ROWS:
                charges.add(Dot([cx, cy, 0], radius=0.075,
                                color=theme.ACCENT_1))

        cap = self.caption(
            "Glass is a few charges, and vacuum in between"
        ).next_to(title, DOWN, buff=0.34)
        # The lattice is sparse on purpose: the whole question is how a beam
        # crossing mostly-vacuum can come out late. An explicit "vacuum" callout
        # was cut, because it only restated what the drawing already shows.
        self.play(FadeIn(cap), FadeIn(slab), run_time=1.1)
        self.play(FadeIn(charges), run_time=1.4)
        self.wait(7.4)

        # ---- Beat 2: the front sweeps, and every wavelet keeps up ------------
        front = ValueTracker(XL)

        def wave(amp_fn, color, width, dashed=False, opacity=1.0):
            def build():
                xf = min(front.get_value(), XR)
                if xf <= XL + 0.05:
                    return VGroup()
                curve = ParametricFunction(
                    lambda x: np.array(
                        [x, BASE_Y + AMP_Y * np.real(
                            amp_fn(x) * np.exp(1j * (OMEGA * t.get_value() - K * x))), 0]),
                    t_range=[XL, xf, 0.02], color=color, stroke_width=width,
                    stroke_opacity=opacity)
                return DashedVMobject(curve, num_dashes=90) if dashed else curve
            return always_redraw(build)

        incident = wave(lambda x: 1.0 + 0j, theme.ACCENT_1, 4.0)

        # Charges bob with the LOCAL field, so the picture is self-consistent
        # with the curve underneath rather than merely suggestive.
        def bobbing():
            g = VGroup()
            for cx in COLS:
                for cy in ROWS:
                    if front.get_value() < cx:
                        d = 0.0
                    else:
                        d = 0.17 * np.real(
                            amp_at(cx) * np.exp(1j * (OMEGA * t.get_value() - K * cx)))
                    g.add(Dot([cx, cy + d, 0], radius=0.075, color=theme.ACCENT_1))
            return g

        movers = always_redraw(bobbing)

        def wavelets():
            """Forward arcs, each of radius (front - source).

            A charge starts radiating when the front reaches it, so its wavelet
            has radius x_front - x_s and its leading edge sits at exactly
            x_front no matter where the charge is. Every arc is therefore
            tangent to the same advancing line, which is what "each wavelet
            also travels at c" looks like. The tangency is not drawn on: it
            falls out of the geometry.

            EVERY charge radiates, not a chosen few. Charges in one column are
            at one depth, so they start together, their arcs have equal radii,
            and their common tangent is the vertical front: that is the
            textbook Huygens construction, and it is only legible with a whole
            column drawn. Radiating three isolated charges gave three lonely
            arcs with nothing to be tangent to.

            Forward half only, and clipped at R_MAX: full circles at this
            radius reach past the caption, and the backward half is S2's
            reveal.
            """
            g = VGroup()
            xf = front.get_value()
            for sx in COLS:
                r = xf - sx
                if r <= 0.04 or r > R_MAX:
                    continue
                for sy in ROWS:
                    g.add(Arc(radius=r, start_angle=-ARC_HALF,
                              angle=2 * ARC_HALF, arc_center=[sx, sy, 0],
                              color=theme.ACCENT_2, stroke_width=4.0,
                              stroke_opacity=max(0.25, 0.95 * (1 - r / R_MAX))))
            return g

        ripples = always_redraw(wavelets)

        # The line every wavelet is tangent to. It is not a decoration: the
        # tangency is what "each wavelet also travels at c" means.
        def front_line():
            xf = front.get_value()
            if xf <= XL or xf >= XR:
                return VGroup()
            return DashedVMobject(Line([xf, BASE_Y - AMP_Y - 0.35, 0],
                                       [xf, 2.66, 0],
                                       color=theme.HIGHLIGHT, stroke_width=2.5),
                                  num_dashes=30)

        guide = always_redraw(front_line)

        cap2 = self.caption(
            "Each charge is driven, and radiates"
        ).next_to(title, DOWN, buff=0.34)
        # The band marking the slab's x-extent in the plot arrives WITH the
        # wave. Shown from the start it was an empty rectangle floating under
        # an empty axis for nine seconds, marking a depth range for a field
        # that did not exist yet.
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap2, shift=UP * 0.25),
                  FadeOut(charges), FadeIn(band), run_time=0.9)
        cap = cap2
        self.add(movers, incident, ripples, guide)

        # Crossed at exactly speed c, in two legs with a STILL between them.
        # The front races the slab in under two seconds, so at full speed the
        # tangency flashes past unread. Pausing is honest where slowing is not:
        # a frozen frame claims nothing about how fast anything moves, whereas
        # dragging the front would undercut the very thing being shown.
        leg1 = (X_PAUSE - XL) / C
        self.play(front.animate.set_value(X_PAUSE),
                  t.animate.set_value(t.get_value() + leg1),
                  run_time=leg1, rate_func=rate_functions.linear)
        self.wait(7.0)
        leg2 = (XR - X_PAUSE) / C
        self.play(front.animate.set_value(XR),
                  t.animate.set_value(t.get_value() + leg2),
                  run_time=leg2, rate_func=rate_functions.linear)
        run(3.4)

        # ---- Beat 3: add them back, and the sum is late ----------------------
        cap3 = self.caption(
            "Add them back: same frequency, and late"
        ).next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap3, shift=UP * 0.25),
                  FadeOut(ripples), FadeOut(guide), run_time=0.9)
        cap = cap3

        # The summed field stays ACCENT_1: it is the same physical object the
        # incident wave was, and recolouring it mid-scene reads as a different
        # quantity. Amber is kept for the measurement in beat 4.
        summed = wave(amp_at, theme.ACCENT_1, 5.0)
        self.remove(incident)
        ghost = wave(lambda x: 1.0 + 0j, theme.MUTED, 3.0, dashed=True,
                     opacity=0.85)
        self.add(ghost, summed)
        # Parked on the RIGHT, where the dashed curve is actually separate from
        # the solid one. On the left the two coincide exactly, so a label there
        # points at a curve the viewer cannot distinguish.
        ghost_lab = self.annotation("if there were no charges",
                                    color=theme.MUTED)
        ghost_lab.move_to([4.15, BASE_Y - AMP_Y - 0.52, 0])
        self.play(FadeIn(ghost_lab), run_time=0.9)
        run(11.0)

        # ---- Beat 4: measure the lag ----------------------------------------
        # Freeze on a crest pair well past the slab and measure across. The
        # summed wave's crest sits LAG/k to the LEFT of the reference's: behind
        # it, which is what a delay looks like.
        phase = OMEGA * t.get_value()
        m = np.round((phase - K * 4.3) / (2 * np.pi))
        x_ref = (phase - 2 * np.pi * m) / K
        x_sum = x_ref - LAG / K
        y_top = BASE_Y + AMP_Y + 0.42

        marks = VGroup(*[
            DashedVMobject(Line([x, BASE_Y + AMP_Y * 0.2, 0], [x, y_top, 0],
                                color=col, stroke_width=2.5), num_dashes=8)
            for x, col in ((x_sum, theme.HIGHLIGHT), (x_ref, theme.MUTED))])
        span = Arrow([x_sum, y_top, 0], [x_ref, y_top, 0], buff=0,
                     color=theme.HIGHLIGHT, stroke_width=4,
                     max_tip_length_to_length_ratio=0.16)
        lag_lab = self.annotation(f"{np.degrees(LAG):.0f}° behind",
                                  color=theme.HIGHLIGHT)
        lag_lab.next_to(span, UP, buff=0.12)

        self.play(FadeIn(marks), run_time=0.9)
        self.play(FadeIn(span), FadeIn(lag_lab), run_time=0.9)
        self.wait(5.2)

        takeaway = self.conclusion(
            "Nothing travelled slower: the delay accumulates")
        self.play(FadeIn(takeaway), run_time=0.9)
        run(8.6)
        self.wait(2.2)
