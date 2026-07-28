"""Pins the physics S4b draws: four energies determine the state, and no fewer.

The scene's spine is an impossibility result -- a linear polarizer cannot tell
circular light from unpolarized light -- followed by the measurement that
breaks the tie. Both halves are pinned here, along with the claim that the four
readings carry all of J.

The S3 sign is the dangerous one. It is fixed jointly by the time convention
(e^{+i omega t}) and the quarter-wave plate matrix, and the two must be quoted
together; see shared/optics.quarter_wave_plate. Every test below that touches
S3 would pass with the opposite convention if the states checked all had
S3 = 0, which is why circular states are checked explicitly.
"""

from __future__ import annotations

import numpy as np
import pytest

from shared import optics

H = np.array([1, 0], dtype=complex)
V = np.array([0, 1], dtype=complex)
D45 = np.array([1, 1], dtype=complex) / np.sqrt(2)
CW = np.array([1, 1j], dtype=complex) / np.sqrt(2)      # clockwise on screen
CCW = np.array([1, -1j], dtype=complex) / np.sqrt(2)
J_UNPOL = np.eye(2, dtype=complex) / 2

PURE = {"H": H, "V": V, "+45": D45, "cw": CW, "ccw": CCW,
        "elliptical": np.array([1.3 + 0.4j, -0.7 + 0.9j])}


def _states():
    out = {k: optics.jones_to_coherence(v) for k, v in PURE.items()}
    out["unpol"] = J_UNPOL
    out["partial"] = 0.7 * optics.jones_to_coherence(D45) + 0.3 * J_UNPOL
    return out


# --- the obstruction -------------------------------------------------------

@pytest.mark.parametrize("theta", np.linspace(0, 2 * np.pi, 73))
def test_linear_polarizer_cannot_separate_circular_from_unpolarized(theta):
    """The beat S4b is built on: identical at EVERY angle, not just a few."""
    circ = optics.transmitted_intensity(optics.jones_to_coherence(CW), theta)
    unpol = optics.transmitted_intensity(J_UNPOL, theta)
    assert circ == pytest.approx(unpol, abs=1e-12)
    assert circ == pytest.approx(0.5, abs=1e-12)


def test_first_three_stokes_agree_for_those_two_states():
    """...and it is not just the readings: S0, S1, S2 are equal too."""
    s_circ = optics.coherence_to_stokes(optics.jones_to_coherence(CW))
    s_unpol = optics.coherence_to_stokes(J_UNPOL)
    assert np.allclose(s_circ[:3], s_unpol[:3], atol=1e-12)
    # S3 is the entire difference, which is what forces a fourth measurement.
    assert s_circ[3] == pytest.approx(-1.0)
    assert s_unpol[3] == pytest.approx(0.0)


def test_a_quarter_wave_plate_breaks_the_tie():
    qwp = optics.quarter_wave_plate(np.pi / 4)
    circ = optics.jones_to_coherence(CW)
    readings = [(optics.transmitted_intensity(circ, a, qwp),
                 optics.transmitted_intensity(J_UNPOL, a, qwp))
                for a in (0.0, np.pi / 2)]
    assert readings[0][0] == pytest.approx(0.0, abs=1e-12)
    assert readings[1][0] == pytest.approx(1.0, abs=1e-12)
    assert all(u == pytest.approx(0.5, abs=1e-12) for _, u in readings)


# --- the four measurements -------------------------------------------------

@pytest.mark.parametrize("name", list(_states()))
def test_every_stokes_parameter_is_a_difference_of_two_energies(name):
    J = _states()[name]
    qwp = optics.quarter_wave_plate(np.pi / 4)
    i_h = optics.transmitted_intensity(J, 0.0)
    i_v = optics.transmitted_intensity(J, np.pi / 2)
    i_45 = optics.transmitted_intensity(J, np.pi / 4)
    i_135 = optics.transmitted_intensity(J, 3 * np.pi / 4)
    i_a = optics.transmitted_intensity(J, 0.0, qwp)
    i_b = optics.transmitted_intensity(J, np.pi / 2, qwp)

    measured = np.array([i_h + i_v, i_h - i_v, i_45 - i_135, i_a - i_b])
    assert np.allclose(measured, optics.coherence_to_stokes(J), atol=1e-12)


def test_wrong_time_convention_would_flip_S3_and_only_S3():
    """Guards the slip that shipped once: diag(1, +i) instead of diag(1, -i).

    Documents WHY it is hard to catch -- the wrong plate is indistinguishable
    on every S3 = 0 state -- so nobody re-derives this from scratch later.
    """
    wrong = np.array([[1, 0], [0, 1j]], dtype=complex)
    a = np.pi / 4
    R = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])
    wrong = R @ wrong @ R.T
    right = optics.quarter_wave_plate(a)

    for v in (H, V, D45):
        J = optics.jones_to_coherence(v)
        for angle in (0.0, np.pi / 2):
            assert optics.transmitted_intensity(J, angle, wrong) == pytest.approx(
                optics.transmitted_intensity(J, angle, right), abs=1e-12)

    J = optics.jones_to_coherence(CW)
    s3_right = (optics.transmitted_intensity(J, 0.0, right)
                - optics.transmitted_intensity(J, np.pi / 2, right))
    s3_wrong = (optics.transmitted_intensity(J, 0.0, wrong)
                - optics.transmitted_intensity(J, np.pi / 2, wrong))
    assert s3_right == pytest.approx(-s3_wrong)
    assert s3_right == pytest.approx(optics.coherence_to_stokes(J)[3])


# --- four is exactly enough ------------------------------------------------

def test_four_numbers_rebuild_J_exactly():
    rng = np.random.default_rng(7)
    for _ in range(500):
        A = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
        J = A @ A.conj().T                       # any valid coherence matrix
        s0, s1, s2, s3 = optics.coherence_to_stokes(J)
        rebuilt = 0.5 * np.array([[s0 + s1, s2 + 1j * s3],
                                  [s2 - 1j * s3, s0 - s1]])
        assert np.allclose(rebuilt, J, atol=1e-9)


def test_degree_of_polarization_is_the_length_of_the_stokes_direction():
    rng = np.random.default_rng(11)
    for _ in range(500):
        A = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
        J = A @ A.conj().T
        s0, s1, s2, s3 = optics.coherence_to_stokes(J)
        assert np.hypot(np.hypot(s1, s2), s3) / s0 == pytest.approx(
            optics.degree_of_polarization(J), abs=1e-9)
