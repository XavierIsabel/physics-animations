"""S7b — Turn both knobs at once, and the shape is always an ellipse.

S6 turned the phase with the amplitudes held equal; S7 turned the amplitude
ratio with the components held in phase. Each knob was explored with the other
one pinned, so the obvious next question is what happens when both move -- and
whether the answer is a zoo.

It is not, and that is the point of the scene. Two perpendicular sinusoids can
trace the whole Lissajous zoo (figure-eights, pretzels, self-crossing curves),
but every one of those needs the two components to run at DIFFERENT
frequencies. Here they cannot: both components are the same wave. Eliminating t
from

    Ex = Ax cos(wt),   Ey = Ay cos(wt + d)

gives the conic

    (x/Ax)^2 + (y/Ay)^2 - 2 (x/Ax)(y/Ay) cos d = sin^2 d

whose discriminant B^2 - 4AC = 4(cos^2 d - 1)/(Ax Ay)^2 is negative for every d
that is not 0 or pi, i.e. an ellipse for every setting of the two knobs, with
the straight line as the degenerate case. That impossibility -- no figure-eight
is available -- is what forces the ellipse into existence as a named object,
rather than it being introduced.

So a pure state is: a size, a tilt (azimuth psi), a fatness (ellipticity chi),
and one more thing the frozen picture cannot show -- which way round the field
goes. That fourth item is deliberately set up here, because it is exactly what
S4b's linear polarizer turns out to be blind to, and therefore what forces the
fourth Stokes parameter.

Sense of rotation, in this project's e^{+i omega t} convention: the real field
is (Ax cos wt, Ay cos(wt + d)), whose velocity at t = 0 is (0, -Ay sin d). For
d in (0, pi) that is downward at the right-hand side of the curve, i.e.
CLOCKWISE as drawn (x right, y up), and correspondingly S3 = -2 Ax Ay sin d
< 0. Flipping the sign of d gives the identical drawn ellipse (psi depends on
cos d, |chi| on |sin d|) running the other way. Both facts are checked in
tests/test_ellipse.py rather than asserted here.

psi, chi and the ellipse itself are COMPUTED from shared.optics, not
hard-coded, so the drawing and the numbers on it cannot drift apart. The
numbers live in the legend rather than on the drawing: an earlier cut labelled
the azimuth arc in place and the dashed major axis ran straight through the
label at exactly the angle being measured.

Render:  uv run manim render projects/02_polarization/s7b_ellipse.py S7bEllipse -pql
"""

from __future__ import annotations

import numpy as np
from manim import (
    Arc, ArcBetweenPoints, Dot, DashedLine, FadeIn, FadeOut, Line,
    NumberPlane, ParametricFunction, Rectangle, Transform, VGroup,
    ValueTracker, always_redraw, rate_functions,
    DOWN, LEFT, RIGHT, UP,
)

from shared.scenes import BaseScene
from shared import optics, theme

# The worked example. The RATIO is chosen so psi (23 deg) and chi (15 deg) come
# out as visibly different numbers: at Ax = Ay they are nearly equal, which
# invites the viewer to read them as the same quantity. The overall size is set
# so the ellipse fills its plane -- drawn smaller, it left the middle band
# looking empty even though the plane itself spanned it.
AX, AY = 2.0, 1.0
DELTA = np.radians(40.0)

# The zoo: (nx, ny, phase, label) before the collapse, and the relative phase
# each panel settles on once the frequencies are made equal.
ZOO = [
    ((1, 2, np.pi / 2), "1 : 2", np.radians(30.0)),
    ((2, 3, 0.0), "2 : 3", np.radians(60.0)),
    ((3, 4, np.pi / 2), "3 : 4", np.radians(90.0)),
]
# The middle band runs from just under the caption (~2.4) to just above the
# takeaway (~-2.9), so its centre is a little below the screen centre. Sizing
# the panels to fill it is what keeps the lower third from reading as dead.
PANEL_HALF = 1.68
PANEL_Y = -0.25
# Beat 4's pair sits in the left half so it cannot reach the legend on the
# right; the legend has to stay up, because it is the answer accumulating.
PAIR_HALF = 1.4
PAIR_SCALE = 0.62


