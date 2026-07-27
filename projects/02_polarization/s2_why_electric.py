"""S2 — Both E and B have a polarization. Why do we track E?

The wave carries two fields, each with its own polarization, so the choice
needs a reason. Here it is, shown rather than asserted: put a molecule in the
beam and watch what the fields do to it. The electric force qE drives the
electron cloud hard along E. The magnetic force q v x B pushes along the
propagation direction instead -- smaller by ~v/c, and at twice the frequency,
since v ~ cos(wt) and B ~ sin(wt) so their product goes as sin(2wt). That
second push is the radiation-pressure term, and next to qE it is a twitch.

Matter responds to E; E is what an optical measurement gets at. (The magnetic
response is not worthless -- in magneto-optics it carries real information --
it is just far harder to get at, which is why the whole subject is built on E.)

The scene uses a hand-rolled isometric projection rather than a ThreeDScene:
we need E and B unambiguously perpendicular AND both labels flat-on and
readable, which a camera pose fights.

Render with (from the repo root):

    uv run manim render projects/02_polarization/s2_why_electric.py S2WhyElectric -pql
"""

from __future__ import annotations

import numpy as np
from manim import (
    Dot, Circle, Line, Arrow, DashedLine, Tex, MathTex, VGroup,
    Create, FadeIn, FadeOut, Indicate, always_redraw, ValueTracker,
    rate_functions,
    UP, DOWN, LEFT, RIGHT,
)

from shared.scenes import BaseScene
from shared import theme


# --- Isometric basis: how the three physical axes land on the screen ---------
K_HAT = np.array([1.0, 0.0, 0])                     # propagation, to the right
E_HAT = np.array([0.0, 1.0, 0])                     # E, up the screen
B_HAT = np.array([-0.46, -0.34, 0])                 # B, back into the page

FIELD_AT = np.array([-3.5, -0.15, 0])               # where E and B are drawn
MOL_AT = np.array([1.7, -0.15, 0])                  # where the molecule sits
E_AMP, B_AMP = 1.7, 1.35


def arrow(start, end, color, width, tip=0.3):
    """Arrow that tolerates the zero-crossings of a sinusoid.

    Every arrow here is driven by sin(wt) and collapses to zero length twice a
    cycle; a zero-length Arrow has no direction to point and renders as a
    stray blob, so draw nothing at all through the crossing.
    """
    if float(np.linalg.norm(np.asarray(end) - np.asarray(start))) < 0.04:
        return VGroup()
    return Arrow(start, end, buff=0, color=color, stroke_width=width,
                 max_tip_length_to_length_ratio=tip)


