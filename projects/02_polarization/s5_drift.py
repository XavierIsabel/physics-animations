"""S5 — Follow one beam through tissue and watch it depolarize.

Everything hangs off a single axis: depth into the slab. The beam enters
fully polarized; a marker walks it through the scatterers; the polarization
ellipse riding above the marker deforms continuously as the state drifts,
dropping a faded snapshot behind it at intervals; and P(z) is plotted live
underneath. Depth links the cause (scattering), the effect (the wandering
ellipse) and the measure (P).

Physics of the model
--------------------
At a given depth the light is a mixture over many photon paths, so the honest
object is an *ensemble*: M independent realizations, all launched in the same
pure state, each random-walking its Stokes direction as it scatters. The
drawn ellipse is one representative realization; P(z) is the ensemble's degree
of polarization. Because J is linear in the Stokes vector, the DOP of the
average is just the length of the mean Stokes direction -- P(z) = |<n>| -- so
it starts at exactly 1 and decays as the directions spread over the sphere.

Two things worth knowing, both visible here:
  * The ensemble average P(z) is smooth. Propagation obeys a linear transfer
    equation, so nothing about it can make P jump.
  * A single realization is NOT smooth in general: microscopically each
    scattering event kicks the state discontinuously. Real discontinuities in
    P(z) come from interfaces and optical elements (a polarizer snaps P to 1),
    not from propagation. P is also not always monotonic -- Mie scattering's
    "polarization memory" lets circular outlive linear, and some media
    repolarize.

Drifting only the ellipse's *orientation* cannot depolarize at all: rotating an
ellipse never changes its handedness, so that average is pinned at
P = 2ab/(a^2+b^2). Walking the Stokes direction scrambles shape and handedness
too, which is why P here genuinely decays.

Render with (from the repo root):

    uv run manim render projects/02_polarization/s5_drift.py S5Drift -pql
"""

from __future__ import annotations

import numpy as np
from manim import (
    ParametricFunction, VMobject, VGroup, Rectangle, Line, Dot, Tex, MathTex,
    DecimalNumber, FadeIn, FadeOut, Create, always_redraw, ValueTracker,
    rate_functions, UP, DOWN, LEFT, RIGHT,
)

from shared.scenes import BaseScene
from shared import theme, optics


# --- Slab geometry -----------------------------------------------------------
X0, X1 = -5.4, 5.4          # entry / exit face
SLAB_H = 1.25               # slab thickness on screen
ELL_Y = 1.85                # where the travelling ellipse rides
ELL_R = 0.46                # its size
PY_LO, PY_HI = -2.80, -1.30  # P = 0 and P = 1 on the plot
N_STEPS = 300                # depth samples
N_REALIZATIONS = 1600        # photon paths in the ensemble
STEP_SIGMA = 0.095           # Stokes-direction step per depth sample
N_SNAPSHOTS = 8              # faded ellipses left along the path


def j_from_stokes(n):
    """Coherence matrix of the pure state with unit Stokes direction n."""
    s1, s2, s3 = n
    return 0.5 * np.array([[1 + s1, s2 + 1j * s3],
                           [s2 - 1j * s3, 1 - s1]], dtype=complex)


def simulate():
    """Return (path of realization 0, P(z)) sampled over depth.

    P(z) = |<n>| is exactly the ensemble degree of polarization: J is linear
    in the Stokes vector, so averaging J and averaging n are the same average.
    """
    rng = np.random.default_rng(optics.SEED)
    n = np.tile(np.array([0.62, 0.45, 0.64]), (N_REALIZATIONS, 1))
    n /= np.linalg.norm(n, axis=1, keepdims=True)

    path = [n[0].copy()]
    pol = [float(np.linalg.norm(n.mean(axis=0)))]
    for _ in range(N_STEPS):
        n = n + STEP_SIGMA * rng.normal(size=n.shape)
        n /= np.linalg.norm(n, axis=1, keepdims=True)
        path.append(n[0].copy())
        pol.append(float(np.linalg.norm(n.mean(axis=0))))
    return np.array(path), np.array(pol)


