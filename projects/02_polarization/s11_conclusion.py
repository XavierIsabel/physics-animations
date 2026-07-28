"""S11 — What we learned: a montage that converges on the correlation.

Ten thumbnails, one per earlier scene, each replaying that scene's iconic
beat; then all ten collapse inward into the one object they were always
about: <E_i* E_j>.

The montage runs in PLAY order, because the narration opens by promising to
retrace the path. That ordering is load-bearing and it has already gone stale
once: when S7b and S4b were inserted, Episode 1 was reordered so the two
knobs (S6, S7) and the ellipse they make (S7b) run before measurement (S4,
S4b), and this list still ran S4 and S5 ahead of S6 and S7. A recap that
claims to retrace the path has to actually walk it.

Render with (from the repo root):

    uv run manim render projects/02_polarization/s11_conclusion.py S11Conclusion -pql
"""

from __future__ import annotations

import numpy as np
from manim import (
    Text, Tex, MathTex, VGroup, Circle, Ellipse, Rectangle, RoundedRectangle,
    Line, DashedLine, Arrow, Dot, ParametricFunction, FadeIn, FadeOut,
    Write, Create,
    Transform,
    always_redraw, ValueTracker, rate_functions,
    DEGREES, DOWN, RIGHT, UP, ORIGIN,
)

from shared.scenes import BaseScene
from shared import theme, optics


# A 4x2 grid, read left-to-right and top-to-bottom in scene order. A ring
# reads prettier but crowds: the diagonal cells sit close enough that each
# caption lands on top of its neighbour's icon.
#
# Columns come from the shared grid so the captions, which are fitted to the
# same columns, line up with the icons they belong to.
# Five columns, not four: ten thumbnails. Captions are two lines each so they
# still fit the narrower column -- at one line the shared fit factor came out
# at 0.77, under the composition auditor's 0.80 "shrunk to fit" threshold. With
# them broken it is 0.91, set by "Depolarization", which is a single unbreakable
# word and the house term (never "drift"), so it keeps its slight shrink.
N_COLS = 5
ROW_Y = [1.62, -1.28]
ICON_R = 0.62             # nominal icon half-size
# Captions clear the icon above them by this much. Two-line captions are twice
# as tall as the old one-line ones, and at the previous 0.95 the top row's
# caption reached into the bottom of its own icon.
LABEL_DROP = 1.10