class S2WhyElectric(BaseScene):
    def construct(self):
        title = self.pin_title("Both E and B Have a Polarization, So Why Track E?")
        self.play(FadeIn(title))

        ph = ValueTracker(0.0)

        # One rate for every oscillation in this scene, with the phase target
        # DERIVED from the run time so the two can never drift apart. They did:
        # a pacing pass stretched the run times to fill the scene and left the
        # targets alone, which quietly halved the wave's speed and made it look
        # sluggish. Passing seconds once fixes that by construction.
        OMEGA = 2.6                       # radians per second on screen

        def oscillate(seconds, *extra, rate=rate_functions.linear):
            self.play(ph.animate.set_value(ph.get_value() + OMEGA * seconds),
                      *extra, run_time=seconds, rate_func=rate)

        def e_val():
            return np.sin(ph.get_value())

        def b_val():
            # In a plane wave B oscillates in step with E.
            return np.sin(ph.get_value())

        # --- The propagation axis --------------------------------------------
        axis = Line(FIELD_AT - K_HAT * 2.3, MOL_AT + K_HAT * 3.4,
                    color=theme.MUTED, stroke_width=1.5, stroke_opacity=0.4)
        k_arrow = Arrow(MOL_AT + K_HAT * 2.7, MOL_AT + K_HAT * 3.6,
                        buff=0, color=theme.MUTED, stroke_width=3,
                        max_tip_length_to_length_ratio=0.4)
        k_lab = MathTex(r"\hat{\mathbf{k}}", font_size=theme.MATH_LABEL_SIZE,
                        color=theme.MUTED).next_to(k_arrow, DOWN, buff=0.15)
        self.play(Create(axis), Create(k_arrow), FadeIn(k_lab), run_time=2.32)

        # --- E and B, drawn perpendicular and both labelled -------------------
        # Labels sit at fixed points, not on the arrow tips: the tips sweep
        # through the origin twice a cycle and a tip-tracking label would pile
        # onto the axis every time it did.
        e_arrow = always_redraw(lambda: arrow(
            FIELD_AT, FIELD_AT + E_HAT * (E_AMP * e_val()),
            theme.ACCENT_1, 6, 0.28))
        b_arrow = always_redraw(lambda: arrow(
            FIELD_AT, FIELD_AT + B_HAT * (B_AMP * b_val()),
            theme.ACCENT_3, 5, 0.3))
        # Faint guides along each field's axis, so a label parked at one end
        # reads as "this direction" rather than as the arrow's current sign.
        e_axis = DashedLine(FIELD_AT - E_HAT * E_AMP, FIELD_AT + E_HAT * E_AMP,
                            color=theme.ACCENT_1, stroke_width=1.2,
                            stroke_opacity=0.25, dash_length=0.09)
        b_axis = DashedLine(FIELD_AT - B_HAT * B_AMP, FIELD_AT + B_HAT * B_AMP,
                            color=theme.ACCENT_3, stroke_width=1.2,
                            stroke_opacity=0.25, dash_length=0.09)
        e_lab = MathTex(r"\mathbf{E}", font_size=theme.MATH_SIZE, color=theme.ACCENT_1).move_to(
            FIELD_AT + E_HAT * (E_AMP + 0.45))
        b_lab = MathTex(r"\mathbf{B}", font_size=theme.MATH_SIZE, color=theme.ACCENT_3).move_to(
            FIELD_AT + B_HAT * (B_AMP + 0.4))

        self.play(Create(e_axis), Create(b_axis), run_time=1.54)
        self.add(e_arrow, b_arrow)
        self.play(FadeIn(e_arrow), FadeIn(b_arrow),
                  FadeIn(e_lab), FadeIn(b_lab), run_time=2.32)
        oscillate(6.16, rate=rate_functions.smooth)
        self.wait(3.3)

        # --- Drop a molecule into the beam ------------------------------------
        def cloud_offset():
            """Electron-cloud displacement: a big push along E, a twitch along k.

            The magnetic force q v x B lies along k (radiation pressure) and,
            because v ~ cos(wt) while B ~ sin(wt), oscillates at 2w -- not at w
            like the electric one. It is down by ~v/c for bound charges.
            """
            big = 0.52 * np.sin(ph.get_value())
            tiny = 0.055 * np.sin(2 * ph.get_value())
            return E_HAT * big + K_HAT * tiny

        # A faint track showing the line the cloud is driven along.
        track = DashedLine(MOL_AT + E_HAT * 1.5, MOL_AT - E_HAT * 1.5,
                           color=theme.MUTED, stroke_width=1.5,
                           stroke_opacity=0.3, dash_length=0.08)
        nucleus = Dot(MOL_AT, radius=0.16, color=theme.NEGATIVE)
        nuc_lab = MathTex("+", font_size=32, color=theme.BG).move_to(MOL_AT)
        electron = always_redraw(lambda: Circle(
            radius=0.7, stroke_color=theme.ACCENT_1, stroke_width=2.5,
            fill_color=theme.ACCENT_1, fill_opacity=0.18).move_to(
            MOL_AT + cloud_offset()))
        # Sign the cloud the same way as the nucleus -- a filled disc carrying
        # the sign -- so it reads as a charge. A bare minus glyph on the cloud
        # just looks like a stray line. Offset left so it never sits on the
        # nucleus's "+": the cloud slides vertically, the nucleus does not.
        def e_badge():
            return MOL_AT + cloud_offset() + LEFT * 0.42

        e_dot = always_redraw(lambda: Dot(e_badge(), radius=0.15,
                                          color=theme.ACCENT_1))
        e_sign = always_redraw(lambda: MathTex(
            "-", font_size=theme.MATH_SIZE, color=theme.BG).move_to(e_badge()))
        mol_lab = self.caption("Molecule").move_to(MOL_AT + DOWN * 2.35)

        self.play(Create(track), FadeIn(electron), FadeIn(e_dot), FadeIn(e_sign),
                  FadeIn(nucleus), FadeIn(nuc_lab), FadeIn(mol_lab), run_time=2.56)

        # --- The two forces on that cloud --------------------------------------
        fe = always_redraw(lambda: arrow(
            MOL_AT + cloud_offset(),
            MOL_AT + cloud_offset() + E_HAT * (1.0 * np.sin(ph.get_value())),
            theme.ACCENT_1, 7, 0.3))
        fb = always_redraw(lambda: arrow(
            MOL_AT + cloud_offset(),
            MOL_AT + cloud_offset() + K_HAT * (0.22 * np.sin(2 * ph.get_value())),
            theme.ACCENT_3, 4, 0.45))
        fe_lab = MathTex(r"q\mathbf{E}", font_size=theme.MATH_SIZE,
                         color=theme.ACCENT_1).move_to(MOL_AT + np.array([-0.95, 1.35, 0]))
        fb_lab = MathTex(r"q\,\mathbf{v}\times\mathbf{B}\;\sim\;\tfrac{v}{c}",
                         font_size=theme.MATH_LABEL_SIZE, color=theme.ACCENT_3).move_to(
            MOL_AT + np.array([1.95, 0.62, 0]))

        self.add(fe, fb)
        self.play(FadeIn(fe), FadeIn(fe_lab), run_time=1.79)
        self.play(FadeIn(fb), FadeIn(fb_lab), run_time=1.79)
        # Broken into beats rather than one unbroken stretch of oscillation:
        # each force gets a moment where its label is picked out while the wave
        # keeps running underneath.
        oscillate(5.0)
        oscillate(1.6, Indicate(fe_lab, color=theme.ACCENT_1))
        oscillate(4.0)
        oscillate(1.6, Indicate(fb_lab, color=theme.ACCENT_3))

        # --- The conclusion ----------------------------------------------------
        # The measurement-access argument is deliberately NOT on screen -- it
        # belongs in the narration (see SCRIPT.md), where it can be stated
        # honestly, i.e. that B is valuable but harder to get at.
        punch = self.conclusion("Matter is driven more strongly by E")
        self.play(FadeIn(punch))
        oscillate(13.5)
        self.wait(5.3)
