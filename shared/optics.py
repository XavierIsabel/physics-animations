"""Statistical-optics math for the polarization series.

Single source of truth for polarization/coherence quantities. Pure numpy —
no manim imports — so it is fully unit-testable.

Conventions
-----------
* J[i,j] = <E_i E_j*>  (conjugate on the SECOND index).
* Time convention: **e^{+i omega t}**, i.e. the real field is Re[v e^{+i w t}].
  The scenes use this too (see s7_amplitude.py). This matters: S3's sign is
  fixed by it, and it is why S3 = -1 for v = (1, i)/sqrt(2) here. Born & Wolf
  use e^{-i omega t} and therefore write S3 = i(J_xy - J_yx), the opposite
  sign of the formula below. Neither is "wrong" -- but the pair (time
  convention, S3 sign) has to be quoted together, so do not cite B&W for the
  sign alone. Flipping one without the other silently swaps the handedness of
  the Poincare poles.
* P = sqrt(1 - 4 det J / (tr J)^2).
"""

from __future__ import annotations

import numpy as np

SEED = 1234


def jones_to_coherence(jones, ensemble=None) -> np.ndarray:
    """Coherence matrix J[i,j] = <E_i E_j*>.

    With `ensemble` (shape (N,2) complex), average outer products over the
    ensemble. Otherwise build J from the single Jones vector `jones`.
    """
    if ensemble is not None:
        E = np.asarray(ensemble, dtype=complex)
        return np.einsum("ni,nj->ij", E, E.conj()) / E.shape[0]
    v = np.asarray(jones, dtype=complex)
    return np.outer(v, v.conj())


def snell_angle(theta_i, n1=1.0, n2=1.5) -> float:
    """Refraction angle from the incidence angle."""
    return float(np.arcsin(np.clip(n1 * np.sin(theta_i) / n2, -1.0, 1.0)))


def brewster_angle(n1=1.0, n2=1.5) -> float:
    """The angle at which the in-plane dipoles point along the reflected ray.

    tan(theta_B) = n2/n1, which is equivalent to theta_B + theta_t = 90 deg.
    That equivalence is the physical content: it is a statement about where the
    driven charges point, not an algebraic accident of the Fresnel formulas.
    """
    return float(np.arctan2(n2, n1))


def fresnel_amplitudes(theta_i, n1=1.0, n2=1.5):
    """(r_s, r_p) amplitude reflection coefficients.

    s is perpendicular to the plane of incidence, p is in it. r_p passes
    through zero at Brewster and changes sign; r_s does not vanish at any angle.
    """
    th_t = snell_angle(theta_i, n1, n2)
    ci, ct = np.cos(theta_i), np.cos(th_t)
    rs = (n1 * ci - n2 * ct) / (n1 * ci + n2 * ct)
    rp = (n2 * ci - n1 * ct) / (n2 * ci + n1 * ct)
    return float(rs), float(rp)


def dipole_factor(theta_i, n1=1.0, n2=1.5) -> float:
    """cos(theta_i + theta_t): the in-plane dipoles' emission toward the
    reflected ray, as an amplitude.

    This is not a separate model bolted on beside Fresnel. The exact identity

        r_p / r_s = -cos(theta_i + theta_t) / cos(theta_i - theta_t)

    puts this factor in the numerator, so the dipole picture Ep2 is built on and
    the Fresnel algebra vanish at the same angle for the same reason.

    The leading minus is a convention, not physics: it records which direction
    counts as positive p AFTER reflection, and flipping that convention flips
    it. The ZERO is convention-independent, and the zero is the only thing S7
    spends. Both facts are pinned in tests/test_fresnel.py.
    """
    return float(np.cos(theta_i + snell_angle(theta_i, n1, n2)))


def reflected_dop(theta_i, n1=1.0, n2=1.5) -> float:
    """Degree of polarization of the reflection of UNPOLARIZED light.

    Peaks at exactly 1 at Brewster and falls away again toward grazing: it is
    NOT monotonic in angle, which any sweep on screen has to show.
    """
    rs, rp = fresnel_amplitudes(theta_i, n1, n2)
    Rs, Rp = rs * rs, rp * rp
    if Rs + Rp <= 0:
        return 0.0
    return float(abs(Rs - Rp) / (Rs + Rp))


