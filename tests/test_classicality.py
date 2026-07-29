"""Pins the claim S1 makes about when light is a classical field.

An earlier cut of S1 said that piling many quanta into one mode is what makes
the field classical. That is false, and the series overturned it: classicality
is a property of the STATE, not of the count. Nothing pinned the replacement
claim, which is how the first one survived as long as it did, so it is pinned
here.

The claim, in the two halves the script separates:

  1. whether a classical field description exists at all -- the state must be a
     genuine mixture of coherent states. Laser and thermal light qualify;
     single photons and Fock states do not;
  2. whether that classical field is sharp or noisy -- the large-n effect,
     relative uncertainty falling as 1/sqrt(n). This is what S1's opening
     bundle draws, and it is NOT an argument for (1).

Everything is computed from the ladder operators in a truncated Fock space
rather than from a remembered formula, then checked against the closed form.
"""

from __future__ import annotations

from math import lgamma

import numpy as np
import pytest

#: Fock-space truncation. Thermal light needs far more room than its mean
#: photon number: at nbar = 36 a truncation of 200 still loses enough of the
#: geometric tail to report g2 = 1.91 instead of 2.
TRUNC = 1500


def _ladder(n=TRUNC):
    a = np.diag(np.sqrt(np.arange(1, n)), 1)
    return a, a.conj().T


A, AD = _ladder()


def _fock(n, trunc=TRUNC):
    v = np.zeros(trunc)
    v[n] = 1.0
    return v


def _coherent(alpha, trunc=TRUNC):
    n = np.arange(trunc)
    logfact = np.array([lgamma(k + 1) for k in n])
    psi = np.exp(-abs(alpha) ** 2 / 2 + n * np.log(alpha) - 0.5 * logfact)
    return psi / np.linalg.norm(psi)


def _thermal(nbar, trunc=TRUNC):
    n = np.arange(trunc)
    p = (nbar / (1 + nbar)) ** n / (1 + nbar)
    return np.diag(p / p.sum())


def _mean(op, psi):
    return (psi.conj() @ op @ psi).real


def _g2_pure(psi):
    return _mean(AD @ AD @ A @ A, psi) / _mean(AD @ A, psi) ** 2


def _g2_mixed(rho):
    num = np.trace(rho @ AD @ AD @ A @ A).real
    den = np.trace(rho @ AD @ A).real
    return num / den ** 2


# --- the claim itself -------------------------------------------------------

def test_many_quanta_in_one_mode_is_not_enough_to_be_classical():
    """The counterexample the script cites, at the number it cites."""
    psi = _fock(36)
    assert _mean(AD @ A, psi) == pytest.approx(36.0)
    # A definite photon number has NO field: the expectation of a (and so of
    # E) vanishes identically, however many quanta there are.
    assert abs(psi.conj() @ A @ psi) == pytest.approx(0.0, abs=1e-12)
    # And it is antibunched, which no classical field can be.
    assert _g2_pure(psi) == pytest.approx(0.97222, abs=1e-4)
    assert _g2_pure(psi) < 1.0


@pytest.mark.parametrize("n", [1, 2, 5, 10, 36, 100])
def test_every_fock_state_beats_the_classical_bound(n):
    # g2 = 1 - 1/n exactly, so it is below 1 for every n and the field
    # expectation is zero for every n. Raising the count moves g2 TOWARDS the
    # classical bound but never reaches it, and never buys a field at all,
    # which is precisely why the count is not the criterion.
    psi = _fock(n)
    assert _g2_pure(psi) == pytest.approx(1 - 1 / n, abs=1e-9)
    assert _g2_pure(psi) < 1.0
    assert abs(psi.conj() @ A @ psi) == pytest.approx(0.0, abs=1e-12)


# --- the states that ARE classical, for contrast ----------------------------

def test_laser_light_sits_exactly_on_the_classical_boundary():
    # A coherent state is the boundary case: g2 = 1, and it does have a field.
    psi = _coherent(np.sqrt(36.0))
    assert _mean(AD @ A, psi) == pytest.approx(36.0, rel=1e-9)
    assert abs(psi.conj() @ A @ psi) == pytest.approx(6.0, rel=1e-9)
    assert _g2_pure(psi) == pytest.approx(1.0, abs=1e-9)


def test_thermal_light_is_bunched_and_still_classical():
    # g2 = 2, comfortably on the classical side. Same mean photon number as the
    # Fock state above, which is the point: the count is identical and the
    # classicality is not.
    rho = _thermal(36.0)
    assert np.trace(rho @ AD @ A).real == pytest.approx(36.0, rel=1e-6)
    assert _g2_mixed(rho) == pytest.approx(2.0, rel=1e-6)


# --- what S1's opening visual actually shows (claim 2, not claim 1) ---------

def test_coherent_state_relative_spread_matches_the_drawn_law():
    # S1 draws a relative spread of VACUUM_SIGMA / sqrt(n) with a = X + iP,
    # for which the vacuum quadrature spread is 1/2. Check that against the
    # actual quadrature variance of a coherent state.
    X = (A + AD) / 2
    for n in (6, 36, 400):
        psi = _coherent(np.sqrt(float(n)))
        var = _mean(X @ X, psi) - _mean(X, psi) ** 2
        assert np.sqrt(var) == pytest.approx(0.5, abs=1e-6)   # fixed by vacuum
        # ...so the RELATIVE spread is 0.5/sqrt(n), which is what shrinks.
        assert np.sqrt(var) / abs(psi.conj() @ A @ psi) == pytest.approx(
            0.5 / np.sqrt(n), rel=1e-6)
