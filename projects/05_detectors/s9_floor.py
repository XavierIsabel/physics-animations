"""Ep III.1 S9 - Is there a floor no detector can beat?

The episode's impossibility result, and the scene the back half rests on.

A perfectly steady source is watched through a fixed counting window. The counts
scatter anyway. Then the *detector is changed*, twice, and the scatter does not
move -- because it was never in the detector.

Two things make this evidence rather than a caption of the idea:

1. The counts are SAMPLED, not chosen. `poisson_counts(100, 300, seed=...)` for
   three different seeds gives three independent 300-window runs with standard
   deviations 10.21, 10.05 and 9.69, against sqrt(100) = 10. If the numbers were
   hand-picked the scene would be asserting its own conclusion.
2. The three histograms are drawn SEQUENTIALLY IN PLACE, each from its own seed,
   each leaving a ghost outline behind. The viewer watches new numbers arrive
   and land on the same shape. Redrawing the same histogram object, or fading
   one in beside another, would prove nothing -- there would be no way to tell a
   real result from a scene that simply never recomputed anything.

The sigma bracket is pinned once and never moves again, so any drift would be
visible against it.

Colour rule for this scene: the light's randomness is amber (`HIGHLIGHT`), the
detectors are neutral (`MUTED`/`ACCENT_5`). The whole claim is that the amber
thing is not caused by the grey thing, so they must never share a colour.

Render:  uv run manim render projects/05_detectors/s9_floor.py S9Floor -pql
"""

from __future__ import annotations

import numpy as np
from manim import (
    DOWN, LEFT, RIGHT, UP,
    Dot, FadeIn, FadeOut, Line, Polygon, Rectangle, RoundedRectangle, VGroup,
    ValueTracker, always_redraw, rate_functions,
)

from shared import theme
from shared.detect import poisson_counts
from shared.scenes import BaseScene

# --- the data ---------------------------------------------------------------
MEAN = 100
N_WINDOWS = 300
SEEDS = (42, 7, 2026)
RUNS = [poisson_counts(MEAN, N_WINDOWS, seed=s) for s in SEEDS]
DETECTORS = ("photomultiplier", "camera", "photodiode")

# --- histogram geometry -----------------------------------------------------
BIN_LO, BIN_HI, BIN_W = 70, 130, 5
EDGES = np.arange(BIN_LO, BIN_HI + BIN_W, BIN_W)
HX0, HW = 0.75, 5.70          # left edge and width of the count axis on screen
HY0, HMAX = -1.55, 2.75       # baseline, and the height of a full bin
BIN_NORM = 66.0               # ONE shared vertical scale for all three runs,
                              # so a taller histogram would look taller

# --- the experiment, left panel ---------------------------------------------
SRC_X, FACE_X, BEAM_Y = -6.45, -1.95, 0.80
N_STREAM = 34
STREAM_RNG = np.random.default_rng(11)
PHASES = STREAM_RNG.uniform(0.0, 1.0, N_STREAM)
OFFSETS = STREAM_RNG.uniform(-0.42, 0.42, N_STREAM)
STREAM_SPEED = 0.30           # fraction of the path per second


GATE_X = FACE_X - 0.30
GATE_U = (GATE_X - SRC_X) / (FACE_X - SRC_X)


def x_of(count):
    return HX0 + (count - BIN_LO) / (BIN_HI - BIN_LO) * HW


def detector_icon(kind, centre):
    """A distinguishable innards for each detector.

    The scene's late claim is that *changing the detector* changes nothing about
    the scatter. If the swap were only a word changing under an empty box, the
    viewer would have no reason to believe a detector had been swapped at all,
    and the scene would be captioning its conclusion rather than showing it.
    """
    c = np.asarray(centre, dtype=float)
    g = VGroup()
    if kind == "photomultiplier":
        # a dynode chain: short plates alternating across the tube
        for i in range(5):
            y = 0.62 - i * 0.31
            x = -0.26 if i % 2 == 0 else 0.26
            g.add(Line(c + [x - 0.16, y - 0.05, 0], c + [x + 0.16, y + 0.05, 0],
                       color=theme.ACCENT_5, stroke_width=3.5))
    elif kind == "camera":
        # a pixel array
        for i in range(3):
            for j in range(3):
                g.add(Rectangle(width=0.24, height=0.24, stroke_width=2,
                                stroke_color=theme.ACCENT_5, fill_opacity=0.0)
                      .move_to(c + [(j - 1) * 0.29, 0.34 - i * 0.29, 0]))
    else:
        # a diode symbol: triangle into a bar
        g.add(Polygon(c + [-0.26, 0.30, 0], c + [-0.26, -0.30, 0],
                      c + [0.22, 0.0, 0], stroke_width=2.5,
                      color=theme.ACCENT_5, fill_opacity=0.0))
        g.add(Line(c + [0.22, 0.34, 0], c + [0.22, -0.34, 0],
                   color=theme.ACCENT_5, stroke_width=3.5))
    return g