def linear_analyzer(theta) -> np.ndarray:
    """Transmission-axis unit vector of a linear polarizer at angle theta."""
    return np.array([np.cos(theta), np.sin(theta)], dtype=complex)


def quarter_wave_plate(fast_axis=0.0) -> np.ndarray:
    """Jones matrix of a quarter-wave plate, in the **e^{+i omega t}** convention.

    With e^{+i omega t} the propagation factor is e^{-ikz}, so the SLOW axis
    (larger n, larger k) picks up e^{-i pi/2} = -i relative to the fast axis:
    diag(1, -i) in the fast-axis frame, rotated into the lab frame.

    Writing diag(1, +i) here instead is the e^{-i omega t} convention, and it
    silently flips the sign of S3. It is a nasty slip because the two matrices
    agree on every state with S3 = 0 -- H, V, +45, -45 -- which are exactly the
    states a quick check reaches for. That mistake was made while building S4b
    and caught only by the round-trip test in tests/test_stokes.py.
    """
    a = float(fast_axis)
    R = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])
    return R @ np.diag([1.0, -1.0j]) @ R.T


def transmitted_intensity(J, analyzer_angle=0.0, element=None) -> float:
    """Energy a detector reads behind (optional `element`, then) a polarizer.

    The beam passes through the Jones matrix `element` (identity if None) and
    then a linear polarizer whose axis is at `analyzer_angle`. For u the
    analyzer axis and M the element, the reading is u* M J M* u, which is
    w* J w with w = M^dagger u -- the form used here, so only one matrix
    product is needed.
    """
    u = linear_analyzer(analyzer_angle)
    w = u if element is None else np.asarray(element, dtype=complex).conj().T @ u
    return float(np.real(w.conj() @ np.asarray(J, dtype=complex) @ w))


def coherence_to_stokes(J) -> np.ndarray:
    J = np.asarray(J, dtype=complex)
    S0 = (J[0, 0] + J[1, 1]).real
    S1 = (J[0, 0] - J[1, 1]).real
    S2 = (J[0, 1] + J[1, 0]).real
    S3 = (1j * (J[1, 0] - J[0, 1])).real
    return np.array([S0, S1, S2, S3])


def degree_of_polarization(J) -> float:
    J = np.asarray(J, dtype=complex)
    tr = (J[0, 0] + J[1, 1]).real
    if tr <= 0:
        return 0.0
    val = 1.0 - 4.0 * np.linalg.det(J).real / (tr * tr)
    return float(np.sqrt(max(0.0, min(1.0, val))))


def polarization_ellipse(J) -> dict:
    """Ellipse traced by the (polarized part of the) real field.

    Take the dominant eigenvector w (eigenvalue λ) of Hermitian J; the fully
    polarized Jones vector is v = sqrt(λ)·w. The real field Re(v e^{-iωt})
    traces θ -> a cos θ + b sin θ with a = Re v, b = Im v.
    """
    J = np.asarray(J, dtype=complex)
    vals, vecs = np.linalg.eigh(J)  # ascending
    v = np.sqrt(max(vals[-1].real, 0.0)) * vecs[:, -1]
    a = v.real
    b = v.imag
    C = 0.5 * (np.outer(a, a) + np.outer(b, b))
    evals, evecs = np.linalg.eigh(C)  # ascending, real symmetric
    semi_minor = float(np.sqrt(2.0 * max(evals[0], 0.0)))
    semi_major = float(np.sqrt(2.0 * max(evals[1], 0.0)))
    major_axis = evecs[:, 1]
    tilt = float(np.arctan2(major_axis[1], major_axis[0]))
    # Normalize tilt into (-pi/2, pi/2] (axis is a line, not a ray).
    if tilt > np.pi / 2:
        tilt -= np.pi
    elif tilt <= -np.pi / 2:
        tilt += np.pi
    return {"a": a, "b": b, "semi_major": semi_major, "semi_minor": semi_minor, "tilt": tilt}


