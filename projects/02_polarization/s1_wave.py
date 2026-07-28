"""S1 — Light is an excitation of the EM field, too fast for an ordinary detector.

The scene opens on the quantum picture and resolves into the classical one,
because the classical wave is what the rest of the episode uses and it should
arrive earned rather than assumed.

The fuzzy opening, and why it is drawn this way
----------------------------------------------
A single mode's state is a blob in the quadrature plane. The blob's size is set
by the vacuum and does not change; adding quanta displaces its centre, out to
|alpha| = sqrt(n). So the *relative* uncertainty falls as 1/sqrt(n) and the
field sharpens. For a coherent state with a = X + iP the quadrature spread is
sigma = 1/2, so the relative spread is exactly VACUUM_SIGMA / sqrt(n).

The band is drawn as a BUNDLE OF SAMPLED REALIZATIONS, not as a blur. Each
curve is one draw from the blob:

    E_k(s) = A [ (1 + sigma/sqrt(n) * xi_x) sin(ks - phase)
                     + (sigma/sqrt(n) * xi_p) cos(ks - phase) ]

which is exactly what a single-mode field looks like for one point in the
quadrature plane -- an amplitude jitter and a phase jitter, both falling as
1/sqrt(n). That choice is doing real work: a Gaussian blur reads as out-of-focus
video, i.e. as a rendering fault, whereas a spread of distinct curves reads as
an ensemble. Every curve is a sharp sinusoid; it is only the spread that is
uncertain, which is also the honest statement.

At the last step the bundle is indistinguishable from the smooth sinusoid, so
the handoff to the real E curve is a straight swap with nothing to see. That is
the point: the classical wave IS the many-quanta limit, not a different object.

The drawing is normalized to constant amplitude. Physically the amplitude grows
as sqrt(n) while the noise stays at the vacuum level; on screen the amplitude is
held fixed and the noise shrinks. Same ratio, and it is the ratio the scene is
about.

Deliberately NOT drawn: photons as little balls flying along the beam. That
picture is the one this framing exists to displace.

Render with (from the repo root):

    uv run manim render projects/02_polarization/s1_wave.py S1Wave -pql
"""

from __future__ import annotations

import numpy as np
from manim import (
    ThreeDAxes, Create, FadeIn, FadeOut, MathTex, ParametricFunction, PI,
    UP, DOWN, VGroup, ValueTracker, always_redraw, rate_functions,
)

from shared.scenes import Base3DScene
from shared.em import EMWave
from shared import theme

AMP, K = 1.3, 2.0
SPAN = (-4.0, 4.0)

#: Quadrature spread of a coherent state with a = X + iP. Fixed by the vacuum,
#: which is the whole reason the RELATIVE spread is what changes.
VACUUM_SIGMA = 0.5

#: One curve per draw from the blob. Enough to read as an ensemble, few enough
#: that the individual sinusoids stay visible rather than merging into a wash.
N_REALIZATIONS = 16
#: The ladder starts at 6, not 1. The drawing is normalized to constant mean
#: amplitude, so the spread at n = 1 is +-50% and the widest realizations reach
#: |z| = 2.76 against an axis range of 2.0 -- they left the axes entirely and
#: ran up into the pinned title. n = 6 is the lowest rung whose worst-case
#: excursion (1.83) stays inside, and it is still plainly a bundle.
QUANTA = [6, 25, 100, 1_000, 10_000]

#: On-screen angular rate, in rad/s. Every phase target below is derived from
#: its own run_time through this, so re-pacing the scene cannot silently change
#: how fast the wave travels.
OMEGA = 6 * PI / 4.05


def _draws():
    """Fixed draws from the vacuum blob, so the bundle is the same every render."""
    return np.random.default_rng(1729).normal(size=(N_REALIZATIONS, 2))


XI = _draws()


