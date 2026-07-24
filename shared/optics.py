"""Statistical-optics math for the polarization series.

Single source of truth for polarization/coherence quantities. Pure numpy —
no manim imports — so it is fully unit-testable. Conventions: J[i,j] = <E_i E_j*>,
Stokes S0..S3 per Born & Wolf, P = sqrt(1 - 4 det J / (tr J)^2). See the design
spec for the full convention list.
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
