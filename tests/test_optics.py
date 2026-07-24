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
