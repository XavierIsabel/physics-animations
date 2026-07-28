"""S4b — Four energies pin the state down, and no fewer.

S4 ended with the only tool we have: project onto a direction, read an energy.
So the honest next question is how many such numbers it takes before the state
is completely determined -- a counting question about the world, not about the
formalism, and one that answers itself by hitting an obstruction.

The obstruction is the scene. A linear polarizer CANNOT distinguish circular
light from unpolarized light: spin the analyzer through a full turn and both
read exactly S0/2 at every angle, so S0, S1 and S2 agree exactly on two states
that are plainly different. Those are all the numbers linear projection can
ever give, so a fourth measurement is forced -- one sensitive to the sense of
rotation, which is precisely the thing S7b showed a frozen ellipse cannot
carry. A quarter-wave delay ahead of the analyzer supplies it.

Only THEN does the bookkeeping arrive: the four readings are

    S0 = I_H + I_V     S1 = I_H - I_V
    S2 = I_45 - I_135  S3 = I_A - I_B      (A, B: the two circular settings)

and four is not a coincidence. A 2x2 Hermitian matrix has exactly four real
degrees of freedom, so the four energies carry all of J and nothing is left
over. The Stokes parameters are not a new object; they are J written as things
a detector can actually read. P falls straight out, which is what S5 and S8
need from this scene.

Everything numeric on screen is computed through shared.optics from the state
being drawn -- no value is typed in -- so the readout, the traces and the
equations cannot drift apart from each other or from the picture.

Convention: e^{+i omega t} throughout, which fixes both the sign of S3 and the
quarter-wave plate as diag(1, -i) in its fast-axis frame. The pair has to be
quoted together; see shared/optics.quarter_wave_plate and tests/test_stokes.py,
which pins the sign against the wrong-convention plate.

Render:  uv run manim render projects/02_polarization/s4b_stokes.py S4bStokes -pql
"""

from __future__ import annotations

import numpy as np
from manim import (
    Axes, DashedVMobject, Dot, DashedLine, FadeIn, FadeOut, Line, MathTex,
    NumberPlane, ParametricFunction, Rectangle, SurroundingRectangle,
    VGroup, ValueTracker,
    Write, always_redraw, rate_functions,
    DEGREES, DOWN, LEFT, RIGHT, UP,
)

from shared.scenes import BaseScene
from shared import optics, theme

# The worked elliptical state, as a Jones vector. Its Stokes parameters come
# out near (1, 0.34, 0.60, -0.72): three visibly different magnitudes and a
# negative S3, so no two numbers on screen can be confused for each other.
ALPHA = np.radians(35.0)
DELTA = np.radians(50.0)
STATE = np.array([np.cos(ALPHA), np.sin(ALPHA) * np.exp(1j * DELTA)], dtype=complex)

# S7b's clockwise circular state, reused deliberately: same handedness, so the
# sense the viewer watched there is the sense measured here.
CIRC = np.array([1, 1j], dtype=complex) / np.sqrt(2)

QWP = optics.quarter_wave_plate(np.pi / 4)

# Beat 2/3 geometry. Worked out against the bands rather than nudged: the
# caption sits at ~2.71, the interim verdict tops out at ~-3.13, and panel,
# plate badge, state label and plot have to nest between them without touching.
PX, PY, PH = 2.7, 1.35, 1.05
BADGE_Y, LABEL_Y = -0.12, -0.70