class S1Wave(Base3DScene):
    def construct(self):
        self.side_view()

        # The title is up from the first frame. It used to arrive only after
        # the wave was already drawn, which was survivable when that was the
        # opening image and is not now that a fifteen second beat precedes it:
        # every scene in the series opens on its question.
        title = self.pin_title("What Is Light?")
        bottom = self.conclusion("It is way too fast for any ordinary detector")
        self.add_fixed_in_frame_mobjects(title, bottom)
        self.remove(title, bottom)
        self.play(FadeIn(title), run_time=0.8)

        # x is the propagation axis (long, horizontal); y (depth) and z (vertical)
        # carry the B and E amplitudes.
        # Set the axis *lengths*, not just the ranges. At the default z_length
        # the vertical axis projects up into the pinned top caption and strikes
        # through the text -- and shrinking z_range alone does not help, since
        # manim maps whatever range it is given onto the same screen length
        # (which only scales the wave up to compensate).
        axes = ThreeDAxes(x_range=[-4, 4], y_range=[-2, 2], z_range=[-2, 2],
                          x_length=9.0, y_length=4.0, z_length=4.0)
        wave = EMWave(axes, amplitude=AMP, k=K)
        self.play(Create(axes), run_time=1.5)

        # ---- the field as a bundle of realizations ---------------------------
        nq = ValueTracker(float(QUANTA[0]))

        def bundle():
            rel = VACUUM_SIGMA / np.sqrt(max(nq.get_value(), 1e-9))
            ph = wave.phase.get_value()
            g = VGroup()
            for xi_x, xi_p in XI:
                amp = 1.0 + rel * xi_x
                quad = rel * xi_p
                g.add(ParametricFunction(
                    lambda s, amp=amp, quad=quad: axes.c2p(
                        s, 0, AMP * (amp * np.sin(K * s - ph)
                                     + quad * np.cos(K * s - ph))),
                    t_range=[SPAN[0], SPAN[1], 0.08],
                    color=theme.ACCENT_1, stroke_width=2, stroke_opacity=0.5))
            return g

        fuzz = always_redraw(bundle)
        self.add(fuzz)
        self.play(FadeIn(fuzz), run_time=1.0)

        def quanta_label(n):
            word = "quantum" if n == 1 else "quanta"
            lab = self.annotation(f"n = {n:,} {word}".replace(",", " "),
                                  color=theme.HIGHLIGHT)
            lab.move_to([0.0, -2.78, 0])
            self.add_fixed_in_frame_mobjects(lab)
            self.remove(lab)
            return lab

        readout = quanta_label(QUANTA[0])
        self.play(FadeIn(readout), run_time=0.7)
        self.wait(1.9)

        # Each step both fills the mode further and lets the wave travel, so the
        # picture is never a static fuzz. The phase target is derived from the
        # run_time, so the travel rate is the same here as in the clean beat.
        step = 2.8
        for n in QUANTA[1:]:
            nxt = quanta_label(n)
            # Offset cross-fade, not a fade in place: both labels sit at the
            # same point, and dissolving one through the other reads as
            # doubled text rather than as a value changing.
            self.play(nq.animate.set_value(float(n)),
                      wave.phase.animate.set_value(
                          wave.phase.get_value() + OMEGA * step),
                      FadeOut(readout, shift=UP * 0.22),
                      FadeIn(nxt, shift=UP * 0.22),
                      run_time=step, rate_func=rate_functions.linear)
            readout = nxt
        self.wait(1.4)

        # ---- and the classical wave IS that, at large n ----------------------
        # A straight swap, not a transition: at n = 10 000 the bundle and the
        # smooth curve are the same picture, so there is nothing to see. An
        # always_redraw mobject overrides FadeOut, hence clear_updaters first.
        fuzz.clear_updaters()
        self.add(wave.e_curve)
        self.play(FadeOut(fuzz), FadeOut(readout), run_time=0.9)
        self.play(Create(wave.b_curve), run_time=1.5)

        # Name the two curves, colour-matched to them (blue E / pink B is the
        # code used across the whole series, so colour carries the association)
        # and parked in empty screen space above and below the wave.
        #
        # Offsetting B along +y -- into its own oscillation plane, which would
        # have been the tidy choice -- does not work: at this 3/4 camera the
        # depth axis projects almost along the screen horizontal, so the label
        # slides sideways into the curves instead of away from them. Only z
        # buys real clearance, and both labels sit beyond the 1.3 amplitude so
        # the waves never sweep through them.
        e_lab = MathTex(r"\mathbf{E}", font_size=theme.MATH_LABEL_SIZE,
                        color=wave.e_color).move_to(axes.c2p(-3.1, 0, 1.9))
        b_lab = MathTex(r"\mathbf{B}", font_size=theme.MATH_LABEL_SIZE,
                        color=wave.b_color).move_to(axes.c2p(-3.2, 0.6, -2.15))
        self.add_fixed_orientation_mobjects(e_lab, b_lab)
        self.play(FadeIn(e_lab), FadeIn(b_lab), run_time=0.9)
        self.wait(1.9)

        run = 5.0
        self.play(wave.phase.animate.set_value(
            wave.phase.get_value() + OMEGA * run),
            run_time=run, rate_func=rate_functions.linear)

        # Ramp the frequency up until the wave blurs; the single line lands
        # with it. (Two earlier lines were cut: the blur makes the point.)
        self.play(FadeIn(bottom), run_time=0.8)
        self.play(wave.phase.animate.set_value(
            wave.phase.get_value() + 114 * PI),
            run_time=5.0, rate_func=rate_functions.ease_in_sine)
        self.wait(14.3)
