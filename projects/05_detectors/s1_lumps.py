"""Ep III.1 S1 - What is the smallest amount of light?

The episode's opening fact, and the establishing shot for its recurring image.

Three glasses fluoresce under a UV lamp. The lamp is turned down, and down
again, and the tonic water's glow does not fade smoothly: it breaks into
separate flashes arriving at random. Then the second half of what a detector is:
it never sees the field, only what landed while it was looking. That is the same
obstruction Episode I.1 opened with, about a different quantity.

The dimming has to be CONTINUOUS and the break-up has to happen at the end of
it, because the claim is that granularity was always there and only becomes
visible when the rate falls. Cutting from a smooth glow to flashes would look
like two pictures rather than one picture at two rates.

Layout note, learned the hard way: the first version put the lamp at y = 2.35,
where its body sat across the caption, and ran the wave through the milk glass.
The composition auditor caught neither, because it only compares text against
text. The wave beat now gets the frame to itself: the other two glasses clear
out, which is honest as well as tidy, since from here on the episode is about
one detector looking at one sample.

Colours are the real emission bands, checked while planning: quinine blue at
~450 nm, riboflavin yellow-green at ~525 nm, and olive oil RED at ~675 nm from
chlorophylls, which is not what a first guess suggests.

Render:  uv run manim render projects/05_detectors/s1_lumps.py S1Lumps -pql
"""

from __future__ import annotations

import pathlib
import sys

import numpy as np
from manim import (
    DOWN, UP,
    Dot, FadeIn, FadeOut, Line, VGroup, ValueTracker, always_redraw,
    rate_functions,
)

from shared import theme
from shared.detect import photon_rate
from shared.scenes import BaseScene

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _parts as P                                                # noqa: E402

ROW_Y = -0.45
LAMP_Y = 2.12
GAP = 3.15
GSCALE = 1.42
TONIC_X = -GAP

# Flash events in the tonic-water glass, seeded so every render agrees.
FLASH_RNG = np.random.default_rng(31)
N_FLASH = 52
FLASH_PERIOD = 5.0
FLASH_T = np.sort(FLASH_RNG.uniform(0.0, FLASH_PERIOD, N_FLASH))
FLASH_XY = FLASH_RNG.uniform(-1.0, 1.0, (N_FLASH, 2))

# The lamp's three settings: a milliwatt, a nanowatt, a femtowatt of green
# light. The photon rates on screen are computed from them, not typed in.
LAMP_POWERS_W = (1e-3, 1e-9, 1e-15)
GREEN_M = 550e-9
TALLY_RATE = 9.4               # flashes per second the counter adds up


