import numpy as np
import pytest
from shared import optics


def test_horizontal_linear_stokes():
    J = optics.jones_to_coherence(np.array([1.0, 0.0], dtype=complex))
    np.testing.assert_allclose(optics.coherence_to_stokes(J), [1, 1, 0, 0], atol=1e-12)


def test_diagonal_linear_stokes():
    v = np.array([1.0, 1.0], dtype=complex) / np.sqrt(2)
    np.testing.assert_allclose(optics.coherence_to_stokes(optics.jones_to_coherence(v)),
                               [1, 0, 1, 0], atol=1e-12)


def test_circular_has_s3():
    v = np.array([1.0, 1.0j], dtype=complex) / np.sqrt(2)
    S = optics.coherence_to_stokes(optics.jones_to_coherence(v))
    np.testing.assert_allclose(S, [1, 0, 0, -1], atol=1e-12)  # sign per e^{-iωt} convention


def test_coherence_is_hermitian():
    v = np.array([0.7, 0.3 + 0.5j], dtype=complex)
    J = optics.jones_to_coherence(v)
    np.testing.assert_allclose(J, J.conj().T, atol=1e-12)


def test_dop_fully_polarized():
    v = np.array([0.8, 0.6j], dtype=complex)
    assert optics.degree_of_polarization(optics.jones_to_coherence(v)) == pytest.approx(1.0)


def test_dop_unpolarized():
    J = np.eye(2, dtype=complex) * 0.5
    assert optics.degree_of_polarization(J) == pytest.approx(0.0, abs=1e-12)


def test_dop_ensemble_partial():
    # Two orthogonal linear states, equal weight -> unpolarized.
    ens = np.array([[1, 0], [0, 1]], dtype=complex)
    J = optics.jones_to_coherence(None, ensemble=ens)
    assert optics.degree_of_polarization(J) == pytest.approx(0.0, abs=1e-12)


def test_ellipse_circular_is_round():
    v = np.array([1.0, 1.0j], dtype=complex) / np.sqrt(2)
    e = optics.polarization_ellipse(optics.jones_to_coherence(v))
    assert e["semi_major"] == pytest.approx(e["semi_minor"], rel=1e-6)


def test_ellipse_linear_is_degenerate():
    e = optics.polarization_ellipse(optics.jones_to_coherence(np.array([1.0, 0.0], dtype=complex)))
    assert e["semi_minor"] == pytest.approx(0.0, abs=1e-9)
    assert e["tilt"] == pytest.approx(0.0, abs=1e-9)


def test_ellipse_45deg_tilt():
    v = np.array([1.0, 1.0], dtype=complex) / np.sqrt(2)
    e = optics.polarization_ellipse(optics.jones_to_coherence(v))
    assert e["tilt"] == pytest.approx(np.pi / 4, abs=1e-6)


def test_covariance_ellipse_unpolarized_is_circle():
    e = optics.covariance_ellipse(np.eye(2, dtype=complex))
    assert e["semi_major"] == pytest.approx(e["semi_minor"], rel=1e-9)
    assert e["semi_major"] == pytest.approx(1.0, rel=1e-9)  # sqrt(2*0.5)


def test_covariance_ellipse_matches_polarization_for_pure_state():
    J = optics.jones_to_coherence(np.array([1.1, 0.7j], dtype=complex))
    ce = optics.covariance_ellipse(J)
    pe = optics.polarization_ellipse(J)
    assert ce["semi_major"] == pytest.approx(pe["semi_major"], rel=1e-6)
    assert ce["semi_minor"] == pytest.approx(pe["semi_minor"], rel=1e-6)


def test_covariance_ellipse_linear_is_thin():
    e = optics.covariance_ellipse(optics.jones_to_coherence(np.array([1.0, 0.0], dtype=complex)))
    assert e["semi_minor"] == pytest.approx(0.0, abs=1e-9)


def test_sampling_reproducible_and_shaped():
    J = optics.jones_to_coherence(np.array([0.8, 0.6], dtype=complex))
    a = optics.sample_transverse_field(J, 500)
    b = optics.sample_transverse_field(J, 500)
    assert a.shape == (500, 2)
    np.testing.assert_allclose(a, b)  # same seed -> identical


def test_sampling_covariance_matches():
    v = np.array([0.9, 0.4 + 0.2j], dtype=complex)
    J = optics.jones_to_coherence(v)
    pts = optics.sample_transverse_field(J, 200000)
    cov = np.cov(pts.T)
    np.testing.assert_allclose(cov, 0.5 * J.real, atol=2e-2)


def test_g1_zero_lag_is_one():
    t = np.arange(1000)
    E = np.exp(1j * 0.3 * t)
    assert optics.temporal_g1(E, 0) == pytest.approx(1.0)


def test_g1_monochromatic_unit_modulus():
    t = np.arange(2000)
    E = np.exp(1j * 0.3 * t)
    assert abs(optics.temporal_g1(E, 17)) == pytest.approx(1.0, abs=1e-9)


def test_spatial_mu_identical_fields():
    rng = np.random.default_rng(0)
    f = rng.normal(size=1000) + 1j * rng.normal(size=1000)
    assert abs(optics.spatial_mu(f, f)) == pytest.approx(1.0)


def test_csd_reduces_to_coherence():
    rng = np.random.default_rng(1)
    E = rng.normal(size=(5000, 2)) + 1j * rng.normal(size=(5000, 2))
    W = optics.cross_spectral_density(E, E)
    J = optics.jones_to_coherence(None, ensemble=E)
    # W[i,j] = <E_i* E_j> = conj(J[i,j]); both Hermitian so W == J.conj()
    np.testing.assert_allclose(W, J.conj(), atol=1e-9)
    # Index-level form, which is what S10 puts on screen: the collapse to a
    # single point is J_ij = W_ji(r,r), NOT J_ij = W_ij(r,r). The two differ
    # by a transpose because J conjugates its second index and W its first.
    np.testing.assert_allclose(W.T, J, atol=1e-9)


def test_degrees_of_coherence_fully_coherent():
    # A rank-1 (fully coherent, fully polarized) W gives eta = mu = 1.
    v = np.array([0.8, 0.6 + 0.1j], dtype=complex)
    W = np.outer(v.conj(), v)  # Hermitian, rank 1
    eta = optics.wolf_degree_of_coherence(W, W, W)
    mu = optics.em_degree_of_coherence(W, W, W)
    assert abs(eta) == pytest.approx(1.0, abs=1e-9)
    assert mu == pytest.approx(1.0, abs=1e-9)


def test_em_mu_coincident_relates_to_dop():
    # At coincident points mu^2 = (1 + P^2)/2 — here unpolarized -> 1/sqrt(2).
    W = np.eye(2, dtype=complex) * 0.5
    mu = optics.em_degree_of_coherence(W, W, W)
    assert mu == pytest.approx(1 / np.sqrt(2), abs=1e-9)