class S4bStokes(BaseScene):
    def construct(self):
        title = self.pin_title("How Many Numbers Pin a State Down?")
        self.play(FadeIn(title), run_time=1.0)

        J = optics.jones_to_coherence(STATE)
        S = optics.coherence_to_stokes(J)

        # ---- Beat 1: start counting -----------------------------------------
        cap = self.caption(
            "One filter, one reading: start counting"
        ).next_to(title, DOWN, buff=0.34)

        plane = NumberPlane(
            x_range=[-2.4, 2.4], y_range=[-2.4, 2.4],
            background_line_style={"stroke_color": theme.MUTED,
                                   "stroke_opacity": 0.2},
        ).scale(0.88).shift(LEFT * 3.5 + DOWN * 0.15)
        ellipse = ParametricFunction(
            lambda t: plane.c2p(2.0 * np.real(STATE[0] * np.exp(1j * t)),
                                2.0 * np.real(STATE[1] * np.exp(1j * t))),
            t_range=[0, 2 * np.pi, 0.008], color=theme.ACCENT_1, stroke_width=4)

        theta = ValueTracker(0.0)
        axis = always_redraw(lambda: self._analyzer(plane, theta.get_value()))
        readout = always_redraw(lambda: self.annotation(
            f"I({np.degrees(theta.get_value()) % 180:3.0f}°) = "
            f"{optics.transmitted_intensity(J, theta.get_value()):.2f}",
            color=theme.HIGHLIGHT).move_to(
                [plane.get_center()[0], plane.get_bottom()[1] - 0.42, 0]))

        self.play(FadeIn(cap), FadeIn(plane), FadeIn(ellipse), run_time=1.3)
        self.add(axis, readout)
        self.play(FadeIn(axis), run_time=0.7)

        # Visit the four linear settings. The reading on screen is computed from
        # J at the angle actually drawn, so the number and the picture are one
        # calculation, and the equations below quote the same function.
        lines = VGroup(
            MathTex(r"S_0 = I_H + I_V", font_size=theme.MATH_SIZE, color=theme.FG),
            MathTex(r"S_1 = I_H - I_V", font_size=theme.MATH_SIZE, color=theme.FG),
            MathTex(r"S_2 = I_{45} - I_{135}", font_size=theme.MATH_SIZE,
                    color=theme.FG),
        ).arrange(DOWN, buff=0.62, aligned_edge=LEFT).set_x(2.7).set_y(0.35)
        values = VGroup(*[
            MathTex(f"= {v:.2f}", font_size=theme.MATH_SIZE, color=theme.HIGHLIGHT)
            for v in (S[0], S[1], S[2])])
        for line, val in zip(lines, values):
            val.next_to(line, RIGHT, buff=0.3)

        self.play(theta.animate.set_value(np.pi / 2), run_time=2.6,
                  rate_func=rate_functions.ease_in_out_sine)
        self.play(Write(lines[0]), run_time=1.1)
        self.play(FadeIn(values[0]), run_time=0.6)
        self.wait(2.0)
        self.play(Write(lines[1]), FadeIn(values[1]), run_time=1.3)
        self.wait(2.6)
        self.play(theta.animate.set_value(np.pi / 4), run_time=1.5,
                  rate_func=rate_functions.ease_in_out_sine)
        self.play(theta.animate.set_value(3 * np.pi / 4), run_time=1.8,
                  rate_func=rate_functions.ease_in_out_sine)
        self.play(Write(lines[2]), FadeIn(values[2]), run_time=1.3)
        self.wait(4.6)

        # ---- Beat 2: the obstruction -----------------------------------------
        self.play(FadeOut(plane), FadeOut(ellipse), FadeOut(axis),
                  FadeOut(readout), FadeOut(lines), FadeOut(values),
                  FadeOut(cap), run_time=1.0)

        cap = self.caption(
            "Three numbers. Now spin the analyzer on these two"
        ).next_to(title, DOWN, buff=0.34)
        self.play(FadeIn(cap), run_time=0.8)

        J_circ = optics.jones_to_coherence(CIRC)
        J_unpol = np.eye(2, dtype=complex) / 2
        theta.set_value(0.0)

        # Each state's colour is carried consistently by its panel content, its
        # label and its trace, so the plot needs no separate legend.
        panels = VGroup()
        for cx, label, col in ((-PX, "circular", theme.ACCENT_1),
                               (PX, "unpolarized", theme.FG)):
            panels.add(self._panel(cx, PY, PH))
            panels.add(self.annotation(label, color=col).move_to([cx, LABEL_Y, 0]))

        def circ_point(t):
            return np.array([-PX + 0.62 * np.sqrt(2) * np.real(CIRC[0] * np.exp(1j * t)),
                             PY + 0.62 * np.sqrt(2) * np.real(CIRC[1] * np.exp(1j * t)), 0])

        circle = ParametricFunction(circ_point, t_range=[0, 2 * np.pi, 0.01],
                                    color=theme.ACCENT_1, stroke_width=4)
        cloud = self._cloud(PX, PY, J_unpol, 0.62)
        spin = ValueTracker(0.0)
        runner = always_redraw(lambda: Dot(circ_point(spin.get_value()),
                                           radius=0.075, color=theme.HIGHLIGHT))
        bars = VGroup(*[
            always_redraw(lambda cx=cx: self._panel_analyzer(cx, PY, PH,
                                                             theta.get_value()))
            for cx in (-PX, PX)])
        # One analyzer angle drives both panels, so it is named once, between
        # them: it fills what was otherwise a wide dead gap in the upper band
        # and makes explicit that the two panels share the single knob.
        angle_readout = always_redraw(lambda: self.annotation(
            f"θ = {np.degrees(theta.get_value()) % 360:3.0f}°",
            color=theme.ACCENT_5).move_to([0, PY, 0]))

        self.play(FadeIn(panels), FadeIn(circle), FadeIn(cloud), run_time=1.2)
        self.add(runner, bars, angle_readout)
        self.play(FadeIn(bars), run_time=0.6)

        # The plot is the evidence: two curves, computed independently from two
        # different states, drawn on top of each other and never moving.
        # Numbers on both axes instead of a prose x-label: the reading being
        # exactly one half is the whole point, so the 0.5 gridline has to be
        # legible, and the words cost vertical room the bottom band needs.
        axes = Axes(
            x_range=[0, 360, 90], y_range=[0, 1.0, 0.5],
            x_length=6.6, y_length=1.5,
            axis_config={"stroke_color": theme.MUTED, "stroke_width": 2,
                         "include_ticks": True, "font_size": 18},
            x_axis_config={"numbers_to_include": [0, 180, 360]},
            y_axis_config={"numbers_to_include": [0, 0.5, 1.0],
                           "decimal_number_config": {"num_decimal_places": 1}},
            tips=False,
        ).move_to([0, -1.8, 0])
        y_lab = MathTex("I", font_size=theme.MATH_LABEL_SIZE,
                        color=theme.MUTED).next_to(axes, LEFT, buff=0.3)
        x_lab = MathTex(r"\theta", font_size=theme.MATH_LABEL_SIZE,
                        color=theme.ACCENT_5).next_to(axes, RIGHT, buff=0.3)
        trace_c = self._trace(axes, J_circ, None, theta, theme.ACCENT_1, 6.0)
        trace_u = self._trace(axes, J_unpol, None, theta, theme.FG, 3.0,
                              dashed=True)
        cursor = always_redraw(lambda: DashedLine(
            axes.c2p(np.degrees(theta.get_value()) % 360.0, 0),
            axes.c2p(np.degrees(theta.get_value()) % 360.0, 1.0),
            color=theme.MUTED, stroke_width=1.5, dash_length=0.06))

        self.play(FadeIn(axes), FadeIn(y_lab), FadeIn(x_lab), run_time=0.9)
        self.add(trace_c, trace_u, cursor)
        # Two full turns, run_time scaled with the target so the analyzer's
        # angular rate is exactly what it was for one: pacing must not be paid
        # for by slowing the motion (the trace stops growing at 360 deg, so the
        # second lap holds the completed curve while the bars keep turning).
        self.play(theta.animate.set_value(4 * np.pi),
                  spin.animate.set_value(12 * np.pi),
                  run_time=15.0, rate_func=rate_functions.linear)
        self.wait(2.0)

        verdict = self.conclusion(
            "Identical at every angle, yet not the same light",
            color=theme.NEGATIVE)
        self.play(FadeIn(verdict), run_time=0.9)
        self.wait(7.2)

        # ---- Beat 3: so measure something that cares about rotation ----------
        cap2 = self.caption(
            "So add a quarter wave delay ahead of it"
        ).next_to(title, DOWN, buff=0.34)
        self.play(FadeOut(cap, shift=UP * 0.25), FadeIn(cap2, shift=UP * 0.25),
                  FadeOut(verdict), run_time=0.9)
        cap = cap2

        plates = VGroup(*[self._plate(cx, BADGE_Y, PH) for cx in (-PX, PX)])
        self.play(FadeIn(plates), run_time=0.9)

        self.remove(trace_c, trace_u)
        theta.set_value(0.0)
        trace_c = self._trace(axes, J_circ, QWP, theta, theme.ACCENT_1, 6.0)
        trace_u = self._trace(axes, J_unpol, QWP, theta, theme.FG, 3.0,
                              dashed=True)
        self.add(trace_c, trace_u)
        self.play(theta.animate.set_value(4 * np.pi),
                  spin.animate.set_value(12 * np.pi + 10 * np.pi),
                  run_time=14.0, rate_func=rate_functions.linear)
        self.wait(3.4)

        # ---- Beat 4: four numbers, and four is exactly J ---------------------
        self.play(FadeOut(panels), FadeOut(circle), FadeOut(cloud),
                  FadeOut(runner), FadeOut(bars), FadeOut(plates),
                  FadeOut(angle_readout),
                  FadeOut(axes), FadeOut(y_lab), FadeOut(x_lab),
                  FadeOut(trace_c), FadeOut(trace_u), FadeOut(cursor),
                  FadeOut(cap), run_time=1.0)

        s3_line = MathTex(r"S_3 = I_A - I_B", font_size=theme.MATH_SIZE,
                          color=theme.FG)
        stokes = VGroup(*[
            MathTex(tex, font_size=theme.MATH_SIZE, color=theme.FG)
            for tex in (r"S_0 = I_H + I_V", r"S_1 = I_H - I_V",
                        r"S_2 = I_{45} - I_{135}")])
        stokes.add(s3_line)
        stokes.arrange(DOWN, buff=0.5, aligned_edge=LEFT).set_y(0.5)
        vals = VGroup(*[
            MathTex(f"= {v:.2f}", font_size=theme.MATH_SIZE, color=theme.HIGHLIGHT)
            for v in S])
        for line, val in zip(stokes, vals):
            val.next_to(line, RIGHT, buff=0.3)
        # The four readings are the only thing being said here, so they start
        # screen-centred and slide aside only when J arrives to share the frame.
        # Parked left from the outset they left the right half empty for six
        # seconds with nothing to look at.
        block = VGroup(stokes, vals).set_x(0)

        self.play(FadeIn(stokes[:3]), FadeIn(vals[:3]), run_time=1.1)
        self.play(Write(s3_line), FadeIn(vals[3]), run_time=1.2)
        box = SurroundingRectangle(VGroup(s3_line, vals[3]), color=theme.HIGHLIGHT,
                                   buff=0.14, corner_radius=0.08)
        self.play(FadeIn(box), run_time=0.6)
        self.wait(4.2)

        cap = self.caption(
            "Four is not a coincidence: it is all of the correlation matrix"
        ).next_to(title, DOWN, buff=0.34)
        recon = MathTex(
            r"J \;=\; \tfrac{1}{2}\begin{pmatrix}"
            r"S_0 + S_1 & S_2 + iS_3\\ S_2 - iS_3 & S_0 - S_1"
            r"\end{pmatrix}",
            font_size=theme.MATH_SIZE, color=theme.FG).set_x(3.3).set_y(1.0)
        pol = MathTex(
            r"P \;=\; \frac{\sqrt{S_1^2 + S_2^2 + S_3^2}}{S_0}"
            f"= {optics.degree_of_polarization(J):.2f}",
            font_size=theme.MATH_SIZE, color=theme.HIGHLIGHT
        ).set_x(3.3).set_y(-1.2)

        boxed = VGroup(block, box)
        self.play(boxed.animate.set_x(-3.35), FadeIn(cap), run_time=1.1)
        self.play(Write(recon), run_time=1.6)
        self.wait(3.6)
        self.play(Write(pol), run_time=1.5)
        self.wait(4.2)

        takeaway = self.conclusion("Four energies pin the state down completely")
        self.play(FadeIn(takeaway), run_time=0.9)
        self.wait(4.0)

    # ---- drawing helpers ----------------------------------------------------

    @staticmethod
    def _analyzer(plane, angle, reach=2.25):
        """A polarizer's transmission axis drawn across the transverse plane."""
        d = np.array([np.cos(angle), np.sin(angle)])
        return Line(plane.c2p(*(-reach * d)), plane.c2p(*(reach * d)),
                    color=theme.ACCENT_5, stroke_width=4)

    @staticmethod
    def _panel(cx, cy, half):
        frame = Rectangle(width=2 * half, height=2 * half,
                          stroke_color=theme.MUTED, stroke_opacity=0.3,
                          stroke_width=2).move_to([cx, cy, 0])
        ax = Line([cx - half, cy, 0], [cx + half, cy, 0],
                  stroke_color=theme.MUTED, stroke_opacity=0.16, stroke_width=1.5)
        ay = Line([cx, cy - half, 0], [cx, cy + half, 0],
                  stroke_color=theme.MUTED, stroke_opacity=0.16, stroke_width=1.5)
        return VGroup(frame, ax, ay)

    @staticmethod
    def _panel_analyzer(cx, cy, half, angle):
        d = np.array([np.cos(angle), np.sin(angle), 0]) * half * 0.94
        return Line([cx, cy, 0] - d, [cx, cy, 0] + d,
                    color=theme.ACCENT_5, stroke_width=4)

    @staticmethod
    def _plate(cx, cy, half):
        """A quarter-wave plate badge, sitting clear below its panel.

        `cy` is the badge's own centre, not the panel's: deriving it from the
        panel centre put the box straddling the panel border and touching the
        state label underneath.
        """
        box = Rectangle(width=2 * half * 0.62, height=0.36,
                        stroke_color=theme.ACCENT_2, stroke_width=2.5,
                        fill_color=theme.ACCENT_2, fill_opacity=0.12)
        box.move_to([cx, cy, 0])
        lab = MathTex(r"\lambda/4", font_size=theme.MATH_LABEL_SIZE * 0.8,
                      color=theme.ACCENT_2).move_to(box.get_center())
        return VGroup(box, lab)

    @staticmethod
    def _cloud(cx, cy, J, s, n=320):
        """Unpolarized light as a scatter of transverse-field tips.

        Seeded through shared.optics so the cloud is the same every render and
        genuinely has covariance 0.5 Re(J): an isotropic J gives a round blob,
        which is the whole visual claim being made about unpolarized light.
        """
        pts = optics.sample_transverse_field(J, n)
        return VGroup(*[
            Dot([cx + s * x * np.sqrt(2), cy + s * y * np.sqrt(2), 0],
                radius=0.021, color=theme.MUTED, fill_opacity=0.6)
            for x, y in pts])

    @staticmethod
    def _trace(axes, J, element, tracker, color, width, dashed=False):
        """I(theta) drawn out to the analyzer's current angle.

        Recomputed from optics.transmitted_intensity every frame rather than
        from a closed form, so the curve cannot silently disagree with the
        readings quoted elsewhere in the scene.
        """
        def build():
            deg = np.degrees(tracker.get_value())
            if deg < 1.0:
                return VGroup()
            curve = axes.plot(
                lambda th: optics.transmitted_intensity(
                    J, np.radians(th), element),
                x_range=[0, min(deg, 360.0), 2.0],
                color=color, stroke_width=width)
            if not dashed:
                return curve
            # The two traces coincide exactly, which is the claim -- so one of
            # them has to be dashed or the pair is indistinguishable from a
            # single curve and the beat shows nothing. z_index pins the dashed
            # one on top; relying on add() order alone left it buried under the
            # solid trace and invisible for the whole beat.
            return DashedVMobject(curve, num_dashes=52).set_z_index(5)
        return always_redraw(build)
