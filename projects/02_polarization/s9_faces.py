"""S9 — Three faces of one correlation.

Fresnel-Arago cold open (parallel -> fringes, perpendicular -> none) shows that
polarization secretly controls interference. Then one master correlation
<E_i*(r1,t) E_j(r2,t+tau)> with three knobs, each driving a live mini-animation
instead of a text box:

  * component (i, j)  -> the polarization ellipse morphs
  * delay (tau)       -> two wavetrains slide apart, fringes wash out
  * position (r1, r2) -> two slits separate, fringe visibility drops

Same correlation, three phenomena.

Render with (from the repo root):

    uv run manim render projects/02_polarization/s9_faces.py S9Faces -pql
"""

from __future__ import annotations

import numpy as np
from manim import (
    Create, FadeIn, FadeOut, Text, Tex, MathTex, Transform, VGroup,
    Rectangle, ParametricFunction, Dot, DoubleArrow, Line,
    always_redraw, ValueTracker, rate_functions,
    UP, DOWN, LEFT, RIGHT,
)

from shared.scenes import BaseScene
from shared.em import TwoBeamInterference
from shared import theme


# --- Small drawing helpers shared by the three panels ------------------------

def fringe_strip(center, visibility, color, width=3.0, height=0.75, k=7.0, n=44):
    """A horizontal fringe pattern whose contrast is `visibility` in [0, 1]."""
    bars = VGroup()
    dx = width / n
    v = float(np.clip(visibility, 0.0, 1.0))
    for i in range(n):
        x = -width / 2 + (i + 0.5) * dx
        I = 0.5 * (1 + v * np.cos(k * x))
        bars.add(Rectangle(width=dx * 1.05, height=height, stroke_width=0,
                           fill_color=color, fill_opacity=I)
                 .move_to(center + RIGHT * x))
    return bars


def wave_packet(center, shift, color, half=1.9, env=0.5, amp=0.34, kk=11.0):
    """A finite wavetrain (gaussian-enveloped sine) centred at `shift`."""
    return ParametricFunction(
        lambda s: center + RIGHT * s + UP * (
            amp * np.exp(-((s - shift) / env) ** 2) * np.sin(kk * (s - shift))),
        t_range=[-half, half, 0.02], color=color, stroke_width=3)


