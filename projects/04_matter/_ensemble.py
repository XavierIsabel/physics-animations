"""Polarization ensembles for Ep2 S10 and S11.

Both scenes turn on one distinction: every individual realization stays fully
polarized, and only the AVERAGE over them is soft. So the drawing has to be a
fan of sharp ellipses, never one blurry ellipse, and the numbers have to come
from the same ensemble the fan is drawn from.

The model is Episode 1's, reused deliberately so the two episodes cannot
disagree: each realization random-walks its Stokes direction, and because J is
linear in the Stokes vector the degree of polarization of the average is the
length of the mean direction, P = |<n>|. It therefore starts at exactly 1 by
construction rather than by tuning.
"""

from __future__ import annotations

import numpy as np

from shared import optics
from shared.em import ellipse_curve

SEED = 20260728

# S10 and S11 draw the same milk: the same number of scattering events, the
# same few realizations in the fan, the same large ensemble behind P.
N_EVENTS = 14
N_SHOWN = 7
SHOWN_SEED = 99
N_ENSEMBLE = 2400


def walk(n_paths, n_events, step=0.45, seed=SEED, start=(1.0, 0.0, 0.0)):
    """Unit Stokes directions after n_events random kicks each."""
    return walk_history(n_paths, n_events, step, seed, start)[-1]


def walk_history(n_paths, n_events, step=0.45, seed=SEED, start=(1.0, 0.0, 0.0)):
    """The SAME walk recorded at every step, not a fresh walk per step.

    S10 animates depolarization happening, so the fan has to spread
    continuously out of a single state. Calling walk() once per event count
    would reseed each time and the ellipses would jump around instead of
    drifting apart, which would look like a rendering fault and would also
    misrepresent what a scattering sequence does.
    """
    rng = np.random.default_rng(seed)
    d = np.tile(np.asarray(start, dtype=float), (n_paths, 1))
    out = [d.copy()]
    for _ in range(n_events):
        d = d + rng.normal(size=d.shape) * step
        d /= np.linalg.norm(d, axis=1, keepdims=True)
        out.append(d.copy())
    return out


def dop(directions):
    """P = |<n>|, the length of the mean Stokes direction."""
    return float(np.linalg.norm(np.asarray(directions).mean(axis=0)))


def coherence(direction):
    """Pure-state J for a unit Stokes direction, in this project's convention.

    J = 0.5 [[S0+S1, S2+iS3], [S2-iS3, S0-S1]] with S0 = 1, which is the exact
    reconstruction pinned by tests/test_stokes.py.
    """
    s1, s2, s3 = direction
    return 0.5 * np.array([[1 + s1, s2 + 1j * s3],
                           [s2 - 1j * s3, 1 - s1]], dtype=complex)


def ellipse(direction, centre, scale, colour, width, opacity=1.0):
    """The sharp ellipse of the pure state with this Stokes direction."""
    g = optics.polarization_ellipse(coherence(direction))
    return ellipse_curve(g["a"], g["b"], centre, scale, color=colour,
                         stroke_width=width, stroke_opacity=opacity)