class S9Floor(BaseScene):
    def construct(self):
        title = self.pin_title("Is There a Floor No Detector Can Beat?")
        self.play(FadeIn(title), run_time=0.9)

        # ---- the source and its stream ------------------------------------
        source = Dot([SRC_X, BEAM_Y, 0], radius=0.16, color=theme.HIGHLIGHT)
        src_lab = self.annotation("source", color=theme.MUTED)
        src_lab.move_to([SRC_X, BEAM_Y - 0.95, 0])

        clock = ValueTracker(0.0)
        clock.add_updater(lambda m, dt: m.increment_value(dt))
        self.add(clock)

        # 0 = shut, 1 = open. Drives both the shutter blades and whether any
        # photon is allowed past them, so "open the window" is something the
        # viewer watches rather than something the narration asserts.
        gate = ValueTracker(1.0)

        def stream_now():
            t = clock.get_value()
            shut = gate.get_value() < 0.5
            g = VGroup()
            for ph, dy in zip(PHASES, OFFSETS):
                u = (ph + t * STREAM_SPEED) % 1.0
                if shut and u > GATE_U:
                    continue
                g.add(Dot([SRC_X + u * (FACE_X - SRC_X), BEAM_Y + dy, 0],
                          radius=0.055, color=theme.HIGHLIGHT,
                          fill_opacity=0.85))
            return g

        stream = always_redraw(stream_now)

        def blades_now():
            o = gate.get_value()
            half = 0.03 + 0.50 * o          # shut, the blades all but meet
            g = VGroup()
            for sgn in (+1, -1):
                g.add(Rectangle(
                    width=0.13, height=0.50, stroke_width=0,
                    fill_color=theme.ACCENT_5, fill_opacity=0.9,
                ).move_to([GATE_X, BEAM_Y + sgn * (half + 0.25), 0]))
            return g

        blades = always_redraw(blades_now)

        # The detector: a neutral body whose *contents* change when it is
        # swapped, so a swap reads as a swap rather than as a relabelling.
        body = RoundedRectangle(width=1.15, height=1.80, corner_radius=0.12,
                                stroke_color=theme.MUTED, stroke_width=2.5,
                                fill_color=theme.MUTED, fill_opacity=0.05)
        body.move_to([FACE_X + 0.72, BEAM_Y, 0])
        icon = detector_icon(DETECTORS[0], body.get_center())

        rate = self.annotation("100 photons per window, on average",
                               color=theme.MUTED)
        rate.move_to([-3.55, 2.08, 0])

        cap = self.caption("The source rate never changes")
        cap.next_to(title, DOWN, buff=0.34)

        self.play(FadeIn(cap), FadeIn(source), FadeIn(src_lab), run_time=0.9)
        self.add(stream)
        self.play(FadeIn(body), FadeIn(icon), FadeIn(rate), run_time=0.9)
        self.add(blades)
        self.wait(10.0)

        # ---- the counting window ------------------------------------------
        det_name = self.annotation(DETECTORS[0], color=theme.ACCENT_5)
        det_name.move_to([FACE_X + 0.72, BEAM_Y - 1.42, 0])

        shown = ValueTracker(0.0)
        run_idx = ValueTracker(0.0)

        def _k():
            return int(round(min(max(shown.get_value(), 0.0), N_WINDOWS)))

        def _run():
            return RUNS[int(round(run_idx.get_value()))]

        # Nothing is shown before the first window closes: a "count =" with no
        # number reads as a broken readout rather than as an empty one.
        readout = always_redraw(lambda: (
            self.annotation(f"count = {_run()[_k() - 1]}", color=theme.HIGHLIGHT)
            .move_to([-3.55, -1.05, 0]) if _k() else VGroup()))

        stats = always_redraw(lambda: (
            self.annotation(
                f"{_k()} windows    mean {_run()[:_k()].mean():.1f}"
                f"    spread {_run()[:_k()].std(ddof=1):.1f}",
                color=theme.MUTED).move_to([-3.55, -1.72, 0])
            if _k() > 1 else VGroup()))

        # ---- the histogram -------------------------------------------------
        axis = Line([HX0, HY0, 0], [HX0 + HW, HY0, 0],
                    color=theme.MUTED, stroke_width=2)
        ticks = VGroup()
        for c in (70, 100, 130):
            ticks.add(Line([x_of(c), HY0, 0], [x_of(c), HY0 - 0.14, 0],
                           color=theme.MUTED, stroke_width=2))
            ticks.add(self.annotation(str(c), color=theme.MUTED)
                      .scale(0.8).move_to([x_of(c), HY0 - 0.42, 0]))

        def bars_now():
            k = _k()
            g = VGroup()
            if k == 0:
                return g
            counts, _ = np.histogram(_run()[:k], bins=EDGES)
            for lo, n in zip(EDGES[:-1], counts):
                if n == 0:
                    continue
                h = n / BIN_NORM * HMAX
                g.add(Rectangle(
                    width=HW / (len(EDGES) - 1) * 0.88, height=h,
                    stroke_width=0, fill_color=theme.HIGHLIGHT,
                    fill_opacity=0.85,
                ).move_to([x_of(lo + BIN_W / 2), HY0 + h / 2, 0]))
            return g

        bars = always_redraw(bars_now)
        hist_lab = self.annotation("counts per window", color=theme.MUTED)
        hist_lab.move_to([x_of(MEAN), 1.98, 0])

        self.play(FadeIn(axis), FadeIn(ticks), FadeIn(hist_lab),
                  FadeIn(det_name), run_time=0.8)
        self.add(readout, stats, bars)
        gate.set_value(0.0)

        # Four counts, one at a time, each spoken aloud in the narration. The
        # window has to visibly open and shut around each one: the count is the
        # consequence of the window, not an event that happens beside it.
        for i in range(1, 5):
            self.play(gate.animate.set_value(1.0), run_time=0.28)
            self.wait(1.35)
            self.play(gate.animate.set_value(0.0),
                      shown.animate.set_value(i), run_time=0.32)
            self.wait(0.9)
        self.wait(1.4)
        gate.set_value(1.0)

        # ---- the rest of the run, then the spread --------------------------
        cap2 = self.caption("Photons arrive independently")
        cap2.next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap2, shift=UP * 0.25),
                  run_time=0.8)
        cap = cap2

        self.play(shown.animate.set_value(N_WINDOWS), run_time=5.0,
                  rate_func=rate_functions.ease_out_cubic)

        # The sigma bracket is pinned ONCE here and never moves again, so any
        # later drift would be visible against it.
        span = VGroup(
            Line([x_of(MEAN - 10), HY0 - 0.86, 0],
                 [x_of(MEAN + 10), HY0 - 0.86, 0],
                 color=theme.HIGHLIGHT, stroke_width=3),
            Line([x_of(MEAN - 10), HY0 - 0.74, 0],
                 [x_of(MEAN - 10), HY0 - 0.98, 0],
                 color=theme.HIGHLIGHT, stroke_width=3),
            Line([x_of(MEAN + 10), HY0 - 0.74, 0],
                 [x_of(MEAN + 10), HY0 - 0.98, 0],
                 color=theme.HIGHLIGHT, stroke_width=3),
        )
        span_lab = self.annotation("√100 = 10", color=theme.HIGHLIGHT)
        span_lab.move_to([x_of(MEAN), HY0 - 1.36, 0])
        self.play(FadeIn(span), FadeIn(span_lab), run_time=0.9)
        self.wait(9.2)

        # ---- change the detector -------------------------------------------
        cap3 = self.caption("Same light, a different detector")
        cap3.next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap3, shift=UP * 0.25),
                  run_time=0.8)
        cap = cap3

        ghosts = VGroup()
        for j in (1, 2):
            # Freeze the finished histogram as a faint outline, so the next run
            # is visibly a NEW set of numbers landing on the same shape.
            ghost = bars_now().copy()
            for b in ghost:
                b.set_fill(opacity=0.0).set_stroke(
                    color=theme.HIGHLIGHT, width=2.0, opacity=0.5)
            ghosts.add(ghost)
            self.add(ghost)

            new_name = self.annotation(DETECTORS[j], color=theme.ACCENT_5)
            new_name.move_to(det_name.get_center())
            new_icon = detector_icon(DETECTORS[j], body.get_center())
            self.play(
                FadeOut(det_name, shift=DOWN * 0.2),
                FadeIn(new_name, shift=DOWN * 0.2),
                FadeOut(icon, scale=0.6),
                FadeIn(new_icon, scale=0.6),
                shown.animate.set_value(0.0),
                run_time=0.7,
            )
            det_name, icon = new_name, new_icon
            run_idx.set_value(j)
            self.play(shown.animate.set_value(N_WINDOWS), run_time=3.6,
                      rate_func=rate_functions.ease_out_cubic)
            self.wait(3.4)

        self.wait(2.0)

        takeaway = self.conclusion("The randomness is in the light, not in the instrument")
        self.play(FadeIn(takeaway), run_time=0.9)
        self.wait(4.5)

        # always_redraw fights FadeOut; drop the updaters before the scene ends.
        for m in (stream, blades, bars, readout, stats):
            m.clear_updaters()
        clock.clear_updaters()
