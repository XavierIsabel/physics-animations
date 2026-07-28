"""Pins the reflection physics Ep2 S6 and S7 draw.

The scenes claim Brewster is geometry: the in-plane dipoles end up pointing
exactly along the reflected ray, so there is nothing emitted that way. That is
only honest if the dipole factor and the Fresnel algebra really do vanish
together, which is what the identity test below checks.
"""

from __future__ import annotations

import numpy as np
import pytest

from shared import optics

ANGLES = np.radians(np.array([5, 15, 30, 45, 60, 70, 80, 89]))


@pytest.mark.parametrize("n2", [1.33, 1.5, 1.7, 2.4])
def test_brewster_is_a_right_angle_between_reflected_and_transmitted(n2):
    tb = optics.brewster_angle(1.0, n2)
    tt = optics.snell_angle(tb, 1.0, n2)
    assert tb + tt == pytest.approx(np.pi / 2, abs=1e-12)


@pytest.mark.parametrize("n2", [1.33, 1.5, 1.7, 2.4])
def test_rp_vanishes_at_brewster_and_rs_does_not(n2):
    tb = optics.brewster_angle(1.0, n2)
    rs, rp = optics.fresnel_amplitudes(tb, 1.0, n2)
    assert rp == pytest.approx(0.0, abs=1e-12)
    assert abs(rs) > 0.1


@pytest.mark.parametrize("th", ANGLES)
def test_dipole_factor_is_the_numerator_of_the_fresnel_ratio(th):
    """r_p/r_s = -cos(ti+tt)/cos(ti-tt): the picture and the algebra agree.

    Without this the scene would be showing one model and quoting another. The
    sign is a convention about the positive p direction after reflection (I got
    it wrong first time); the zero, which is all S7 spends, is not.
    """
    rs, rp = optics.fresnel_amplitudes(th)
    tt = optics.snell_angle(th)
    assert rp / rs == pytest.approx(-np.cos(th + tt) / np.cos(th - tt), rel=1e-9)
    assert optics.dipole_factor(th) == pytest.approx(np.cos(th + tt), abs=1e-12)
    # And the textbook forms, as an independent check on the coefficients.
    assert rs == pytest.approx(-np.sin(th - tt) / np.sin(th + tt), rel=1e-9)
    assert rp == pytest.approx(np.tan(th - tt) / np.tan(th + tt), rel=1e-9)


def test_the_dipole_axis_really_is_the_reflected_ray_at_brewster():
    """The claim S7 makes in vectors, not words."""
    tb = optics.brewster_angle()
    tt = optics.snell_angle(tb)
    reflected = np.array([np.sin(tb), np.cos(tb)])
    transmitted = np.array([np.sin(tt), -np.cos(tt)])
    dipole = np.array([-transmitted[1], transmitted[0]])   # perp, in-plane
    assert abs(float(np.dot(dipole, reflected))) == pytest.approx(1.0, abs=1e-12)


def test_reflected_dop_peaks_at_brewster_and_is_not_monotonic():
    tb = optics.brewster_angle()
    assert optics.reflected_dop(tb) == pytest.approx(1.0, abs=1e-12)
    # It falls away again toward grazing; a sweep that stops at the peak would
    # imply DOP rises with angle for ever.
    assert optics.reflected_dop(np.radians(85)) < 0.4
    assert optics.reflected_dop(np.radians(45)) < 1.0
    grid = np.radians(np.linspace(1, 89, 400))
    dops = np.array([optics.reflected_dop(a) for a in grid])
    assert grid[int(np.argmax(dops))] == pytest.approx(tb, abs=np.radians(0.5))
    assert dops[-1] < dops[int(np.argmax(dops))]


def test_dipole_factor_and_rp_share_their_zero():
    grid = np.radians(np.linspace(1, 89, 900))
    z_dip = grid[int(np.argmin(np.abs([optics.dipole_factor(a) for a in grid])))]
    z_rp = grid[int(np.argmin(np.abs([optics.fresnel_amplitudes(a)[1] for a in grid])))]
    assert z_dip == pytest.approx(z_rp, abs=np.radians(0.2))
    assert z_dip == pytest.approx(optics.brewster_angle(), abs=np.radians(0.2))
