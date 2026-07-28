"""Detection statistics used by Strand III, "Counting Photons".

Every number these functions produce is destined for the screen, so the tests
check the physics (limits, conventions, consistency between the closed form and
the simulation) rather than just the arithmetic.
"""

import numpy as np
import pytest

from shared.detect import (
    SEED,
    cascade,
    collected_fraction,
    collection_solid_angle,
    crossover_flux,
    etendue,
    excess_noise_factor,
    excess_noise_limit,
    gain_penalty,
    photon_energy,
    photon_rate,
    poisson_counts,
    relative_shot_noise,
    shot_noise,
    snr,
)


# --- photon arithmetic ------------------------------------------------------

def test_photon_energy_at_550nm():
    # ~2.25 eV in the green
    e = photon_energy(550e-9)
    assert e / 1.602176634e-19 == pytest.approx(2.254, rel=1e-3)


def test_photon_rate_scales_with_power_and_wavelength():
    assert photon_rate(1e-3, 550e-9) == pytest.approx(2.769e15, rel=1e-3)
    assert photon_rate(1e-15, 550e-9) == pytest.approx(2.769e3, rel=1e-3)
    # a femtowatt is still thousands of photons a second: countable, not absent
    assert photon_rate(1e-15, 550e-9) > 1e3
    # redder photons are cheaper, so a fixed power contains more of them
    assert photon_rate(1e-9, 900e-9) > photon_rate(1e-9, 450e-9)


def test_photon_rate_is_linear_in_power():
    assert photon_rate(2e-9, 550e-9) == pytest.approx(2 * photon_rate(1e-9, 550e-9))


# --- the floor: Poisson statistics -----------------------------------------

def test_shot_noise_is_sqrt_n():
    assert shot_noise(100) == pytest.approx(10.0)
    assert shot_noise(1e6) == pytest.approx(1000.0)


def test_relative_shot_noise_matches_the_numbers_on_screen():
    # S9 says 100 photons carries ~10% and a million carries ~0.1%
    assert relative_shot_noise(100) == pytest.approx(0.10)
    assert relative_shot_noise(1e6) == pytest.approx(0.001)


def test_poisson_counts_have_variance_equal_to_mean():
    c = poisson_counts(100, 200_000)
    assert c.mean() == pytest.approx(100, rel=2e-3)
    assert c.var() == pytest.approx(100, rel=2e-2)


def test_poisson_counts_are_deterministic():
    # the frame check and the pacing pass must see the same numbers
    a = poisson_counts(100, 10)
    b = poisson_counts(100, 10)
    assert np.array_equal(a, b)
    assert not np.array_equal(a, poisson_counts(100, 10, seed=SEED + 1))


# --- multiplication is not free --------------------------------------------

def test_excess_noise_limit_is_delta_over_delta_minus_one():
    assert excess_noise_limit(4) == pytest.approx(4 / 3)
    assert excess_noise_limit(2) == pytest.approx(2.0)
    # a bigger first-stage yield is a quieter tube
    assert excess_noise_limit(5) < excess_noise_limit(3)


def test_excess_noise_factor_converges_to_the_limit():
    assert excess_noise_factor(4, 10) == pytest.approx(excess_noise_limit(4), rel=1e-5)
    # and a single stage is already most of the way there: the first dynode
    # dominates, which is the design fact the scene rests on
    assert excess_noise_factor(4, 1) == pytest.approx(1.25)


def test_excess_noise_factor_rejects_a_lossy_stage():
    with pytest.raises(ValueError):
        excess_noise_factor(1.0, 10)
    with pytest.raises(ValueError):
        excess_noise_limit(0.5)


def test_simulated_cascade_reproduces_the_closed_form_noise():
    """The S5 histogram width must be the derived number, not a chosen one."""
    delta, stages = 4, 8
    g = cascade(delta, stages, n=40_000)
    assert g.mean() == pytest.approx(delta**stages, rel=3e-2)
    # F = 1 + Var(G)/E[G]^2
    f_measured = 1.0 + g.var() / g.mean() ** 2
    assert f_measured == pytest.approx(excess_noise_factor(delta, stages), rel=5e-2)


def test_cascade_spread_is_visible():
    """S5 claims identical photons give visibly different totals. Check it."""
    g = cascade(4, 8, n=2000)
    # relative spread is sqrt(F - 1) ~ 0.577 for delta = 4
    assert g.std() / g.mean() == pytest.approx(np.sqrt(1 / 3), rel=0.1)


