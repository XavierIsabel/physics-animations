"""Ep2 S14 — One mechanism, the whole way down.

Eight thumbnails in PLAY ORDER, then they collapse into the single picture the
whole episode was: a driven charge, radiating. Episode 1's recap silently went
stale when its episode was reordered, so the ordering is stated here as
load-bearing and must be re-checked if the scene list ever moves.

Eight, not fourteen: five columns would drop the shared caption fit factor
under the auditor's 0.80 "shrunk to fit" threshold, and a recap does not have
to be exhaustive to retrace the path. The beats chosen are the ones the
narration names.

Render:  uv run manim render projects/04_matter/s14_recap.py S14Recap -pql
"""

from __future__ import annotations

import numpy as np
from manim import (
    Arc, Circle, DashedVMobject, Dot, DoubleArrow, Ellipse, FadeIn, FadeOut,
    Line, ParametricFunction, Rectangle, Transform, VGroup, ValueTracker,
    Write, always_redraw, rate_functions, DOWN, ORIGIN, RIGHT, UP,
)

from shared.scenes import BaseScene
from shared import theme

N_COLS = 4
ROW_Y = [1.5, -1.15]
LABEL_DROP = 1.02


def grid_pos(i):
    from shared.scenes import Typography
    x, _ = Typography.column(i % N_COLS, N_COLS)
    return np.array([x, ROW_Y[i // N_COLS], 0])


def icon_slow(c):
    """S1: wavelets adding to a wave that arrives late."""
    ph = ValueTracker(0.0)
    ref = DashedVMobject(ParametricFunction(
        lambda x: c + np.array([x, 0.34 * np.cos(2.6 * x), 0]),
        t_range=[-0.62, 0.62, 0.01], color=theme.MUTED, stroke_width=2), num_dashes=12)
    late = always_redraw(lambda: ParametricFunction(
        lambda x: c + np.array([x, 0.34 * np.cos(2.6 * x - ph.get_value()), 0]),
        t_range=[-0.62, 0.62, 0.01], color=theme.ACCENT_1, stroke_width=3))
    return VGroup(ref, late), [(ph, 2.2, rate_functions.smooth)]


def icon_reflect(c):
    """S2: the same charges radiating backwards."""
    g = VGroup(Line(c + np.array([0, -0.6, 0]), c + np.array([0, 0.6, 0]),
                    color=theme.MUTED, stroke_width=3))
    r = ValueTracker(0.12)
    for k in (0, 1):
        g.add(always_redraw(lambda k=k: Arc(
            radius=r.get_value() + 0.24 * k, start_angle=np.pi - 1.0, angle=2.0,
            arc_center=c, color=theme.ACCENT_2, stroke_width=3)))
    return g, [(r, 0.42, rate_functions.smooth)]


def icon_aniso(c):
    """S3: the response leaves the push behind."""
    a = ValueTracker(np.pi / 4)
    well = Ellipse(width=1.25, height=0.8, color=theme.ACCENT_5,
                   stroke_width=2, stroke_opacity=0.5).move_to(c)
    push = Line(c, c + 0.55 * np.array([np.cos(np.pi / 4), np.sin(np.pi / 4), 0]),
                color=theme.ACCENT_1, stroke_width=4)
    resp = always_redraw(lambda: Line(
        c, c + 0.55 * np.array([np.cos(a.get_value()), np.sin(a.get_value()), 0]),
        color=theme.HIGHLIGHT, stroke_width=4))
    return VGroup(well, push, resp), [(a, 0.38, rate_functions.smooth)]


def icon_null(c):
    """S4: nothing along the axis."""
    lobes = ParametricFunction(
        lambda t: c + 0.62 * np.sin(t) ** 2 * np.array([np.sin(t), np.cos(t), 0]),
        t_range=[0, 2 * np.pi, 0.02], color=theme.ACCENT_2, stroke_width=3)
    axis = DashedVMobject(Line(c + np.array([0, -0.62, 0]),
                               c + np.array([0, 0.62, 0]),
                               color=theme.MUTED, stroke_width=2), num_dashes=8)
    return VGroup(axis, lobes), []


def icon_brewster(c):
    """S7: reflected and transmitted square on."""
    surf = Line(c + np.array([-0.7, 0, 0]), c + np.array([0.7, 0, 0]),
                color=theme.MUTED, stroke_width=2)
    tb = np.radians(56.31)
    tt = np.radians(33.69)
    inc = Line(c - 0.66 * np.array([np.sin(tb), -np.cos(tb), 0]), c,
               color=theme.ACCENT_1, stroke_width=3)
    refl = Line(c, c + 0.66 * np.array([np.sin(tb), np.cos(tb), 0]),
                color=theme.ACCENT_2, stroke_width=3)
    trans = Line(c, c + 0.66 * np.array([np.sin(tt), -np.cos(tt), 0]),
                 color=theme.ACCENT_1, stroke_width=2, stroke_opacity=0.55)
    elbow = VGroup(
        Line(c + 0.2 * np.array([np.sin(tb), np.cos(tb), 0]),
             c + 0.2 * (np.array([np.sin(tb), np.cos(tb), 0])
                        + np.array([np.sin(tt), -np.cos(tt), 0])),
             color=theme.HIGHLIGHT, stroke_width=2),
        Line(c + 0.2 * (np.array([np.sin(tb), np.cos(tb), 0])
                        + np.array([np.sin(tt), -np.cos(tt), 0])),
             c + 0.2 * np.array([np.sin(tt), -np.cos(tt), 0]),
             color=theme.HIGHLIGHT, stroke_width=2))
    return VGroup(surf, inc, refl, trans, elbow), []


def icon_plate(c):
    """S8: re-timed, not dimmed."""
    d = ValueTracker(0.0)
    ell = always_redraw(lambda: ParametricFunction(
        lambda th: c + 0.58 * np.array(
            [np.cos(th), np.cos(th - d.get_value()), 0]),
        t_range=[0, 2 * np.pi, 0.02], color=theme.ACCENT_5, stroke_width=3))
    return VGroup(ell), [(d, np.pi / 2, rate_functions.smooth)]


def icon_grid(c):
    """S9: absorbed along the wires."""
    g = VGroup(*[Line(c + np.array([x, -0.55, 0]), c + np.array([x, 0.55, 0]),
                      color=theme.MUTED, stroke_width=3)
                 for x in np.linspace(-0.45, 0.45, 5)])
    g.add(DoubleArrow(c + np.array([-0.78, 0, 0]), c + np.array([0.78, 0, 0]),
                      buff=0, color=theme.ACCENT_2, stroke_width=3,
                      max_tip_length_to_length_ratio=0.12, tip_length=0.14))
    return g, []


def icon_fan(c):
    """S10/S11: an ensemble of definite states."""
    g = VGroup()
    for k, (ax, by, tilt) in enumerate([(0.58, 0.2, 0.2), (0.5, 0.34, 1.1),
                                        (0.55, 0.12, 2.1), (0.42, 0.42, 0.7)]):
        g.add(ParametricFunction(
            lambda th, ax=ax, by=by, tilt=tilt: c + np.array([
                ax * np.cos(th) * np.cos(tilt) - by * np.sin(th) * np.sin(tilt),
                ax * np.cos(th) * np.sin(tilt) + by * np.sin(th) * np.cos(tilt), 0]),
            t_range=[0, 2 * np.pi, 0.03], color=theme.ACCENT_1,
            stroke_width=2, stroke_opacity=0.7))
    return g, []


ICONS = [
    (icon_slow,     "Late,\nnot slow"),          # S1
    (icon_reflect,  "Made by\nthe surface"),     # S2
    (icon_aniso,    "Not along\nthe push"),      # S3
    (icon_null,     "Nothing\non axis"),         # S4, S5
    (icon_brewster, "One exact\nangle"),         # S6, S7
    (icon_plate,    "Only\nre-timed"),           # S8
    (icon_grid,     "Absorbed"),                 # S9
    (icon_fan,      "An ensemble"),              # S10, S11
]


def charge_icon():
    """The one picture the episode was: a driven charge, radiating."""
    g = VGroup(Dot(ORIGIN, radius=0.13, color=theme.ACCENT_1),
               DoubleArrow(np.array([0, -0.5, 0]), np.array([0, 0.5, 0]), buff=0,
                           color=theme.ACCENT_1, stroke_width=4,
                           max_tip_length_to_length_ratio=0.2, tip_length=0.16))
    for r in (0.85, 1.25, 1.65):
        for s in (1, -1):
            g.add(Arc(radius=r, start_angle=-0.9 if s > 0 else np.pi - 0.9,
                      angle=1.8, arc_center=ORIGIN, color=theme.ACCENT_2,
                      stroke_width=3, stroke_opacity=0.75 - 0.18 * (r - 0.85)))
    return g


def teaser_thumb():
    """A helix, and a polarization plane turning as it goes through."""
    frame = Rectangle(width=5.0, height=2.6, stroke_color=theme.MUTED,
                      stroke_width=2, stroke_opacity=0.5, fill_opacity=0)
    helix = ParametricFunction(
        lambda t: np.array([t * 0.42 - 1.05, 0.45 * np.sin(3.4 * t), 0]),
        t_range=[0, 5.0, 0.02], color=theme.ACCENT_5, stroke_width=3)
    before = Line(np.array([-2.05, -0.5, 0]), np.array([-2.05, 0.5, 0]),
                  color=theme.ACCENT_1, stroke_width=4)
    after = Line(np.array([1.75, -0.35, 0]) + np.array([-0.35, 0.35, 0]) * 0,
                 np.array([1.75, 0.35, 0]), color=theme.ACCENT_1, stroke_width=4)
    after.rotate(np.radians(55))
    return VGroup(frame, helix, before, after)


class S14Recap(BaseScene):
    def construct(self):
        title = self.pin_title("What Did We Learn?")
        self.play(FadeIn(title))

        labels = [self.caption(cap, size=theme.LABEL_SIZE) for _, cap in ICONS]
        self.fit_columns(labels, [(i % N_COLS, N_COLS) for i in range(len(ICONS))])
        for i, lab in enumerate(labels):
            lab.set_y(grid_pos(i)[1] - LABEL_DROP)

        built = []
        for i, (builder, _) in enumerate(ICONS):
            group, beats = builder(grid_pos(i))
            lab = labels[i]
            self.play(FadeIn(group), FadeIn(lab), run_time=0.55)
            if beats:
                self.play(*[tr.animate(rate_func=rf).set_value(target)
                            for tr, target, rf in beats], run_time=1.7)
            else:
                self.wait(1.8)
            self.wait(0.4)
            built.append(VGroup(group, lab))

        self.wait(2.5)

        # ---- it was one mechanism all along ---------------------------------
        for g in built:
            g.clear_updaters()
        charge = charge_icon().move_to(DOWN * 0.15)
        self.play(*[FadeOut(g, target_position=ORIGIN, scale=0.15) for g in built],
                  FadeIn(charge), run_time=2.4)
        punch = self.conclusion("One mechanism: driven charges radiate")
        self.play(FadeIn(punch), run_time=0.9)
        self.wait(9.4)

        # ---- next episode ----------------------------------------------------
        self.play(FadeOut(charge), FadeOut(punch), run_time=0.9)
        thumb = teaser_thumb().move_to(DOWN * 0.25)
        tease = self.conclusion("How matter tells left from right")
        self.play(Transform(title, self.pin_title("Next Episode")), run_time=1.0)
        self.play(FadeIn(thumb), run_time=1.3)
        self.play(FadeIn(tease), run_time=0.9)
        self.wait(9.5)