def covariance_ellipse(J) -> dict:
    """Peak-amplitude ellipse (sqrt(2)*sigma) of the transverse field, from the
    FULL covariance 0.5*Re(J). The sqrt(2*eval) semi-axis factor is intentional:
    it scales the 1-sigma covariance ellipse up to match the pure-state field
    trajectory (polarization_ellipse), not a plain 1-sigma ellipse. Unlike
    polarization_ellipse (dominant/polarized part only), this always matches
    the scatter cloud's orientation and aspect ratio: isotropic J -> circle,
    linear -> degenerate line. Ellipse is theta -> a cos(theta) + b sin(theta);
    a, b are the principal semi-axis vectors, so it drops into the same drawing
    code as polarization_ellipse."""
    J = np.asarray(J, dtype=complex)
    C = 0.5 * J.real
    C = 0.5 * (C + C.T)  # symmetrize against fp drift
    evals, evecs = np.linalg.eigh(C)  # ascending, real symmetric
    semi_minor = float(np.sqrt(2.0 * max(evals[0], 0.0)))
    semi_major = float(np.sqrt(2.0 * max(evals[1], 0.0)))
    a = semi_major * evecs[:, 1]
    b = semi_minor * evecs[:, 0]
    tilt = float(np.arctan2(evecs[1, 1], evecs[0, 1]))
    if tilt > np.pi / 2:
        tilt -= np.pi
    elif tilt <= -np.pi / 2:
        tilt += np.pi
    return {"a": a, "b": b, "semi_major": semi_major, "semi_minor": semi_minor, "tilt": tilt}


def sample_transverse_field(J, n, seed=SEED) -> np.ndarray:
    """Seeded real (n,2) samples with covariance 0.5*Re(J) (zero mean)."""
    J = np.asarray(J, dtype=complex)
    cov = 0.5 * J.real
    cov = 0.5 * (cov + cov.T)  # symmetrize against fp drift
    rng = np.random.default_rng(seed)
    return rng.multivariate_normal(mean=[0.0, 0.0], cov=cov, size=n)


def temporal_g1(field_samples, tau) -> complex:
    """Normalized temporal first-order coherence <E*(t)E(t+tau)>/<|E|^2>."""
    E = np.asarray(field_samples, dtype=complex)
    tau = int(tau)
    denom = np.mean(np.abs(E) ** 2)
    if tau == 0:
        return complex(np.mean(E.conj() * E) / denom)
    num = np.mean(E[:-tau].conj() * E[tau:])
    return complex(num / denom)


def spatial_mu(field_r1, field_r2) -> complex:
    """Normalized cross-correlation of two complex 1-D ensembles."""
    a = np.asarray(field_r1, dtype=complex)
    b = np.asarray(field_r2, dtype=complex)
    num = np.mean(a.conj() * b)
    denom = np.sqrt(np.mean(np.abs(a) ** 2) * np.mean(np.abs(b) ** 2))
    return complex(num / denom)


def cross_spectral_density(fields_r1, fields_r2) -> np.ndarray:
    """2x2 cross-spectral density W[i,j] = <E_i*(r1) E_j(r2)> from (N,2) ensembles.

    Note the index convention is the mirror of J: W conjugates the FIRST index,
    J the second (J[i,j] = <E_i E_j*>). So at coincident points (r1 = r2),
    W(r,r) = conj(J) = J^T, and the single-point reduction J = W(r,r) holds only
    up to that index-ordering conjugation/transpose. P, trace, det, and the
    ellipse are all unaffected since they don't depend on that ordering.
    """
    A = np.asarray(fields_r1, dtype=complex)
    B = np.asarray(fields_r2, dtype=complex)
    return np.einsum("ni,nj->ij", A.conj(), B) / A.shape[0]


def wolf_degree_of_coherence(W12, W11, W22) -> complex:
    """eta = tr W12 / sqrt(tr W11 * tr W22)."""
    W12, W11, W22 = (np.asarray(x, dtype=complex) for x in (W12, W11, W22))
    return complex(np.trace(W12) / np.sqrt(np.trace(W11) * np.trace(W22)))


def em_degree_of_coherence(W12, W11, W22) -> float:
    """mu^2 = tr(W12^dagger W12) / (tr W11 * tr W22)."""
    W12, W11, W22 = (np.asarray(x, dtype=complex) for x in (W12, W11, W22))
    num = np.trace(W12.conj().T @ W12).real
    return float(np.sqrt(num / (np.trace(W11).real * np.trace(W22).real)))