class S7bEllipse(BaseScene):
    def construct(self):
        title = self.pin_title("What Shape Does the Field Actually Trace?")
        self.play(FadeIn(title), run_time=1.0)

        # ---- Beat 1: the zoo, as the foil -----------------------------------
        cap = self.caption(
            "Two perpendicular oscillations can trace all of these"
        ).next_to(title, DOWN, buff=0.34)

        frames, curves, ratios = VGroup(), VGroup(), VGroup()
        for i, ((nx, ny, ph), label, _) in enumerate(ZOO):
            cx = self.column(i, 3)[0]
            frames.add(self._panel(cx, PANEL_Y, PANEL_HALF))
            curves.add(self._liss(cx, PANEL_Y, nx, ny, ph, theme.ACCENT_1))
            ratios.add(self.annotation(label, color=theme.MUTED).move_to(
                [cx, PANEL_Y - PANEL_HALF - 0.42, 0]))

        self.play(FadeIn(cap), FadeIn(frames), run_time=1.1)
        self.play(*[FadeIn(c) for c in curves], *[FadeIn(r) for r in ratios],
                  run_time=1.6)
        self.wait(4.4)

        # ---- Beat 2: same frequency rules the whole zoo out ------------------
        cap2 = self.caption(
            "But only if the two run at different frequencies"
        ).next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25),
                  FadeIn(cap2, shift=UP * 0.25), run_time=0.9)
        cap = cap2
        self.wait(3.6)

        # The collapse IS the argument: force the frequencies equal and every
        # one of those curves becomes an ellipse. Transform rather than a live
        # frequency sweep, because a non-integer ratio traces an open curve that
        # scribbles over the panel and reads as a rendering fault.
        targets, new_ratios = [], []
        for i, ((_, _, _), _, settle) in enumerate(ZOO):
            cx = self.column(i, 3)[0]
            targets.append(self._liss(cx, PANEL_Y, 1, 1, settle, theme.HIGHLIGHT))
            new_ratios.append(self.annotation("1 : 1", color=theme.HIGHLIGHT).move_to(
                [cx, PANEL_Y - PANEL_HALF - 0.42, 0]))
        # The caption turns over WITH the collapse, not several seconds after
        # it: a premise still on screen while its consequence has already
        # played reads as the picture having moved on without the words.
        cap3 = self.caption(
            "One wave, so one frequency: the zoo is not available"
        ).next_to(title, DOWN, buff=0.34)
        self.play(
            *[Transform(c, t) for c, t in zip(curves, targets)],
            *[FadeOut(r) for r in ratios],
            *[FadeIn(t) for t in new_ratios],
            FadeOut(cap, shift=UP * 0.25), FadeIn(cap3, shift=UP * 0.25),
            run_time=2.6)
        cap = cap3
        self.wait(7.4)

        # ---- Beat 3: so the shape is three numbers ---------------------------
        self.play(FadeOut(frames), FadeOut(curves),
                  *[FadeOut(r) for r in new_ratios],
                  FadeOut(cap), run_time=1.0)

        plane = NumberPlane(
            x_range=[-2.4, 2.4], y_range=[-2.4, 2.4],
            background_line_style={"stroke_color": theme.MUTED,
                                   "stroke_opacity": 0.2},
        ).scale(1.0).shift(LEFT * 3.5 + DOWN * 0.2)
        ellipse = self._field_curve(plane, AX, AY, DELTA, theme.ACCENT_1)
        self.play(FadeIn(plane), FadeIn(ellipse), run_time=1.3)

        # Everything quantitative comes out of shared.optics, so the arc drawn
        # on screen and the number printed beside it are the same computation.
        geom = optics.polarization_ellipse(
            optics.jones_to_coherence([AX, AY * np.exp(1j * DELTA)]))
        psi, a, b = geom["tilt"], geom["semi_major"], geom["semi_minor"]
        chi = np.arctan2(b, a)

        major = DashedLine(
            plane.c2p(-a * np.cos(psi), -a * np.sin(psi)),
            plane.c2p(a * np.cos(psi), a * np.sin(psi)),
            color=theme.HIGHLIGHT, stroke_width=2.5, dash_length=0.11)
        minor = DashedLine(
            plane.c2p(b * np.sin(psi), -b * np.cos(psi)),
            plane.c2p(-b * np.sin(psi), b * np.cos(psi)),
            color=theme.ACCENT_5, stroke_width=2.5, dash_length=0.11)
        arc = Arc(radius=0.78, start_angle=0.0, angle=psi,
                  arc_center=plane.c2p(0, 0), color=theme.ACCENT_2,
                  stroke_width=3.5)

        # The legend is the payload, so each row arrives exactly as its feature
        # is drawn: it is a caption for something already on screen, never an
        # announcement of something to come. The measured values live here, not
        # beside the arc, and each row is coloured to match the thing it names.
        rows = self._legend(
            [("size", "how much energy", theme.ACCENT_1),
             (f"ψ = {np.degrees(psi):.0f}°", "how it is tilted", theme.ACCENT_2),
             (f"χ = {np.degrees(chi):.0f}°", "how fat it is", theme.ACCENT_5)],
            reserve=[("sense", "which way round", theme.HIGHLIGHT)])
        rows.set_x(self.column(2, 4, 2)[0]).set_y(0.15)

        self.play(FadeIn(rows[0]), run_time=0.9)
        self.wait(2.7)
        self.play(FadeIn(major), FadeIn(arc), FadeIn(rows[1]), run_time=1.3)
        self.wait(3.4)
        self.play(FadeIn(minor), FadeIn(rows[2]), run_time=1.3)
        self.wait(4.0)

        # ---- Beat 4: the one thing the frozen picture cannot show ------------
        self.play(FadeOut(plane), FadeOut(major), FadeOut(minor), FadeOut(arc),
                  run_time=0.9)

        # The same ellipse twice. psi depends on cos(delta) and |chi| on
        # |sin(delta)|, so +delta and -delta draw an identical curve; only the
        # direction of travel differs. Splitting the one curve into two copies
        # keeps that "same shape" claim visible rather than asserted.
        #
        # Both panels sit in the LEFT half, on columns 0 and 1 of four. Putting
        # them on halves (columns 0 and 1 of two) drove the right-hand panel
        # straight through the legend, which the composition auditor cannot
        # see: it compares text against text, and a panel is a Rectangle.
        left_x, right_x = self.column(0, 4)[0], self.column(1, 4)[0]
        pair, dots, arrows = VGroup(), [], VGroup()
        spin = ValueTracker(0.0)
        for cx, d in ((left_x, DELTA), (right_x, -DELTA)):
            pair.add(self._panel(cx, PANEL_Y, PAIR_HALF))
            pair.add(self._xy_ellipse(cx, PANEL_Y, d, theme.ACCENT_1))
            arrows.add(self._sense_arrow(cx, PANEL_Y, d))
            dots.append(self._runner(cx, PANEL_Y, d, spin))

        self.play(Transform(ellipse, pair), run_time=1.3)
        self.remove(ellipse)
        self.add(pair)

        cap4 = self.caption(
            "Same ellipse, and the picture cannot tell them apart"
        ).next_to(title, DOWN, buff=0.34)
        self.play(FadeIn(cap4), run_time=0.9)
        self.wait(3.2)

        self.add(*dots)
        self.play(FadeIn(arrows), FadeIn(rows[3]), run_time=1.0)
        self.play(spin.animate.set_value(4 * np.pi), run_time=6.0,
                  rate_func=rate_functions.linear)

        # The takeaway lands here rather than at the very end: the dots have
        # to keep turning for a while for the opposite senses to register,
        # and holding the bottom band empty through all of it leaves the
        # frame bottom-heavy with nothing in it.
        takeaway = self.conclusion(
            "A pure state is one ellipse, plus a sense of rotation")
        self.play(FadeIn(takeaway), run_time=0.9)
        self.play(spin.animate.set_value(4 * np.pi + 6 * np.pi), run_time=9.0,
                  rate_func=rate_functions.linear)
        self.wait(2.2)

    # ---- drawing helpers ----------------------------------------------------

    @staticmethod
    def _panel(cx, cy, half):
        """A thumbnail frame with faint axes.

        Deliberately not a NumberPlane: at this size its gridlines dominate the
        curve, and its .width disagrees with its true left/right span, which
        makes it awkward to place three of them on the column grid.
        """
        frame = Rectangle(width=2 * half, height=2 * half,
                          stroke_color=theme.MUTED, stroke_opacity=0.3,
                          stroke_width=2).move_to([cx, cy, 0])
        ax = Line([cx - half, cy, 0], [cx + half, cy, 0],
                  stroke_color=theme.MUTED, stroke_opacity=0.16, stroke_width=1.5)
        ay = Line([cx, cy - half, 0], [cx, cy + half, 0],
                  stroke_color=theme.MUTED, stroke_opacity=0.16, stroke_width=1.5)
        return VGroup(frame, ax, ay)

    @staticmethod
    def _liss(cx, cy, nx, ny, phase, color, s=1.05):
        return ParametricFunction(
            lambda t: np.array([cx + s * np.cos(nx * t),
                                cy + s * np.cos(ny * t + phase), 0]),
            t_range=[0, 2 * np.pi, 0.008], color=color, stroke_width=3.5)

    @classmethod
    def _xy_ellipse(cls, cx, cy, delta, color, s=0.62):
        """The worked example's ellipse, drawn in raw screen coordinates."""
        return ParametricFunction(
            lambda t: np.array([cx + s * AX * np.cos(t),
                                cy + s * AY * np.cos(t + delta), 0]),
            t_range=[0, 2 * np.pi, 0.008], color=color, stroke_width=3.5)

    @staticmethod
    def _field_curve(plane, ax, ay, delta, color):
        return ParametricFunction(
            lambda t: plane.c2p(ax * np.cos(t), ay * np.cos(t + delta)),
            t_range=[0, 2 * np.pi, 0.008], color=color, stroke_width=4)

    @staticmethod
    def _runner(cx, cy, delta, spin, s=0.62):
        def pos():
            t = spin.get_value()
            return np.array([cx + s * AX * np.cos(t),
                             cy + s * AY * np.cos(t + delta), 0])
        return always_redraw(lambda: Dot(pos(), radius=0.085,
                                         color=theme.HIGHLIGHT))

    @staticmethod
    def _sense_arrow(cx, cy, delta, s=PAIR_SCALE):
        """A curved arrow on the curve showing the direction of travel.

        Drawn from the actual parametrization at two nearby t, so it can never
        disagree with the dot riding the same curve: increasing t is what the
        dot does, and this is the same increasing t.
        """
        # Same two POINTS on both panels, opposite order, so the pair differs
        # only in the direction of the arrow.
        #
        # The identity is point(t, -d) = point(-t, +d): the two curves are one
        # point set traced oppositely. So the -d panel covers the +d panel's
        # [t0, t1] span over parameters [-t1, -t0], and traversing THAT with
        # increasing t (which is what the dot does) runs it backwards.
        #
        # Negating t0 and t1 in place is the tempting version and it is wrong:
        # it lands on the same two points in the same ORDER, so both arrows
        # come out pointing the same way while sitting exactly on top of the
        # claim that they differ. The range has to be reversed, not just
        # negated. Using the same t on both panels is wrong differently: the
        # arrows sit on different branches, and the two ellipses then read as
        # different shapes -- the opposite of what the beat asserts.
        t0, t1 = (0.35, 1.35) if delta > 0 else (-1.35, -0.35)
        p0 = np.array([cx + s * AX * np.cos(t0), cy + s * AY * np.cos(t0 + delta), 0])
        p1 = np.array([cx + s * AX * np.cos(t1), cy + s * AY * np.cos(t1 + delta), 0])
        arc = ArcBetweenPoints(p0, p1, angle=-0.5 if delta > 0 else 0.5,
                               color=theme.HIGHLIGHT, stroke_width=6)
        arc.add_tip(tip_length=0.28, tip_width=0.24)
        return arc

    def _legend(self, specs, reserve=()):
        """Rows of `symbol  gloss`, with the glosses on one shared left edge.

        Rows are laid out including the ones that arrive later (`reserve`), so
        a row appearing mid-scene never nudges the rows already on screen.
        Ragged glosses are the thing to avoid here: arranging the rows
        aligned_edge=LEFT alone lines up the *symbols*, and since the symbols
        differ in width ("size" against "ψ = 23°") the glosses then step in and
        out and the block reads as accidental.
        """
        rows = VGroup()
        for text, gloss, color in [*specs, *reserve]:
            rows.add(VGroup(self.annotation(text, color=color),
                            self.annotation(gloss, color=theme.MUTED)))
        rows.arrange(DOWN, buff=0.52, aligned_edge=LEFT)
        gloss_x = max(row[0].get_right()[0] for row in rows) + 0.34
        for row in rows:
            row[1].set_y(row[0].get_center()[1])
            row[1].shift(RIGHT * (gloss_x - row[1].get_left()[0]))
        return rows