class S5Drift(BaseScene):
    def construct(self):
        title = self.pin_title("follow one beam into tissue: the state drifts")
        self.play(FadeIn(title))

        path, pol = simulate()
        z = ValueTracker(0.0)                 # normalized depth, 0 -> 1

        def sample(arr):
            """Interpolate `arr` at the current depth so motion is continuous."""
            u = float(np.clip(z.get_value(), 0.0, 1.0)) * N_STEPS
            i = int(np.floor(u))
            if i >= N_STEPS:
                return arr[-1]
            f = u - i
            return arr[i] * (1 - f) + arr[i + 1] * f

        def x_of_z():
            return X0 + z.get_value() * (X1 - X0)

        # --- The slab ---------------------------------------------------------
        slab = Rectangle(width=X1 - X0, height=SLAB_H, stroke_width=0,
                         fill_color=theme.ACCENT_5, fill_opacity=0.10)
        slab.move_to(np.array([(X0 + X1) / 2, 0, 0]))
        rng = np.random.default_rng(optics.SEED + 3)
        scatterers = VGroup(*[
            Dot(np.array([rng.uniform(X0 + 0.2, X1 - 0.2),
                          rng.uniform(-SLAB_H / 2 + 0.12, SLAB_H / 2 - 0.12), 0]),
                radius=0.045, color=theme.MUTED, fill_opacity=0.55)
            for _ in range(46)])
        slab_lab = Tex(r"tissue --- scattering, rough surfaces, birefringent grains",
                       font_size=25, color=theme.MUTED).move_to(
            np.array([0, -SLAB_H / 2 - 0.35, 0]))
        self.play(FadeIn(slab), FadeIn(scatterers), FadeIn(slab_lab), run_time=1.0)

        # --- The P(z) plot underneath ------------------------------------------
        p_axis_y = Line(np.array([X0, PY_LO, 0]), np.array([X0, PY_HI, 0]),
                        color=theme.MUTED, stroke_width=2)
        p_axis_x = Line(np.array([X0, PY_LO, 0]), np.array([X1, PY_LO, 0]),
                        color=theme.MUTED, stroke_width=2)
        p_lab = MathTex("P", font_size=32, color=theme.FG).next_to(
            p_axis_y, LEFT, buff=0.2)
        one = MathTex("1", font_size=26, color=theme.MUTED).move_to(
            np.array([X0 - 0.28, PY_HI, 0]))
        zero = MathTex("0", font_size=26, color=theme.MUTED).move_to(
            np.array([X0 - 0.28, PY_LO, 0]))
        depth_lab = Tex(r"depth into the tissue $\rightarrow$", font_size=25,
                        color=theme.MUTED).move_to(np.array([0, PY_LO - 0.36, 0]))
        self.play(Create(p_axis_y), Create(p_axis_x), FadeIn(p_lab),
                  FadeIn(one), FadeIn(zero), FadeIn(depth_lab), run_time=0.9)

        def p_point(i):
            return np.array([X0 + (i / N_STEPS) * (X1 - X0),
                             PY_LO + pol[i] * (PY_HI - PY_LO), 0])

        def p_curve():
            upto = int(np.clip(z.get_value(), 0, 1) * N_STEPS)
            pts = [p_point(i) for i in range(max(upto, 1) + 1)]
            if len(pts) < 2:
                pts = [p_point(0), p_point(0) + RIGHT * 1e-3]
            c = VMobject(color=theme.HIGHLIGHT, stroke_width=4)
            c.set_points_as_corners(pts)
            return c

        curve = always_redraw(p_curve)

        # --- The travelling beam and its ellipse -------------------------------
        def ellipse_at(n, x, color, width, opacity):
            e = optics.polarization_ellipse(j_from_stokes(n))
            a, b = e["a"], e["b"]
            # Scale every ellipse to the same semi-major axis, so what varies
            # down the trail is shape and tilt -- the polarization -- and not
            # apparent brightness. (a and b are Re v / Im v, which are not the
            # semi-axes in general, so normalize by semi_major explicitly.)
            s = ELL_R / max(e["semi_major"], 1e-6)
            return ParametricFunction(
                lambda th: np.array([x, ELL_Y, 0]) + np.array([
                    (a[0] * np.cos(th) + b[0] * np.sin(th)) * s,
                    (a[1] * np.cos(th) + b[1] * np.sin(th)) * s, 0]),
                t_range=[0, 2 * np.pi, 0.06], color=color,
                stroke_width=width, stroke_opacity=opacity)

        marker = always_redraw(lambda: Dot(np.array([x_of_z(), 0, 0]),
                                           radius=0.11, color=theme.HIGHLIGHT))
        stem = always_redraw(lambda: Line(
            np.array([x_of_z(), SLAB_H / 2, 0]),
            np.array([x_of_z(), ELL_Y - ELL_R - 0.12, 0]),
            color=theme.MUTED, stroke_width=1.2, stroke_opacity=0.35))
        live_ell = always_redraw(lambda: ellipse_at(
            sample(path), x_of_z(), theme.HIGHLIGHT, 4, 1.0))
        # The live readout is parked in the free band above the ellipse trail:
        # following the marker would drag it across the slab caption, and the
        # curve below already shows where P is.
        p_live_lab = MathTex(r"P =", font_size=38, color=theme.HIGHLIGHT).move_to(
            np.array([4.05, 2.78, 0]))
        p_num = DecimalNumber(pol[0], num_decimal_places=2, font_size=38,
                              color=theme.HIGHLIGHT)
        p_num.add_updater(lambda m: m.set_value(float(sample(pol)))
                          .next_to(p_live_lab, RIGHT, buff=0.18))

        enter = Tex(r"fully polarized light enters ($P=1$)",
                    font_size=30, color=theme.POSITIVE).to_edge(DOWN, buff=0.25)
        self.play(FadeIn(marker), FadeIn(stem), FadeIn(live_ell),
                  FadeIn(p_live_lab), FadeIn(p_num), FadeIn(enter), run_time=1.0)
        self.add(curve)
        self.wait(1.4)

        # --- Walk it through, leaving faded snapshots behind --------------------
        self.play(FadeOut(enter), run_time=0.4)
        drifting = Tex(r"each scattering event nudges the state --- the ellipse wanders",
                       font_size=30, color=theme.NEGATIVE).to_edge(DOWN, buff=0.25)
        self.play(FadeIn(drifting), run_time=0.5)

        trail = VGroup()
        self.add(trail)
        for k in range(N_SNAPSHOTS):
            target = (k + 1) / N_SNAPSHOTS
            self.play(z.animate.set_value(target), run_time=1.6,
                      rate_func=rate_functions.linear)
            # Leave the current state behind as a faded ghost at this depth.
            trail.add(ellipse_at(sample(path), x_of_z(), theme.ACCENT_1, 2, 0.3))
            self.add(trail)

        self.wait(1.0)

        # --- What survives -------------------------------------------------------
        self.play(FadeOut(drifting), run_time=0.4)
        # Same free band as the readout -- the trail now spans the full width
        # at the ellipse row, so there is no room left beside it.
        jtext = MathTex(r"J = \langle \mathbf{E}\,\mathbf{E}^{\dagger}\rangle",
                        font_size=40, color=theme.FG).move_to(
            np.array([-4.3, 2.78, 0]))
        ptext = Tex(r"no single ellipse describes it any more --- "
                    r"$J$ averages the drift, $P$ measures it",
                    font_size=30, color=theme.HIGHLIGHT).to_edge(DOWN, buff=0.25)
        self.play(FadeIn(jtext), FadeIn(ptext))
        self.wait(3.0)