class S9Faces(BaseScene):
    def construct(self):
        # --- Fresnel-Arago cold open: polarization controls interference ------
        title = self.pin_title("a clue: polarization controls interference")
        tbi = TwoBeamInterference(angle1=0.0, angle2=0.0)
        self.play(FadeIn(title), FadeIn(tbi))
        obs = Text("parallel → fringes", font=theme.FONT, font_size=theme.BODY_SIZE,
                   color=theme.POSITIVE).to_edge(DOWN)
        self.play(FadeIn(obs))
        self.wait(1.4)

        # Transform into the orthogonal-polarization state so the visibility
        # drop from cos^2(0)=1 to cos^2(pi/2)=0 reads as a smooth wash-out of
        # fringe contrast rather than an instant cut (set_angles() mutates in
        # place via .become(), which cannot interpolate).
        orthogonal = TwoBeamInterference(angle1=0.0, angle2=np.pi / 2)
        obs2 = Text("perpendicular → no fringes", font=theme.FONT,
                    font_size=theme.BODY_SIZE, color=theme.NEGATIVE).to_edge(DOWN)
        self.play(
            Transform(tbi.fringes, orthogonal.fringes),
            Transform(tbi.arrows, orthogonal.arrows),
            FadeOut(obs), FadeIn(obs2),
            run_time=1.8,
        )
        self.wait(1.4)
        self.play(FadeOut(tbi), FadeOut(obs2))

        # --- The master correlation, with three knobs to turn -----------------
        title2 = self.pin_title("interference is a correlation too — and so is polarization")
        master = MathTex(
            r"\big\langle\, E_i^{*}(\mathbf{r}_1,\,t)\;E_j(\mathbf{r}_2,\,t+\tau)\,\big\rangle",
            font_size=46, color=theme.FG,
        ).move_to(UP * 2.15)
        # Knob tokens, grouped by which face of coherence each one controls.
        # Indexed into the flattened glyph list rather than via a multi-part
        # MathTex: TeX emits a superscript before its subscript, so the "*" and
        # "i" of E_i^* land in the opposite order from the source string and a
        # part-wise split silently colours the wrong glyph.
        g = master[0]
        comp_knobs = VGroup(g[3], g[11])           # i, j
        space_knobs = VGroup(g[6], g[14])          # the 1 and 2 of r1, r2
        time_knobs = VGroup(g[18])                 # tau

        self.play(FadeOut(title), FadeIn(title2))
        self.play(FadeIn(master))
        self.wait(1.5)

        cx = [-4.7, 0.0, 4.7]          # panel centres
        py = 0.15                      # panel vertical centre

        # === Panel 1: turn the component knob -> polarization =================
        self.play(comp_knobs.animate.set_color(theme.ACCENT_1), run_time=0.6)

        delta = ValueTracker(0.0)
        p1 = np.array([cx[0], py, 0])
        frame1 = Rectangle(width=2.5, height=2.5, stroke_color=theme.MUTED,
                           stroke_width=1.5, stroke_opacity=0.35).move_to(p1)
        ellipse = always_redraw(lambda: ParametricFunction(
            lambda th: p1 + np.array([1.02 * np.cos(th),
                                      1.02 * np.cos(th - delta.get_value()), 0]),
            t_range=[0, 2 * np.pi, 0.03], color=theme.ACCENT_1, stroke_width=4))
        lab1 = Text("polarization", font=theme.FONT, font_size=26,
                    color=theme.ACCENT_1).move_to(p1 + DOWN * 1.85)

        self.play(Create(frame1), run_time=0.5)
        self.add(ellipse)
        self.play(FadeIn(lab1), run_time=0.4)
        self.wait(0.6)
        self.play(delta.animate.set_value(np.pi), run_time=4.5,
                  rate_func=rate_functions.smooth)
        # Settle on the circle rather than resting on the degenerate line.
        self.play(delta.animate.set_value(np.pi / 2), run_time=1.2,
                  rate_func=rate_functions.smooth)
        self.wait(0.9)

        # === Panel 2: turn the delay knob -> temporal coherence ===============
        self.play(time_knobs.animate.set_color(theme.ACCENT_2), run_time=0.6)

        tau = ValueTracker(0.0)
        p2 = np.array([cx[1], py, 0])
        train_a = wave_packet(p2 + UP * 1.15, 0.0, theme.MUTED)
        train_b = always_redraw(lambda: wave_packet(
            p2 + UP * 0.55, tau.get_value(), theme.ACCENT_2))
        # Two finite wavetrains overlap less and less as the delay grows.
        strip2 = always_redraw(lambda: fringe_strip(
            p2 + DOWN * 0.75, np.exp(-(tau.get_value() / 0.75) ** 2), theme.ACCENT_2))
        lab2 = Text("temporal coherence", font=theme.FONT, font_size=26,
                    color=theme.ACCENT_2).move_to(p2 + DOWN * 1.85)

        self.play(Create(train_a), run_time=0.5)
        self.add(train_b, strip2)
        self.play(FadeIn(lab2), run_time=0.4)
        self.wait(0.6)
        self.play(tau.animate.set_value(1.35), run_time=4.5,
                  rate_func=rate_functions.smooth)
        self.wait(0.9)

        # === Panel 3: turn the position knob -> spatial coherence ==============
        self.play(space_knobs.animate.set_color(theme.ACCENT_3), run_time=0.6)

        sep = ValueTracker(0.12)
        p3 = np.array([cx[2], py, 0])
        screen = Line(p3 + UP * 2.05, p3 + UP * 0.25,
                      color=theme.MUTED, stroke_width=2, stroke_opacity=0.35)
        slits = always_redraw(lambda: VGroup(
            Dot(p3 + UP * (1.15 + sep.get_value()), radius=0.075, color=theme.ACCENT_3),
            Dot(p3 + UP * (1.15 - sep.get_value()), radius=0.075, color=theme.ACCENT_3)))
        gap = always_redraw(lambda: DoubleArrow(
            p3 + UP * (1.15 - sep.get_value()) + RIGHT * 0.5,
            p3 + UP * (1.15 + sep.get_value()) + RIGHT * 0.5,
            buff=0, color=theme.MUTED, stroke_width=2, stroke_opacity=0.5,
            max_tip_length_to_length_ratio=0.12))
        # Van Cittert-Zernike: visibility falls off as the two points separate.
        strip3 = always_redraw(lambda: fringe_strip(
            p3 + DOWN * 0.75, abs(np.sinc(2.0 * sep.get_value())), theme.ACCENT_3))
        lab3 = Text("spatial coherence", font=theme.FONT, font_size=26,
                    color=theme.ACCENT_3).move_to(p3 + DOWN * 1.85)

        self.play(Create(screen), run_time=0.4)
        self.add(slits, gap, strip3)
        self.play(FadeIn(lab3), run_time=0.4)
        self.wait(0.6)
        self.play(sep.animate.set_value(0.85), run_time=4.5,
                  rate_func=rate_functions.smooth)
        self.wait(0.9)

        # --- One object, three faces ------------------------------------------
        punch = Tex(r"three phenomena --- \emph{one} correlation",
                    font_size=36, color=theme.HIGHLIGHT).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(punch),
                  comp_knobs.animate.set_color(theme.ACCENT_1),
                  time_knobs.animate.set_color(theme.ACCENT_2),
                  space_knobs.animate.set_color(theme.ACCENT_3))
        self.wait(3.5)