def grid_pos(i):
    from shared.scenes import Typography
    x, _ = Typography.column(i % N_COLS, N_COLS)
    return np.array([x, ROW_Y[i // N_COLS], 0])


# --- The eight thumbnails. Each returns (group, beat) where `beat` is a list
# --- of animations (possibly empty) replaying that scene's iconic moment.

def icon_wave(c):
    """S1: the wave that blurs — too fast to watch."""
    ph = ValueTracker(0.0)
    curve = always_redraw(lambda: ParametricFunction(
        lambda s: c + np.array([s, 0.30 * np.sin(9 * s - ph.get_value()), 0]),
        t_range=[-ICON_R, ICON_R, 0.02], color=theme.ACCENT_1, stroke_width=3))
    return VGroup(curve), [(ph, 14 * np.pi, rate_functions.ease_in_sine)]


def icon_phasor(c):
    """S3: the field vector sweeping a definite circle."""
    ang = ValueTracker(0.0)
    ring = Circle(radius=0.52, color=theme.ACCENT_3, stroke_width=2.5).move_to(c)
    vec = always_redraw(lambda: Arrow(
        c, c + 0.52 * np.array([np.cos(ang.get_value()),
                                np.sin(ang.get_value()), 0]),
        buff=0, color=theme.HIGHLIGHT, stroke_width=4,
        max_tip_length_to_length_ratio=0.28))
    return VGroup(ring, vec), [(ang, 4 * np.pi, rate_functions.smooth)]


def icon_analyzer(c):
    """S4: mixing the components with a rotating analyzer direction u_theta.

    Replaces an earlier (a+b)^2 square icon: S4 no longer uses that square,
    and a montage that replays a beat the viewer never saw is worse than no
    montage. The x/y components stay put while u_theta sweeps across them --
    the projection that makes the cross term appear.
    """
    t = ValueTracker(12 * DEGREES)
    L = 0.62
    o = c - np.array([L / 2, L / 2, 0])       # centre the icon on its cell
    ax = Line(o, o + RIGHT * L, color=theme.ACCENT_1, stroke_width=4)
    ay = Line(o, o + UP * L, color=theme.ACCENT_2, stroke_width=4)
    u = always_redraw(lambda: Arrow(
        o, o + (L + 0.13) * np.array([np.cos(t.get_value()),
                                      np.sin(t.get_value()), 0]),
        buff=0, color=theme.ACCENT_5, stroke_width=5,
        max_tip_length_to_length_ratio=0.28))
    return VGroup(ax, ay, u), [(t, 78 * DEGREES, rate_functions.smooth)]


def icon_cloud(c):
    """S5: the ellipse drifting into a depolarized cloud."""
    rng = np.random.default_rng(optics.SEED)
    a, b = 0.58, 0.24
    cloud = VGroup()
    for k in range(14):
        o = float(rng.uniform(0, np.pi))
        cloud.add(ParametricFunction(
            lambda th, o=o: c + np.array([
                a * np.cos(th) * np.cos(o) - b * np.sin(th) * np.sin(o),
                a * np.cos(th) * np.sin(o) + b * np.sin(th) * np.cos(o), 0]),
            t_range=[0, 2 * np.pi, 0.08],
            color=theme.ACCENT_1, stroke_width=1.6, stroke_opacity=0.45))
    return cloud, []


def icon_ellipse(c):
    """S6: phase sets the shape — line to circle and back."""
    d = ValueTracker(0.0)
    ell = always_redraw(lambda: ParametricFunction(
        lambda th: c + np.array([0.55 * np.cos(th),
                                 0.55 * np.cos(th - d.get_value()), 0]),
        t_range=[0, 2 * np.pi, 0.04], color=theme.ACCENT_2, stroke_width=3))
    return VGroup(ell), [(d, np.pi / 2, rate_functions.smooth)]


def icon_line(c):
    """S7: amplitude sets the angle — the line rotates."""
    ang = ValueTracker(0.0)
    ln = always_redraw(lambda: Line(
        c - 0.58 * np.array([np.cos(ang.get_value()), np.sin(ang.get_value()), 0]),
        c + 0.58 * np.array([np.cos(ang.get_value()), np.sin(ang.get_value()), 0]),
        color=theme.ACCENT_4, stroke_width=4))
    return VGroup(ln), [(ang, 0.62 * np.pi, rate_functions.smooth)]


def icon_sphere(c):
    """S8: one point on the Poincare sphere (flat stand-in)."""
    ang = ValueTracker(-0.4)
    outline = Circle(radius=0.58, color=theme.MUTED,
                     stroke_width=2, stroke_opacity=0.6).move_to(c)
    equator = Ellipse(width=1.16, height=0.42, color=theme.MUTED,
                      stroke_width=1.5, stroke_opacity=0.4).move_to(c)
    pt = always_redraw(lambda: Dot(
        c + np.array([0.58 * np.cos(ang.get_value()),
                      0.58 * np.sin(ang.get_value()), 0]) * 0.92,
        radius=0.07, color=theme.ACCENT_5))
    return VGroup(outline, equator, pt), [(ang, 1.5, rate_functions.smooth)]


def icon_matrix(c):
    """The coherence matrix: diagonal are intensities, off-diagonal the correlations.

    Replaces an earlier "component, time, space" icon, which replayed the
    coherence material that has since moved to its own episode. A recap must
    only replay beats this episode actually showed.
    """
    tiles = VGroup()
    for k, (dx, dy) in enumerate([(-1, 1), (1, 1), (-1, -1), (1, -1)]):
        on_diag = k in (0, 3)
        tiles.add(Rectangle(width=0.42, height=0.42, stroke_width=0,
                            fill_color=theme.ACCENT_1 if on_diag else theme.HIGHLIGHT,
                            fill_opacity=0.75 if on_diag else 0.85)
                  .move_to(c + np.array([dx * 0.26, dy * 0.26, 0])))
    for side in (-1, 1):
        x = c[0] + side * 0.72
        tiles.add(Line(np.array([x, c[1] - 0.62, 0]), np.array([x, c[1] + 0.62, 0]),
                       color=theme.MUTED, stroke_width=2.5))
    return tiles, []


def icon_zoo(c):
    """S7b: the zoo collapses -- a figure-eight becomes an ellipse.

    Blends the two curves pointwise instead of sweeping the frequency ratio:
    at a non-integer ratio the curve does not close and scribbles over the
    thumbnail, which at this size reads as a rendering fault rather than as
    physics. Only y moves, since both curves share x = R cos t.
    """
    b = ValueTracker(0.0)
    R, d = 0.60, np.radians(50.0)

    def pt(t):
        k = b.get_value()
        y8 = -R * np.sin(2 * t)
        ye = R * np.cos(t + d)
        return c + np.array([R * np.cos(t), (1 - k) * y8 + k * ye, 0])

    curve = always_redraw(lambda: ParametricFunction(
        pt, t_range=[0, 2 * np.pi, 0.02], color=theme.ACCENT_1, stroke_width=3))
    return VGroup(curve), [(b, 1.0, rate_functions.smooth)]


def icon_stokes(c):
    """S4b: the two readings coincide, then the quarter-wave delay splits them.

    At amplitude zero the sinusoid *is* the dashed flat line, which is the
    obstruction the scene is built on; it then swings out, which is the fourth
    measurement arriving. One tracker replays the whole argument.
    """
    amp = ValueTracker(0.0)
    W, A = 0.64, 0.44
    flat = DashedLine(c + np.array([-W, 0, 0]), c + np.array([W, 0, 0]),
                      color=theme.FG, stroke_width=2.5, dash_length=0.07)
    wave = always_redraw(lambda: ParametricFunction(
        lambda x: c + np.array(
            [x, amp.get_value() * A * np.sin(np.pi * x / W), 0]),
        t_range=[-W, W, 0.01], color=theme.ACCENT_1, stroke_width=3))
    return VGroup(flat, wave), [(amp, 1.0, rate_functions.smooth)]


# In PLAY order. See the module docstring: this list going stale after a
# reorder is a real failure mode, not a hypothetical one.
ICONS = [
    (icon_wave,     "Too fast\nto watch"),      # S1
    (icon_phasor,   "Two phasors"),             # S3
    (icon_ellipse,  "Phase sets\nshape"),       # S6
    (icon_line,     "Amplitude\nsets angle"),   # S7
    (icon_zoo,      "Always an\nellipse"),      # S7b
    (icon_analyzer, "Project\nand read"),       # S4
    (icon_stokes,   "Four\nenergies"),          # S4b
    (icon_cloud,    "Depolarization"),          # S5
    (icon_sphere,   "One point,\none state"),   # S8
    (icon_matrix,   "One matrix: J"),
]


def next_episode_thumb():
    """A miniature of S5's journey through tissue, as the closing teaser.

    Deliberately quotes the scene the viewer has already watched -- same slab,
    same spreading ellipse trail, same falling P -- so the tease reads as "more
    of that" rather than as an unrelated card.
    """
    rng = np.random.default_rng(optics.SEED + 11)

    slab = Rectangle(width=4.6, height=0.8, stroke_width=0,
                     fill_color=theme.ACCENT_5, fill_opacity=0.16)
    scatterers = VGroup(*[
        Dot(np.array([rng.uniform(-2.2, 2.2), rng.uniform(-0.3, 0.3), 0]),
            radius=0.032, color=theme.MUTED, fill_opacity=0.6)
        for _ in range(24)])

    # The ellipse opens out and tilts with depth, exactly as it does in S5.
    trail = VGroup(*[
        Ellipse(width=0.5, height=0.5 * (1 - 0.15 * k),
                color=theme.ACCENT_1, stroke_width=2.2,
                stroke_opacity=0.9 - 0.09 * k)
        .rotate(0.55 * k).move_to(np.array([-2.0 + 0.8 * k, 1.0, 0]))
        for k in range(6)])

    # P falling away with depth.
    curve = ParametricFunction(
        lambda t: np.array([t, -0.66 - 0.52 * (1 - np.exp(-(t + 2.2) / 1.5)), 0]),
        t_range=[-2.2, 2.2, 0.05], color=theme.HIGHLIGHT, stroke_width=3)

    frame = RoundedRectangle(width=5.5, height=3.15, corner_radius=0.14,
                             stroke_color=theme.MUTED, stroke_width=2,
                             stroke_opacity=0.45)
    return VGroup(frame, slab, scatterers, trail, curve)


class S11Conclusion(BaseScene):
    def construct(self):
        title = self.pin_title("What Did We Learn?")
        self.play(FadeIn(title))

        # Build every caption first so they can be fitted to their columns at
        # one shared size, then revealed with their icons.
        labels = [self.caption(cap, size=theme.LABEL_SIZE) for _, cap in ICONS]
        self.fit_columns(labels, [(i % N_COLS, N_COLS) for i in range(len(ICONS))])
        for i, lab in enumerate(labels):
            lab.set_y(grid_pos(i)[1] - LABEL_DROP)

        built = []
        for i, (builder, caption) in enumerate(ICONS):
            c = grid_pos(i)
            group, beats = builder(c)
            lab = labels[i]
            self.play(FadeIn(group), FadeIn(lab), run_time=0.58)
            if beats:
                self.play(*[tr.animate(rate_func=rf).set_value(target)
                            for tr, target, rf in beats], run_time=2.07)
            else:
                self.wait(2.18)
            self.wait(0.48)
            built.append(VGroup(group, lab))

        self.wait(1.69)

        # --- It was one object all along --------------------------------------
        corr = MathTex(r"\langle E_i^{*}\,E_j\rangle", font_size=theme.MATH_DISPLAY_SIZE,
                       color=theme.FG)
        # always_redraw children would fight the converge animation; freeze them.
        for g in built:
            g.clear_updaters()
        self.play(
            *[FadeOut(g, target_position=ORIGIN, scale=0.15) for g in built],
            Write(corr), run_time=2.52,
        )
        self.wait(1.21)

        punch = self.conclusion("Polarization is a correlation you can measure")
        self.play(FadeIn(punch))
        self.wait(7.2)

        # --- Tease the next episode -------------------------------------------
        # Given its own beat rather than squeezed under the equation: a thumbnail
        # competing with the closing line would weaken both.
        # The teaser keeps the house structure: a Title Case title stays pinned
        # top (morphed from this scene's own), the takeaway stays pinned
        # bottom. An earlier cut faded the title out and floated a caption as a
        # pseudo-heading, which broke the rule every other scene follows.
        self.play(FadeOut(corr), FadeOut(punch), run_time=0.92)
        thumb = next_episode_thumb().move_to(DOWN * 0.3)
        tease = self.conclusion("What matter does to polarization")
        self.play(Transform(title, self.pin_title("Next Episode")), run_time=1.04)
        self.play(FadeIn(thumb), run_time=1.38)
        self.play(FadeIn(tease))
        self.wait(7.2)