def _times_ten_to(x):
    """'2.8 × 10¹⁵' for 2.77e15."""
    exponent = int(np.floor(np.log10(x)))
    digits = str(exponent).translate(str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹"))
    return f"{x / 10 ** exponent:.1f} × 10{digits}"


RATE_TEXT = tuple(f"{_times_ten_to(photon_rate(p, GREEN_M))} photons per second"
                  for p in LAMP_POWERS_W)


class S1Lumps(BaseScene):
    def construct(self):
        title = self.pin_title("What Is the Smallest Amount of Light?")
        self.play(FadeIn(title), run_time=0.9)

        lamp = P.uv_lamp([0, LAMP_Y, 0], width=7.0, reach=3.95)
        bright = ValueTracker(1.0)
        row = always_redraw(lambda: P.glass_row(
            [0, ROW_Y, 0], gap=GAP, scale=GSCALE,
            brightness=(bright.get_value(),) * 3))

        labels = VGroup(*[
            self.annotation(P.GLASSES[i][0], color=theme.MUTED)
            .move_to([(i - 1) * GAP, ROW_Y - 1.62, 0])
            for i in range(3)
        ])

        cap = self.caption("One lamp, three fluorophores")
        cap.next_to(title, DOWN, buff=0.34)

        self.play(FadeIn(cap), FadeIn(lamp), run_time=0.9)
        self.add(row)
        self.play(FadeIn(labels), run_time=0.8)
        self.wait(8.8)

        # ---- turn it down --------------------------------------------------
        rate = always_redraw(lambda: self.annotation(
            RATE_TEXT[0] if bright.get_value() > 0.5 else
            (RATE_TEXT[1] if bright.get_value() > 0.12 else RATE_TEXT[2]),
            color=theme.HIGHLIGHT).move_to([0, ROW_Y - 2.28, 0]))
        self.add(rate)
        self.play(bright.animate.set_value(0.30), lamp.animate.set_opacity(0.5),
                  run_time=2.4, rate_func=rate_functions.linear)
        self.play(bright.animate.set_value(0.06), lamp.animate.set_opacity(0.22),
                  run_time=2.4, rate_func=rate_functions.linear)
        self.wait(1.4)

        # ---- and it stops being smooth -------------------------------------
        clock = ValueTracker(0.0)
        clock.add_updater(lambda m, dt: m.increment_value(dt))
        self.add(clock)
        flash_x = ValueTracker(TONIC_X)

        def flashes_now():
            t = clock.get_value() % FLASH_PERIOD
            cx = flash_x.get_value()
            g = VGroup()
            for t0, (dx, dy) in zip(FLASH_T, FLASH_XY):
                age = t - t0
                if 0.0 <= age < 0.34:
                    g.add(Dot([cx + dx * 0.46, ROW_Y - 0.32 + dy * 0.60, 0],
                              radius=0.068, color=theme.ACCENT_1,
                              fill_opacity=1.0 - age / 0.34))
            return g

        cap2 = self.caption("The glow stops being smooth")
        cap2.next_to(title, DOWN, buff=0.34)
        flashes = always_redraw(flashes_now)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap2, shift=UP * 0.25),
                  bright.animate.set_value(0.0), run_time=1.8)
        cap = cap2
        self.add(flashes)
        self.wait(12.4)

        # ---- and the detector never saw the wave anyway ---------------------
        # The other two glasses clear out: from here the episode is about one
        # detector looking at one sample, and the wave beat needs the room.
        cap3 = self.caption("Nothing follows a field this fast")
        cap3.next_to(title, DOWN, buff=0.34)
        keep = VGroup(*[m for i, m in enumerate(labels) if i == 0])
        drop = VGroup(*[m for i, m in enumerate(labels) if i != 0])
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap3, shift=UP * 0.25),
                  FadeOut(drop), FadeOut(lamp), FadeOut(rate), run_time=1.0)
        cap = cap3
        rate.clear_updaters()
        row.clear_updaters()
        self.remove(row)
        solo = P.glass_row([0, ROW_Y, 0], gap=GAP, scale=GSCALE,
                           brightness=(0.0, 0.0, 0.0))[0]
        self.add(solo)
        self.play(solo.animate.move_to([-5.35, ROW_Y, 0]),
                  keep.animate.move_to([-5.35, ROW_Y - 1.62, 0]),
                  flash_x.animate.set_value(-5.35), run_time=1.1)

        # A field far too fast to resolve, in the space the glasses vacated.
        wx0, wx1, wy = -3.05, 6.05, ROW_Y + 0.15
        xs = np.linspace(wx0, wx1, 420)
        wave = VGroup(*[
            Line([a, wy + 0.62 * np.sin((a - wx0) * 12.0), 0],
                 [b, wy + 0.62 * np.sin((b - wx0) * 12.0), 0],
                 color=theme.ACCENT_3, stroke_width=2.5)
            for a, b in zip(xs[:-1], xs[1:])])
        wave_lab = self.annotation("5 × 10¹⁴ wiggles per second",
                                   color=theme.ACCENT_3)
        wave_lab.move_to([(wx0 + wx1) / 2, wy + 1.30, 0])
        self.play(FadeIn(wave), FadeIn(wave_lab), run_time=1.0)
        self.wait(6.4)

        # It smears to one averaged level: the only thing that survives.
        band = Line([wx0, wy, 0], [wx1, wy, 0],
                    color=theme.HIGHLIGHT, stroke_width=6)
        smeared = self.annotation("only the total gets through",
                                  color=theme.HIGHLIGHT)
        smeared.move_to(wave_lab.get_center())
        self.play(FadeOut(wave), FadeIn(band),
                  FadeOut(wave_lab), FadeIn(smeared), run_time=1.4)

        t0 = clock.get_value()
        tally = always_redraw(lambda: self.annotation(
            f"counted: {int((clock.get_value() - t0) * TALLY_RATE):,}",
            color=theme.HIGHLIGHT).move_to([(wx0 + wx1) / 2, wy - 1.45, 0]))
        self.add(tally)
        self.wait(7.0)

        takeaway = self.conclusion("Dim enough, and light is a countable thing")
        self.play(FadeIn(takeaway), run_time=0.9)
        self.wait(4.6)

        for m in (flashes, tally):
            m.clear_updaters()
        clock.clear_updaters()
