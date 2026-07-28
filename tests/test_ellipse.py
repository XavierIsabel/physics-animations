"""Pins the physics S7b draws: the field always traces an ellipse.

These exist because the scene makes three claims that are easy to get subtly
wrong and impossible to spot in a render:

  1. same frequency => ellipse, always (never a figure-eight);
  2. the azimuth and ellipticity drawn on screen are the standard ones;
  3. +delta and -delta are the SAME ellipse traced in opposite senses, with
     the sense tied to the sign of S3 under this project's e^{+i omega t}
     convention.

Claim 3 is the one worth pinning hardest: the whole point of the beat is that
the two panels differ only in direction, and a sign slip there would make the
scene assert something the picture contradicts.
"""

from __future__ import annotations

import numpy as np
import pytest

from shared import optics

AMPS = [(1.0, 1.0), (2.0, 1.0), (1.7, 0.6), (0.3, 2.2)]
DELTAS = np.linspace(0.05, np.pi - 0.05, 9)


def _jones(ax, ay, d):
    return np.array([ax, ay * np.exp(1j * d)], dtype=complex)


def _real_field(ax, ay, d, t):
    """The real field under e^{+i omega t}: Re[v e^{+i omega t}]."""
    return np.array([ax * np.cos(t), ay * np.cos(t + d)])


@pytest.mark.parametrize("ax,ay", AMPS)
@pytest.mark.parametrize("d", DELTAS)
def test_curve_is_always_an_ellipse(ax, ay, d):
    """Discriminant of the eliminated conic is negative => ellipse.

    Ex = ax cos(t), Ey = ay cos(t + d) satisfies
        (x/ax)^2 + (y/ay)^2 - 2 (x/ax)(y/ay) cos d = sin^2 d
    and B^2 - 4AC = 4 (cos^2 d - 1) / (ax ay)^2 < 0 for d not 0 or pi.
    """
    A, C = 1.0 / ax**2, 1.0 / ay**2
    B = -2.0 * np.cos(d) / (ax * ay)
    assert B * B - 4 * A * C < 0

    t = np.linspace(0, 2 * np.pi, 2001)
    x, y = _real_field(ax, ay, d, t)
    residual = np.abs(A * x * x + B * x * y + C * y * y - np.sin(d) ** 2).max()
    assert residual < 1e-12


@pytest.mark.parametrize("d", [0.0, np.pi])
def test_in_phase_and_antiphase_degenerate_to_a_line(d):
    """The only degenerate case, and the one S7 already showed."""
    geom = optics.polarization_ellipse(optics.jones_to_coherence(_jones(2.0, 1.0, d)))
    assert geom["semi_minor"] == pytest.approx(0.0, abs=1e-9)


@pytest.mark.parametrize("ax,ay", AMPS)
@pytest.mark.parametrize("d", DELTAS)
def test_azimuth_and_ellipticity_match_the_standard_formulas(ax, ay, d):
    geom = optics.polarization_ellipse(optics.jones_to_coherence(_jones(ax, ay, d)))
    if geom["semi_major"] == pytest.approx(geom["semi_minor"], rel=1e-9):
        pytest.skip("circular: the azimuth of a circle is genuinely undefined")

    psi = 0.5 * np.arctan2(2 * ax * ay * np.cos(d), ax**2 - ay**2)
    # Axis, not ray: compare modulo pi.
    delta_psi = (geom["tilt"] - psi + np.pi / 2) % np.pi - np.pi / 2
    assert delta_psi == pytest.approx(0.0, abs=1e-9)

    chi = 0.5 * np.arcsin(2 * ax * ay * np.sin(d) / (ax**2 + ay**2))
    drawn = np.arctan2(geom["semi_minor"], geom["semi_major"])
    assert drawn == pytest.approx(abs(chi), abs=1e-9)


@pytest.mark.parametrize("ax,ay", AMPS)
@pytest.mark.parametrize("d", DELTAS)
def test_opposite_delta_is_the_same_ellipse(ax, ay, d):
    """S7b's two panels must be geometrically identical.

    point(t, -d) == point(-t, +d), so the two parametrizations sweep one point
    set. This is what licenses drawing them as "the same ellipse".
    """
    t = np.linspace(0, 2 * np.pi, 501)
    plus = _real_field(ax, ay, d, t)
    minus = _real_field(ax, ay, -d, -t)
    assert np.abs(plus - minus).max() < 1e-12

    g_plus = optics.polarization_ellipse(optics.jones_to_coherence(_jones(ax, ay, d)))
    g_minus = optics.polarization_ellipse(optics.jones_to_coherence(_jones(ax, ay, -d)))
    assert g_plus["semi_major"] == pytest.approx(g_minus["semi_major"])
    assert g_plus["semi_minor"] == pytest.approx(g_minus["semi_minor"])
    dpsi = (g_plus["tilt"] - g_minus["tilt"] + np.pi / 2) % np.pi - np.pi / 2
    assert dpsi == pytest.approx(0.0, abs=1e-9)


@pytest.mark.parametrize("ax,ay", AMPS)
@pytest.mark.parametrize("d", DELTAS)
def test_sense_of_rotation_tracks_the_sign_of_S3(ax, ay, d):
    """Clockwise on screen (x right, y up) <=> S3 < 0, under e^{+i omega t}.

    The scene draws the arrow from the same increasing-t parametrization the
    dot rides, so if this pairing were to flip, the amber arrow and the fourth
    Stokes parameter of S4b would disagree about which state is which.
    """
    for sign in (+1.0, -1.0):
        delta = sign * d
        S3 = optics.coherence_to_stokes(
            optics.jones_to_coherence(_jones(ax, ay, delta)))[3]
        # Signed area swept between two nearby instants of increasing t.
        p0 = _real_field(ax, ay, delta, 0.0)
        p1 = _real_field(ax, ay, delta, 1e-4)
        cross = p0[0] * p1[1] - p0[1] * p1[0]
        assert np.sign(cross) == np.sign(S3)
        # And the closed form the scene's docstring quotes.
        assert S3 == pytest.approx(-2.0 * ax * ay * np.sin(delta), abs=1e-12)
