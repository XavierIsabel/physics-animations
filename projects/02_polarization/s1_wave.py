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
    VGroup, ValueTracker, always_redraw, rate_functions,
)

from shared.scenes import Base3DScene
from shared.em import EMWave
from shared.promise import beamsplitter_thumbnail, promise_card
from shared import theme

AMP, K = 1.3, 2.0
SPAN = (-4.0, 4.0)

#: Quadrature spread of a coherent state with a = X + iP. Fixed by the vacuum,
#: which is the whole reason the RELATIVE spread is what changes.
VACUUM_SIGMA = 0.5

#: One curve per draw from the blob. Enough to read as an ensemble, few enough
#: that the individual sinusoids stay visible rather than merging into a wash.
N_REALIZATIONS = 16
#: The count starts at 6, not 1. The drawing is normalized to constant mean
#: amplitude, so the spread at n = 1 is +-50% and the widest realizations reach
#: |z| = 2.76 against an axis range of 2.0 -- they left the axes entirely and
#: ran up into the pinned title. n = 6 is the lowest value whose worst-case
#: excursion (1.83) stays inside, and it is still plainly a bundle.
N_START, N_END = 6, 10_000
#: Left edge of the readout, held fixed so the string grows rightwards as digits
#: are added instead of re-centring itself on every tick.
READOUT_LEFT, READOUT_Y = -1.55, -2.78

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
        logn = ValueTracker(np.log10(N_START))

        def quanta_now():
            return int(round(10 ** logn.get_value()))

        def bundle():
            # One quantum number drives both the spread and the readout, so the
            # picture and the number cannot disagree.
            rel = VACUUM_SIGMA / np.sqrt(max(10 ** logn.get_value(), 1e-9))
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

        # A single readout whose NUMBER climbs, not a carousel of labels
        # cross-fading past one another. n is swept on a log scale so it moves
        # at a steady visual rate through four orders of magnitude.
        #
        # always_redraw cannot be used here: it rebuilds the glyphs through
        # become(), and a 3-D camera decides what is screen-space by looking up
        # each mobject in a set populated at the time it was fixed, so the fresh
        # glyphs would be projected as world geometry. Re-registering inside the
        # updater is what keeps the label flat against the frame.
        def quanta_text():
            lab = self.annotation(f"n = {quanta_now():,} quanta".replace(",", " "),
                                  color=theme.HIGHLIGHT)
            return lab.move_to([READOUT_LEFT + lab.width / 2, READOUT_Y, 0])

        readout = quanta_text()
        self.add_fixed_in_frame_mobjects(readout)
        self.remove(readout)
        self.play(FadeIn(readout), run_time=0.7)

        def tick(mob):
            mob.become(quanta_text())
            self.add_fixed_in_frame_mobjects(mob)

        readout.add_updater(tick)
        self.wait(1.9)

        # The mode fills and the wave travels together, so the picture is never
        # a static fuzz. The phase target is derived from the run_time, so the
        # travel rate is the same here as in the clean beat.
        climb = 11.2
        self.play(logn.animate.set_value(np.log10(N_END)),
                  wave.phase.animate.set_value(
                      wave.phase.get_value() + OMEGA * climb),
                  run_time=climb, rate_func=rate_functions.linear)
        self.wait(1.4)
        readout.clear_updaters()

        # ---- and the classical wave IS that, at large n ----------------------
        # A straight swap, not a transition: at n = 10 000 the bundle and the
        # smooth curve are the same picture, so there is nothing to see. An
        # always_redraw mobject overrides FadeOut, hence clear_updaters first.
        fuzz.clear_updaters()
        self.add(wave.e_curve)
        wave.e_curve.update()
        self.play(FadeOut(fuzz), FadeOut(readout), run_time=0.9)

        # B is drawn as a STATIC snapshot at the current phase, then handed off
        # to the live curve. Create() on an always_redraw mobject fights its own
        # updater: the animation reveals the geometry the curve was CONSTRUCTED
        # with, at phase 0, while the updater snaps it to the phase the wave has
        # actually reached, so B was drawn and then visibly flipped. The
        # snapshot goes through the wave's own field_point, so there is still
        # one source of truth for the shape.
        ph = wave.phase.get_value()
        b_entrance = ParametricFunction(
            lambda s: wave.field_point(s, ph, "B"),
            t_range=[SPAN[0], SPAN[1], 0.1],
            color=wave.b_color, stroke_width=4)
        self.play(Create(b_entrance), run_time=1.5)
        self.remove(b_entrance)
        self.add(wave.b_curve)
        wave.b_curve.update()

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

        def travel_anim(seconds, rate=rate_functions.linear):
            """The wave's own motion for `seconds`, as an animation.

            The phase target is derived from the duration through OMEGA, so a
            pacing change cannot silently alter how fast the wave travels. The
            rate_func is set on this animation rather than passed to play(),
            because a play-level rate_func is applied to every animation in the
            call and would ease the wave along with whatever rides on top.
            """
            return wave.phase.animate(rate_func=rate).set_value(
                wave.phase.get_value() + OMEGA * seconds)

        def travel(seconds, *extra):
            self.play(travel_anim(seconds), *extra, run_time=seconds)

        # This beat carries the narration's one unpaid promise: "not every
        # state does, and a later episode shows where it stops". A promise with
        # no address reads as hand-waving, so it gets a forward-reference card
        # naming the episode that pays it off. See shared/promise.py for why
        # the device looks the way it does.
        #
        # The card rides ON TOP of the travelling wave, which is the whole
        # design: stop the scene for it and it reads as an ad break. The lead
        # puts it on the sentence boundary where the promise is spoken, and the
        # three parts still add to the 5.0 s this beat always cost, so S1's
        # pacing is untouched. (It has been mis-paced three times already; do
        # not let this be the fourth.)
        #
        # `lead` is quoted in frames because manim rounds every play() up to a
        # whole frame: splitting this beat into five plays with 0.70 s of lead
        # made the scene 0.13 s longer than the single play it replaced. 10 +
        # 6 + 30 + 6 + 23 = 75 frames = exactly 5.0 s at 15 fps, and each part
        # is a whole 60 fps frame too.
        run = 5.0
        lead = 10 / 15
        card = promise_card(beamsplitter_thumbnail(),
                            "Never two clicks", "I·2 · Coherence")
        travel(lead)
        card.over(self, lambda s: [travel_anim(s)])
        travel(run - lead - card.TOTAL)

        # Ramp the frequency up until the wave blurs; the single line lands
        # with it. (Two earlier lines were cut: the blur makes the point.)
        self.play(FadeIn(bottom), run_time=0.8)
        self.play(wave.phase.animate.set_value(
            wave.phase.get_value() + 114 * PI),
            run_time=5.0, rate_func=rate_functions.ease_in_sine)
        self.wait(14.3)