def test_cascade_is_deterministic():
    assert np.array_equal(cascade(4, 6, n=50), cascade(4, 6, n=50))


def test_gain_penalty_is_root_two_for_an_avalanche():
    assert gain_penalty(2.0) == pytest.approx(np.sqrt(2))
    assert gain_penalty(1.0) == pytest.approx(1.0)


def test_avalanche_penalty_equals_halving_quantum_efficiency():
    """The claim S11 makes out loud, checked rather than asserted."""
    N = 1e4
    with_gain = snr(N, eta=0.8, F=2.0)
    half_qe_no_gain = snr(N, eta=0.4, F=1.0)
    assert with_gain == pytest.approx(half_qe_no_gain, rel=1e-12)


# --- the SNR equation and its regimes --------------------------------------

def test_snr_reduces_to_sqrt_signal_when_nothing_else_is_wrong():
    assert snr(10_000, eta=1.0) == pytest.approx(100.0)
    assert snr(10_000, eta=0.5) == pytest.approx(np.sqrt(5000))


def test_read_noise_limited_regime_is_linear_in_n():
    """Left of the crossover, SNR goes as N, not as sqrt(N)."""
    a = snr(1.0, eta=1.0, sigma_r=50.0)
    b = snr(2.0, eta=1.0, sigma_r=50.0)
    assert b / a == pytest.approx(2.0, rel=1e-3)


def test_shot_noise_limited_regime_is_sqrt_in_n():
    a = snr(1e6, eta=1.0, sigma_r=1.5)
    b = snr(4e6, eta=1.0, sigma_r=1.5)
    assert b / a == pytest.approx(2.0, rel=1e-3)


def test_dark_current_only_hurts_over_long_exposures():
    """S7's claim: below about a second, cooling buys very little."""
    short = snr(100, eta=1.0, D=10.0, t=0.01, sigma_r=1.5)
    short_cold = snr(100, eta=1.0, D=0.0, t=0.01, sigma_r=1.5)
    long = snr(100, eta=1.0, D=10.0, t=100.0, sigma_r=1.5)
    long_cold = snr(100, eta=1.0, D=0.0, t=100.0, sigma_r=1.5)
    assert short_cold / short < 1.01        # cooling barely matters
    assert long_cold / long > 3.0           # cooling matters enormously


def test_crossover_flux_is_sigma_r_squared_over_f():
    assert crossover_flux(1.5) == pytest.approx(2.25)
    assert crossover_flux(1.0) == pytest.approx(1.0)
    assert crossover_flux(1.5, F=2.0) == pytest.approx(1.125)


def test_at_the_crossover_the_two_noise_terms_are_equal():
    sigma_r, F = 1.5, 1.0
    n = crossover_flux(sigma_r, F)
    assert F * n == pytest.approx(sigma_r**2)


def test_gain_helps_below_the_crossover_and_hurts_above_it():
    """The reversal S11 is built on, checked at both ends."""
    sigma_r = 1.5
    below, above = 0.2, 100.0          # e-/pixel/frame, either side of ~2.25
    # "gain" here means a large multiplication that swamps the read noise,
    # at the cost of F = 2
    assert snr(below, F=2.0, sigma_r=0.0) > snr(below, F=1.0, sigma_r=sigma_r)
    assert snr(above, F=2.0, sigma_r=0.0) < snr(above, F=1.0, sigma_r=sigma_r)


# --- etendue ----------------------------------------------------------------

def test_etendue_trades_area_against_solid_angle():
    assert etendue(4.0, 0.25) == pytest.approx(etendue(1.0, 1.0))


def test_solid_angle_falls_as_inverse_square_when_small():
    """S12's "halve the distance, quadruple the light"."""
    near = collection_solid_angle(0.01, 0.5)
    far = collection_solid_angle(0.01, 1.0)
    assert near / far == pytest.approx(4.0, rel=1e-3)


def test_solid_angle_is_exact_not_paraxial_at_wide_angles():
    """A hemisphere is 2*pi sr; the small-angle formula would say pi*r^2/d^2."""
    huge = collection_solid_angle(1.0, 1e-9)
    assert huge == pytest.approx(2 * np.pi, rel=1e-6)


def test_collected_fraction_of_an_isotropic_emitter():
    assert collected_fraction(1.0, 1e-9) == pytest.approx(0.5, rel=1e-6)
    # a 25 mm lens at 50 mm catches a few percent, not "most of it"
    frac = collected_fraction(0.0125, 0.05)
    assert 0.01 < frac < 0.05
