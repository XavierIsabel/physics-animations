# Polarization Series Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a 10-scene Manim series that develops the statistical-optics picture of light polarization (coherence matrix J → cross-spectral density W), backed by a tested, reusable `shared/` optics+mobject library.

**Architecture:** A pure-numpy math module (`shared/optics.py`) is the single source of truth for all polarization/coherence quantities and is fully unit-tested (TDD). Manim mobjects (`shared/em.py`) consume that math and are tested on their math-bearing outputs, with visual construction verified by smoke instantiation. Each of the 10 scenes (`projects/02_polarization/sN_*.py`) is a small `Scene`/`ThreeDScene` subclass built from the shared components and verified by a render-and-inspect loop (render at `-ql`, extract representative frames with ffmpeg, inspect).

**Tech Stack:** Python 3.13, Manim Community v0.19.1, numpy, uv, pytest.

## Global Constraints

Every task's requirements implicitly include these.

- **Python** `>=3.13`; **manim** `>=0.19.1`; package manager **uv** (`uv run …`).
- `shared` is an installed package (hatchling); `from shared import …` resolves anywhere. Do not break the `[tool.hatch.build.targets.wheel] packages = ["shared"]` config.
- **Physics conventions (verbatim, single source of truth = `shared/optics.py`):**
  - Propagation along **+z**; transverse field `(Ex, Ey)`, Ex horizontal, Ey vertical.
  - Analytic signal, time factor `e^{−iωt}`.
  - Coherence matrix `J[i,j] = ⟨E_i E_j*⟩` (row index i, Hermitian, PSD). Single Jones vector `v`: `J = outer(v, conj(v))`.
  - Stokes: `S0=J00+J11`, `S1=J00−J11`, `S2=J01+J10=2Re J01`, `S3=i(J10−J01)=2Im J01`. (Handedness sign follows the `e^{−iωt}` convention above.)
  - Degree of polarization `P = sqrt(1 − 4·det J / (tr J)^2)`, clipped to `[0,1]`.
  - Master coherence tensor `Γ_ij(r1,r2,τ) = ⟨E_i*(r1,t) E_j(r2,t+τ)⟩`; `J = Γ(r,r,0)` (indices) = `W(r,r,ω)`.
  - Cross-spectral density `W_ij(r1,r2,ω) = ⟨E_i*(r1) E_j(r2)⟩`.
  - Wolf degree of coherence `η = tr W12 / sqrt(tr W11 · tr W22)`.
  - EM degree of coherence (Tervo–Setälä–Friberg) `μ^2 = tr(W12† W12) / (tr W11 · tr W22)`.
- **Reproducible renders:** all randomness goes through a seeded `numpy.random.default_rng(SEED)` with `SEED = 1234` defined in `shared/optics.py`. Never call unseeded `np.random`.
- **Colors:** from `shared.theme` only (E=`ACCENT_1` blue, B=`ACCENT_3` pink, highlight=`HIGHLIGHT` amber). No hard-coded hex in scenes.
- **Commits:** conventional-commit style, frequent (one per task minimum), end message with the `Co-Authored-By` trailer used elsewhere in this repo.

## File Structure

| File | Responsibility |
|------|----------------|
| `shared/optics.py` | NEW. Pure-numpy math: J, Stokes, P, ellipse, seeded sampling, g1, μ, W, η, EM-μ. `SEED`. |
| `shared/em.py` | NEW. Mobjects: `EMWave`, `TransverseField`, `CovarianceCloud`, `PoincareSphere`, `TwoBeamInterference`, `CorrelationSlices`, `MatrixField`. |
| `shared/scenes.py` | MODIFY. Add `Base3DScene(ThreeDScene)` + camera helpers. |
| `shared/theme.py` | MODIFY. Add `glow(mobject,...)` and depth-cue helpers. |
| `projects/02_polarization/s1_wave.py … s10_frontier.py` | NEW. One scene each. |
| `projects/02_polarization/README.md` | NEW. Synopsis, render order, concat. |
| `tests/test_optics.py`, `tests/test_em.py` | NEW. pytest unit tests. |
| `pyproject.toml` | MODIFY. Add `numpy` dep + `pytest` dev group + pytest config. |
| `Makefile` | MODIFY. Add `test` and `series` targets. |

---

### Task 1: Test harness + core polarization math (J, Stokes, P)

**Files:**
- Modify: `pyproject.toml` (add `numpy` dependency, `pytest` dev group, `[tool.pytest.ini_options]`)
- Create: `shared/optics.py`
- Test: `tests/test_optics.py`

**Interfaces:**
- Produces:
  - `SEED: int = 1234`
  - `jones_to_coherence(jones, ensemble=None) -> np.ndarray` — `jones` a length-2 complex array (single Jones vector) OR, when `ensemble` is a `(N,2)` complex array, the ensemble average `mean_n outer(v_n, conj(v_n))`. Returns 2×2 complex Hermitian.
  - `coherence_to_stokes(J) -> np.ndarray` — real length-4 `[S0,S1,S2,S3]`.
  - `degree_of_polarization(J) -> float` — in `[0,1]`.

- [ ] **Step 1: Add deps and pytest config to `pyproject.toml`**

Add `"numpy>=1.26"` to `[project].dependencies`, and append:

```toml
[dependency-groups]
dev = ["pytest>=8.0"]

[tool.pytest.ini_options]
testpaths = ["tests"]
```

Then run `uv sync` to install.

- [ ] **Step 2: Write the failing tests**

```python
# tests/test_optics.py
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
```

- [ ] **Step 3: Run tests to verify they fail**

Run: `uv run pytest tests/test_optics.py -q`
Expected: FAIL (`ModuleNotFoundError` / `AttributeError` — functions not defined).

- [ ] **Step 4: Implement `shared/optics.py`**

```python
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
```

- [ ] **Step 5: Run tests to verify they pass**

Run: `uv run pytest tests/test_optics.py -q`
Expected: PASS (7 passed).

- [ ] **Step 6: Commit**

```bash
git add pyproject.toml uv.lock shared/optics.py tests/test_optics.py
git commit -m "feat(optics): coherence matrix, Stokes, degree of polarization + test harness"
```

---

### Task 2: Polarization ellipse + seeded field sampling

**Files:**
- Modify: `shared/optics.py`
- Test: `tests/test_optics.py`

**Interfaces:**
- Consumes: `jones_to_coherence`, `coherence_to_stokes` (Task 1).
- Produces:
  - `polarization_ellipse(J) -> dict` with keys `a` (real 2-vector), `b` (real 2-vector), `semi_major` (float), `semi_minor` (float), `tilt` (float radians). `a,b` are the conjugate vectors so the ellipse is `θ → a cos θ + b sin θ`; `semi_*`/`tilt` are for labeling.
  - `sample_transverse_field(J, n, seed=SEED) -> np.ndarray` — real `(n,2)` array of instantaneous field tips consistent with the covariance `0.5·Re(J)` (seeded, reproducible).

- [ ] **Step 1: Write the failing tests**

```python
# append to tests/test_optics.py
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
```

- [ ] **Step 2: Run to verify fail**

Run: `uv run pytest tests/test_optics.py -k "ellipse or sampling" -q`
Expected: FAIL (functions not defined).

- [ ] **Step 3: Implement**

```python
# append to shared/optics.py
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


def sample_transverse_field(J, n, seed=SEED) -> np.ndarray:
    """Seeded real (n,2) samples with covariance 0.5*Re(J) (zero mean)."""
    J = np.asarray(J, dtype=complex)
    cov = 0.5 * J.real
    cov = 0.5 * (cov + cov.T)  # symmetrize against fp drift
    rng = np.random.default_rng(seed)
    return rng.multivariate_normal(mean=[0.0, 0.0], cov=cov, size=n)
```

- [ ] **Step 4: Run to verify pass**

Run: `uv run pytest tests/test_optics.py -q`
Expected: PASS (all optics tests).

- [ ] **Step 5: Commit**

```bash
git add shared/optics.py tests/test_optics.py
git commit -m "feat(optics): polarization ellipse and seeded transverse-field sampling"
```

---

### Task 3: Coherence functions (g1, μ, W, η, EM-μ)

**Files:**
- Modify: `shared/optics.py`
- Test: `tests/test_optics.py`

**Interfaces:**
- Consumes: nothing new.
- Produces:
  - `temporal_g1(field_samples, tau) -> complex` — `field_samples` complex 1-D time series (uniform sampling); returns normalized `<E*(t)E(t+τ)>/<|E|^2>` at integer lag `tau`.
  - `spatial_mu(field_r1, field_r2) -> complex` — normalized cross-correlation of two complex 1-D ensembles.
  - `cross_spectral_density(fields_r1, fields_r2) -> np.ndarray` — 2×2 `W[i,j] = <E_i*(r1) E_j(r2)>` from `(N,2)` complex ensembles.
  - `wolf_degree_of_coherence(W12, W11, W22) -> complex`.
  - `em_degree_of_coherence(W12, W11, W22) -> float`.

- [ ] **Step 1: Write the failing tests**

```python
# append to tests/test_optics.py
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
```

- [ ] **Step 2: Run to verify fail**

Run: `uv run pytest tests/test_optics.py -k "g1 or spatial or csd or coherence or mu" -q`
Expected: FAIL (functions not defined).

- [ ] **Step 3: Implement**

```python
# append to shared/optics.py
def temporal_g1(field_samples, tau) -> complex:
    E = np.asarray(field_samples, dtype=complex)
    tau = int(tau)
    denom = np.mean(np.abs(E) ** 2)
    if tau == 0:
        return complex(np.mean(E.conj() * E) / denom)
    num = np.mean(E[:-tau].conj() * E[tau:])
    return complex(num / denom)


def spatial_mu(field_r1, field_r2) -> complex:
    a = np.asarray(field_r1, dtype=complex)
    b = np.asarray(field_r2, dtype=complex)
    num = np.mean(a.conj() * b)
    denom = np.sqrt(np.mean(np.abs(a) ** 2) * np.mean(np.abs(b) ** 2))
    return complex(num / denom)


def cross_spectral_density(fields_r1, fields_r2) -> np.ndarray:
    A = np.asarray(fields_r1, dtype=complex)
    B = np.asarray(fields_r2, dtype=complex)
    return np.einsum("ni,nj->ij", A.conj(), B) / A.shape[0]


def wolf_degree_of_coherence(W12, W11, W22) -> complex:
    W12, W11, W22 = (np.asarray(x, dtype=complex) for x in (W12, W11, W22))
    return complex(np.trace(W12) / np.sqrt(np.trace(W11) * np.trace(W22)))


def em_degree_of_coherence(W12, W11, W22) -> float:
    W12, W11, W22 = (np.asarray(x, dtype=complex) for x in (W12, W11, W22))
    num = np.trace(W12.conj().T @ W12).real
    return float(np.sqrt(num / (np.trace(W11).real * np.trace(W22).real)))
```

- [ ] **Step 4: Run full optics suite**

Run: `uv run pytest tests/test_optics.py -q`
Expected: PASS (all).

- [ ] **Step 5: Commit**

```bash
git add shared/optics.py tests/test_optics.py
git commit -m "feat(optics): temporal/spatial coherence, cross-spectral density, eta and mu"
```

---

### Task 4: `Base3DScene` + theme polish helpers

**Files:**
- Modify: `shared/scenes.py`, `shared/theme.py`
- Test: `tests/test_em.py` (new file; pure-function tests only)

**Interfaces:**
- Consumes: `shared.theme`.
- Produces:
  - `theme.depth_opacity(z, z_near=-3.0, z_far=3.0, lo=0.25, hi=1.0) -> float` — linear depth cue, clamped.
  - `theme.glow(mobject, color=None, layers=4, width=8, base_opacity=0.35) -> VGroup` — returns a VGroup of the mobject plus faint wider stroke copies behind it.
  - `scenes.Base3DScene(ThreeDScene)` — sets `camera.background_color = theme.BG` in `setup()`; methods `side_view(**kw)` and `face_beam(**kw)` calling `set_camera_orientation` (side: `phi=70°, theta=-70°`; end-on: `phi=0°, theta=-90°`).

- [ ] **Step 1: Write the failing tests** (only the pure math is unit-tested; scene camera work is verified later by rendering)

```python
# tests/test_em.py
import numpy as np
import pytest
from shared import theme


def test_depth_opacity_clamps():
    assert theme.depth_opacity(-100) == pytest.approx(theme.depth_opacity(-3.0))
    assert theme.depth_opacity(100) == pytest.approx(theme.depth_opacity(3.0))


def test_depth_opacity_monotonic():
    assert theme.depth_opacity(-3.0) < theme.depth_opacity(3.0)
    assert theme.depth_opacity(3.0) == pytest.approx(1.0)
```

- [ ] **Step 2: Run to verify fail**

Run: `uv run pytest tests/test_em.py -q`
Expected: FAIL (`AttributeError: module 'shared.theme' has no attribute 'depth_opacity'`).

- [ ] **Step 3: Implement theme helpers**

```python
# append to shared/theme.py
from manim import VGroup  # add to imports at top if not present


def depth_opacity(z, z_near=-3.0, z_far=3.0, lo=0.25, hi=1.0) -> float:
    """Linear depth cue: nearer (larger z) -> more opaque. Clamped to [lo, hi]."""
    t = (z - z_near) / (z_far - z_near)
    t = max(0.0, min(1.0, t))
    return lo + (hi - lo) * t


def glow(mobject, color=None, layers=4, width=8, base_opacity=0.35):
    """Wrap `mobject` in faint wider stroke copies behind it for a glow look."""
    color = color or mobject.get_color()
    group = VGroup()
    for i in range(layers, 0, -1):
        halo = mobject.copy().set_stroke(
            color=color, width=width * i, opacity=base_opacity / i
        ).set_fill(opacity=0)
        group.add(halo)
    group.add(mobject)
    return group
```

- [ ] **Step 4: Implement `Base3DScene`**

```python
# append to shared/scenes.py
from manim import ThreeDScene, DEGREES  # add to imports at top


class Base3DScene(ThreeDScene):
    """ThreeDScene with the shared background and camera-pose helpers."""

    def setup(self):
        super().setup()
        self.camera.background_color = theme.BG

    def side_view(self, **kwargs):
        self.set_camera_orientation(phi=70 * DEGREES, theta=-70 * DEGREES, **kwargs)

    def face_beam(self, **kwargs):
        # Look straight down the +z propagation axis (end-on).
        self.set_camera_orientation(phi=0 * DEGREES, theta=-90 * DEGREES, **kwargs)
```

- [ ] **Step 5: Run tests + import smoke check**

Run: `uv run pytest tests/test_em.py -q`
Expected: PASS.
Run: `uv run python -c "from shared.scenes import Base3DScene; from shared.theme import glow, depth_opacity; print('ok')"`
Expected: prints `ok`.

- [ ] **Step 6: Commit**

```bash
git add shared/scenes.py shared/theme.py tests/test_em.py
git commit -m "feat(shared): Base3DScene camera helpers and theme glow/depth cues"
```

---

### Task 5: `EMWave` mobject

**Files:**
- Create: `shared/em.py`
- Test: `tests/test_em.py`

**Interfaces:**
- Consumes: `shared.theme`.
- Produces:
  - `EMWave(VGroup)` with `__init__(self, axes, k=2.0, amplitude=1.5, n=60, e_color=theme.ACCENT_1, b_color=theme.ACCENT_3)` where `axes` is a `ThreeDAxes`. Attributes: `phase` (a `ValueTracker`), `e_curve`, `b_curve`, `e_arrows` (VGroup). Method `field_point(z, phase, which="E") -> np.ndarray` returns the 3D scene coordinate of the field at longitudinal position `z`. The curves/arrows are `always_redraw`-driven by `phase`.

- [ ] **Step 1: Write the failing test** (test the math-bearing `field_point`, not the visuals)

```python
# append to tests/test_em.py
from manim import ThreeDAxes
from shared.em import EMWave


def test_emwave_field_point_shapes_and_transverse():
    axes = ThreeDAxes()
    wave = EMWave(axes, amplitude=2.0, k=1.0)
    p_e = wave.field_point(0.0, 0.0, which="E")
    p_b = wave.field_point(0.0, 0.0, which="B")
    assert p_e.shape == (3,)
    # At z=0, phase=0: sin(0)=0 -> both fields sit on the axis (origin).
    np.testing.assert_allclose(p_e, axes.c2p(0, 0, 0), atol=1e-9)
    # Quarter wavelength along z with k=1 -> E peaks in x, B peaks in y.
    zq = np.pi / 2
    p_e = wave.field_point(zq, 0.0, which="E")
    p_b = wave.field_point(zq, 0.0, which="B")
    assert abs((p_e - axes.c2p(0, 0, zq))[0]) > 0.5   # E displaced in x
    assert abs((p_b - axes.c2p(0, 0, zq))[1]) > 0.5   # B displaced in y
```

- [ ] **Step 2: Run to verify fail**

Run: `uv run pytest tests/test_em.py -k emwave -q`
Expected: FAIL (`ModuleNotFoundError: shared.em`).

- [ ] **Step 3: Implement `EMWave`**

```python
"""EM/polarization mobjects for the polarization series. Consume shared.optics
for all quantities; consume shared.theme for color. See design spec."""

from __future__ import annotations

import numpy as np
from manim import (
    Arrow3D, VGroup, ParametricFunction, always_redraw, ValueTracker,
)

from . import theme


class EMWave(VGroup):
    def __init__(self, axes, k=2.0, amplitude=1.5, n=60,
                 e_color=theme.ACCENT_1, b_color=theme.ACCENT_3, z_span=(-4, 4), **kw):
        super().__init__(**kw)
        self.axes = axes
        self.k = k
        self.amplitude = amplitude
        self.n = n
        self.z_span = z_span
        self.e_color = e_color
        self.b_color = b_color
        self.phase = ValueTracker(0.0)

        self.e_curve = always_redraw(lambda: self._curve("E"))
        self.b_curve = always_redraw(lambda: self._curve("B"))
        self.e_arrows = always_redraw(lambda: self._arrows("E"))
        self.add(self.e_curve, self.b_curve, self.e_arrows)

    def field_point(self, z, phase, which="E") -> np.ndarray:
        disp = self.amplitude * np.sin(self.k * z - phase)
        if which == "E":
            return self.axes.c2p(disp, 0, z)
        return self.axes.c2p(0, disp, z)

    def _curve(self, which):
        ph = self.phase.get_value()
        color = self.e_color if which == "E" else self.b_color
        return ParametricFunction(
            lambda z: self.field_point(z, ph, which),
            t_range=[self.z_span[0], self.z_span[1], 0.05],
            color=color, stroke_width=4,
        )

    def _arrows(self, which):
        ph = self.phase.get_value()
        color = self.e_color if which == "E" else self.b_color
        zs = np.linspace(self.z_span[0], self.z_span[1], self.n // 4)
        g = VGroup()
        for z in zs:
            base = self.axes.c2p(0, 0, z)
            tip = self.field_point(z, ph, which)
            if np.linalg.norm(tip - base) < 1e-3:
                continue
            g.add(Arrow3D(start=base, end=tip, color=color,
                          thickness=0.01, height=0.12, base_radius=0.03))
        return g
```

- [ ] **Step 4: Run test + render smoke check**

Run: `uv run pytest tests/test_em.py -k emwave -q`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add shared/em.py tests/test_em.py
git commit -m "feat(em): EMWave 3D travelling-wave mobject"
```

---

### Task 6: `TransverseField` + `CovarianceCloud`

**Files:**
- Modify: `shared/em.py`
- Test: `tests/test_em.py`

**Interfaces:**
- Consumes: `optics.polarization_ellipse`, `optics.sample_transverse_field`, `optics.jones_to_coherence`.
- Produces:
  - `TransverseField(VGroup)`: `__init__(self, plane, jones_fn, scale=1.0)` where `plane` is a `NumberPlane` and `jones_fn(t)->(Ex,Ey)` complex tuple. Attribute `t` (`ValueTracker`); `tip()` returns current scene point; a fading `TracedPath` on the tip.
  - `CovarianceCloud(VGroup)`: classmethod `from_coherence(cls, plane, J, n=400, seed=optics.SEED)`; builds a scatter `VGroup` of dots at sampled points and an `ellipse` (a `ParametricFunction` of `θ→a cosθ + b sinθ` from `optics.polarization_ellipse`). Attribute `ellipse`.

- [ ] **Step 1: Write the failing tests**

```python
# append to tests/test_em.py
from manim import NumberPlane
from shared import optics
from shared.em import CovarianceCloud


def test_covariance_cloud_counts_and_ellipse():
    plane = NumberPlane()
    J = optics.jones_to_coherence(np.array([1.0, 1.0j], dtype=complex) / np.sqrt(2))
    cloud = CovarianceCloud.from_coherence(plane, J, n=250)
    assert len(cloud.scatter) == 250
    assert cloud.ellipse is not None


def test_covariance_cloud_linear_ellipse_is_thin():
    plane = NumberPlane()
    J = optics.jones_to_coherence(np.array([1.0, 0.0], dtype=complex))
    cloud = CovarianceCloud.from_coherence(plane, J, n=100)
    # Ellipse bounding box should be much wider than tall for horizontal linear.
    w = cloud.ellipse.width
    h = cloud.ellipse.height
    assert w > 5 * max(h, 1e-6)
```

- [ ] **Step 2: Run to verify fail**

Run: `uv run pytest tests/test_em.py -k covariance -q`
Expected: FAIL.

- [ ] **Step 3: Implement**

```python
# append to shared/em.py imports:
#   from manim import Dot, TracedPath, ParametricFunction  (merge with existing import line)
# add near top: from . import optics

class TransverseField(VGroup):
    def __init__(self, plane, jones_fn, e_color=theme.ACCENT_1, **kw):
        super().__init__(**kw)
        self.plane = plane
        self.jones_fn = jones_fn
        self.t = ValueTracker(0.0)
        self.vector = always_redraw(self._vector)
        self.trace = TracedPath(self.tip, stroke_color=e_color,
                                stroke_opacity=[0, 1], dissipating_time=1.2)
        self.add(self.vector, self.trace)

    def tip(self):
        ex, ey = self.jones_fn(self.t.get_value())
        return self.plane.c2p(ex.real, ey.real)

    def _vector(self):
        from manim import Arrow
        return Arrow(self.plane.c2p(0, 0), self.tip(), buff=0,
                     color=theme.ACCENT_1)


class CovarianceCloud(VGroup):
    def __init__(self, scatter, ellipse, **kw):
        super().__init__(**kw)
        self.scatter = scatter
        self.ellipse = ellipse
        self.add(scatter, ellipse)

    @classmethod
    def from_coherence(cls, plane, J, n=400, seed=optics.SEED,
                       dot_color=theme.MUTED, ellipse_color=theme.HIGHLIGHT):
        pts = optics.sample_transverse_field(J, n, seed=seed)
        scatter = VGroup(*[
            Dot(plane.c2p(x, y), radius=0.02, color=dot_color, fill_opacity=0.5)
            for x, y in pts
        ])
        e = optics.polarization_ellipse(J)
        a, b = e["a"], e["b"]
        ellipse = ParametricFunction(
            lambda th: plane.c2p(a[0] * np.cos(th) + b[0] * np.sin(th),
                                 a[1] * np.cos(th) + b[1] * np.sin(th)),
            t_range=[0, 2 * np.pi, 0.02], color=ellipse_color, stroke_width=4,
        )
        return cls(scatter, ellipse)
```

- [ ] **Step 4: Run tests**

Run: `uv run pytest tests/test_em.py -q`
Expected: PASS (all em tests so far).

- [ ] **Step 5: Commit**

```bash
git add shared/em.py tests/test_em.py
git commit -m "feat(em): TransverseField and CovarianceCloud mobjects"
```

---

### Task 7: `PoincareSphere`

**Files:**
- Modify: `shared/em.py`
- Test: `tests/test_em.py`

**Interfaces:**
- Consumes: `optics.coherence_to_stokes`, `optics.degree_of_polarization`.
- Produces:
  - `PoincareSphere(VGroup)`: `__init__(self, radius=2.0)`; builds a translucent `Sphere`, three labeled axes (S1,S2,S3). Static method `stokes_to_point(stokes, radius) -> np.ndarray` mapping normalized `(S1,S2,S3)/S0 · radius`. Method `add_state(self, J, color, label=None) -> Dot3D` placing a point at radius `P·radius` in the `(s1,s2,s3)` direction.

- [ ] **Step 1: Write the failing tests**

```python
# append to tests/test_em.py
from shared.em import PoincareSphere


def test_stokes_to_point_h_polarization_on_equator_s1():
    S = np.array([1, 1, 0, 0])
    p = PoincareSphere.stokes_to_point(S, radius=2.0)
    np.testing.assert_allclose(p, [2, 0, 0], atol=1e-9)


def test_stokes_to_point_circular_on_pole():
    S = np.array([1, 0, 0, -1])
    p = PoincareSphere.stokes_to_point(S, radius=2.0)
    np.testing.assert_allclose(p, [0, 0, -2], atol=1e-9)


def test_add_state_unpolarized_at_center():
    sph = PoincareSphere(radius=2.0)
    J = np.eye(2, dtype=complex) * 0.5
    dot = sph.add_state(J, color=None)
    np.testing.assert_allclose(dot.get_center(), [0, 0, 0], atol=1e-9)
```

- [ ] **Step 2: Run to verify fail**

Run: `uv run pytest tests/test_em.py -k "stokes or add_state" -q`
Expected: FAIL.

- [ ] **Step 3: Implement**

```python
# append to shared/em.py imports:
#   from manim import Sphere, Dot3D, Line3D, Text
class PoincareSphere(VGroup):
    def __init__(self, radius=2.0, **kw):
        super().__init__(**kw)
        self.radius = radius
        self.sphere = Sphere(radius=radius, resolution=(24, 24),
                             fill_opacity=0.12, checkerboard_colors=False,
                             stroke_width=0.5, stroke_opacity=0.3)
        self.sphere.set_color(theme.MUTED)
        axes = VGroup()
        for vec, name, col in [((1, 0, 0), "S1", theme.ACCENT_1),
                               ((0, 1, 0), "S2", theme.ACCENT_2),
                               ((0, 0, 1), "S3", theme.ACCENT_3)]:
            v = np.array(vec) * radius * 1.3
            axes.add(Line3D(-v, v, color=col, thickness=0.01))
        self.axes = axes
        self.add(self.sphere, axes)

    @staticmethod
    def stokes_to_point(stokes, radius) -> np.ndarray:
        S = np.asarray(stokes, dtype=float)
        if S[0] <= 0:
            return np.zeros(3)
        return radius * S[1:4] / S[0]

    def add_state(self, J, color=None, label=None):
        S = optics.coherence_to_stokes(J)
        P = optics.degree_of_polarization(J)
        direction = self.stokes_to_point(S, radius=1.0)  # unit-normalized
        point = P * self.radius * direction
        dot = Dot3D(point, radius=0.07, color=color or theme.HIGHLIGHT)
        self.add(dot)
        if label:
            txt = Text(label, font=theme.FONT, font_size=theme.LABEL_SIZE)
            txt.next_to(dot, np.array([1, 1, 0]) * 0.2)
            self.add(txt)
        return dot
```

- [ ] **Step 4: Run tests**

Run: `uv run pytest tests/test_em.py -q`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add shared/em.py tests/test_em.py
git commit -m "feat(em): PoincareSphere with Stokes-point placement"
```

---

### Task 8: `TwoBeamInterference`, `CorrelationSlices`, `MatrixField`

**Files:**
- Modify: `shared/em.py`
- Test: `tests/test_em.py`

**Interfaces:**
- Consumes: `shared.theme`.
- Produces:
  - `TwoBeamInterference(VGroup)`: `__init__(self, angle1=0.0, angle2=0.0, x_range=(-3,3), n=200)`. Attribute `visibility` = `cos(angle1-angle2)**2`-derived overlap in `[0,1]`; builds a `fringes` mobject (a `ParametricFunction`/image-like row) whose contrast scales with `visibility`, and two polarization arrows. Method `set_angles(a1,a2)` rebuilding fringes.
  - `CorrelationSlices(VGroup)`: `__init__()`; three labeled slice icons (component/time/space) each with a small companion plot placeholder mobject. Attribute `slices` dict keyed `"component","time","space"`.
  - `MatrixField(VGroup)`: `__init__(self, entries_tex)` a 2×2 `Matrix`-style display; method `collapse_label()` returning a `MathTex` `J = W(r,r)`.

- [ ] **Step 1: Write the failing tests** (only the visibility math is asserted)

```python
# append to tests/test_em.py
from shared.em import TwoBeamInterference


def test_interference_visibility_parallel_vs_orthogonal():
    parallel = TwoBeamInterference(angle1=0.0, angle2=0.0)
    orthogonal = TwoBeamInterference(angle1=0.0, angle2=np.pi / 2)
    assert parallel.visibility == pytest.approx(1.0)
    assert orthogonal.visibility == pytest.approx(0.0, abs=1e-9)


def test_interference_set_angles_updates_visibility():
    tbi = TwoBeamInterference(angle1=0.0, angle2=0.0)
    tbi.set_angles(0.0, np.pi / 3)
    assert tbi.visibility == pytest.approx(np.cos(np.pi / 3) ** 2)
```

- [ ] **Step 2: Run to verify fail**

Run: `uv run pytest tests/test_em.py -k interference -q`
Expected: FAIL.

- [ ] **Step 3: Implement**

```python
# append to shared/em.py imports:
#   from manim import Arrow, Rectangle, MathTex, Matrix, RIGHT, DOWN, UP
class TwoBeamInterference(VGroup):
    def __init__(self, angle1=0.0, angle2=0.0, x_range=(-3, 3), n=200, **kw):
        super().__init__(**kw)
        self.x_range = x_range
        self.n = n
        self.fringes = VGroup()
        self.arrows = VGroup()
        self.set_angles(angle1, angle2)
        self.add(self.fringes, self.arrows)

    def set_angles(self, a1, a2):
        self.angle1, self.angle2 = a1, a2
        self.visibility = float(np.cos(a1 - a2) ** 2)
        self.fringes.become(self._make_fringes())
        self.arrows.become(self._make_arrows())
        return self

    def _make_fringes(self):
        g = VGroup()
        xs = np.linspace(self.x_range[0], self.x_range[1], self.n)
        for x in xs:
            I = 0.5 * (1 + self.visibility * np.cos(6 * x))
            bar = Rectangle(width=(self.x_range[1] - self.x_range[0]) / self.n,
                            height=1.2, stroke_width=0,
                            fill_color=theme.ACCENT_1, fill_opacity=I)
            bar.move_to(np.array([x, 0, 0]))
            g.add(bar)
        return g

    def _make_arrows(self):
        g = VGroup()
        for ang, col in [(self.angle1, theme.ACCENT_2), (self.angle2, theme.ACCENT_3)]:
            d = np.array([np.cos(ang), np.sin(ang), 0]) * 0.5
            g.add(Arrow(-d, d, buff=0, color=col))
        g.arrange(RIGHT, buff=1.0).next_to(self.fringes, UP, buff=0.5)
        return g


class CorrelationSlices(VGroup):
    def __init__(self, **kw):
        super().__init__(**kw)
        self.slices = {}
        specs = [("component", "vary i, j", theme.ACCENT_1),
                 ("time", "vary τ", theme.ACCENT_2),
                 ("space", "vary r₁, r₂", theme.ACCENT_3)]
        row = VGroup()
        for key, label, col in specs:
            box = Rectangle(width=2.2, height=1.6, stroke_color=col, stroke_width=2)
            txt = Text(label, font=theme.FONT, font_size=theme.LABEL_SIZE, color=col)
            txt.move_to(box.get_center())
            item = VGroup(box, txt)
            self.slices[key] = item
            row.add(item)
        row.arrange(RIGHT, buff=0.6)
        self.add(row)


class MatrixField(VGroup):
    def __init__(self, entries_tex=None, **kw):
        super().__init__(**kw)
        entries_tex = entries_tex or [[r"\langle E_x^* E_x\rangle", r"\langle E_x^* E_y\rangle"],
                                      [r"\langle E_y^* E_x\rangle", r"\langle E_y^* E_y\rangle"]]
        self.matrix = Matrix(entries_tex, h_buff=2.6)
        self.matrix.set_color(theme.FG)
        self.add(self.matrix)

    def collapse_label(self):
        return MathTex(r"J(\mathbf{r}) = W(\mathbf{r},\mathbf{r},\omega)").set_color(theme.HIGHLIGHT)
```

- [ ] **Step 4: Run full em suite**

Run: `uv run pytest tests/test_em.py -q`
Expected: PASS (all em tests).

- [ ] **Step 5: Commit**

```bash
git add shared/em.py tests/test_em.py
git commit -m "feat(em): TwoBeamInterference, CorrelationSlices, MatrixField"
```

---

## Scene tasks (9–18)

Each scene task: create the file with the given starter implementation, render at low quality, extract representative frames, and inspect. The "test" for a scene is the render-and-inspect loop (no pytest). Iterate the code against the frames until the beat reads clearly, then commit. Scenes must import only from `shared` for reusable pieces and use `shared.theme` colors.

**Standard verify procedure (referenced as "VERIFY" below):**

```bash
uv run manim render <path> <Class> -ql
# find output mp4, then sample frames:
ffmpeg -y -ss <t> -i media/videos/<...>/<Class>.mp4 -frames:v 1 /tmp/<Class>_<t>.png
```
Read the extracted PNG(s). Confirm the described beat is visible, colors match theme, no clipping/overlap. Fix and re-render as needed.

---

### Task 9: S1 — *Light you can't watch* (`s1_wave.py` → `S1Wave`)

**Files:** Create `projects/02_polarization/s1_wave.py`.
**Interfaces:** Consumes `Base3DScene`, `EMWave`, `theme`.

- [ ] **Step 1: Write the scene**

```python
"""S1 — Light is an EM wave, too fast to watch."""
from manim import (ThreeDAxes, DEGREES, Create, FadeOut, Text, UP, rate_functions)
from shared.scenes import Base3DScene
from shared.em import EMWave
from shared import theme


class S1Wave(Base3DScene):
    def construct(self):
        self.side_view()
        axes = ThreeDAxes(x_range=[-2, 2], y_range=[-2, 2], z_range=[-4, 4])
        wave = EMWave(axes, amplitude=1.3, k=2.0)
        self.play(Create(axes), run_time=1.0)
        self.play(Create(wave.e_curve), Create(wave.b_curve), run_time=1.5)

        label = Text("light = electromagnetic wave", font=theme.FONT,
                     font_size=theme.BODY_SIZE, color=theme.FG).to_edge(UP)
        self.add_fixed_in_frame_mobjects(label)
        self.play(wave.phase.animate.set_value(6 * 3.14159),
                  run_time=3, rate_func=rate_functions.linear)

        # "Too fast to measure": ramp frequency up until it blurs.
        fast = Text("~5×10¹⁴ Hz — too fast to measure E(t)", font=theme.FONT,
                    font_size=theme.BODY_SIZE, color=theme.HIGHLIGHT).to_edge(UP)
        self.add_fixed_in_frame_mobjects(fast)
        self.remove(label)
        self.play(wave.phase.animate.set_value(120 * 3.14159),
                  run_time=3, rate_func=rate_functions.ease_in_sine)
        self.wait(0.5)
        self.play(FadeOut(wave), FadeOut(axes), FadeOut(fast))
```

- [ ] **Step 2: VERIFY** at `t≈2` (wave established, side view) and `t≈7` (fast/blur + label). Confirm blue E-curve, pink B-curve, perpendicular, propagating along z; labels legible.

- [ ] **Step 3: Commit**

```bash
git add projects/02_polarization/s1_wave.py
git commit -m "feat(pol): S1 EM wave scene"
```

---

### Task 10: S2 — *Just two numbers* (`s2_transverse.py` → `S2Transverse`)

**Files:** Create `projects/02_polarization/s2_transverse.py`.
**Interfaces:** Consumes `Base3DScene`, `EMWave`, `theme`; camera rotate side→end-on.

- [ ] **Step 1: Write the scene**

```python
"""S2 — Look down the beam: the field is just (Ex, Ey)."""
from manim import ThreeDAxes, Create, Text, UP, DEGREES, rate_functions
from shared.scenes import Base3DScene
from shared.em import EMWave
from shared import theme


class S2Transverse(Base3DScene):
    def construct(self):
        self.side_view()
        axes = ThreeDAxes(x_range=[-2, 2], y_range=[-2, 2], z_range=[-4, 4])
        wave = EMWave(axes, amplitude=1.3, k=2.0)
        self.add(axes, wave)
        self.play(wave.phase.animate.set_value(8 * 3.14159), run_time=2,
                  rate_func=rate_functions.linear)

        label = Text("rotate to look down the beam (+z)", font=theme.FONT,
                     font_size=theme.BODY_SIZE, color=theme.FG).to_edge(UP)
        self.add_fixed_in_frame_mobjects(label)
        # Rotate camera to end-on; the wave flattens into the (Ex,Ey) plane.
        self.move_camera(phi=0 * DEGREES, theta=-90 * DEGREES, run_time=3)
        self.wait(0.5)
        two = Text("the field here = (Eₓ, E_y)", font=theme.FONT,
                   font_size=theme.BODY_SIZE, color=theme.HIGHLIGHT).to_edge(UP)
        self.add_fixed_in_frame_mobjects(two)
        self.remove(label)
        self.play(wave.phase.animate.set_value(20 * 3.14159), run_time=3,
                  rate_func=rate_functions.linear)
        self.wait(0.5)
```

- [ ] **Step 2: VERIFY** at `t≈2` (side), `t≈5` (mid-rotation), `t≈8` (end-on — E should read as an in-plane oscillation). Confirm the camera lands looking down +z and the wave reads as a line/vector in the transverse plane.

- [ ] **Step 3: Commit**

```bash
git add projects/02_polarization/s2_transverse.py
git commit -m "feat(pol): S2 transverse-plane reveal scene"
```

---

### Task 11: S3 — *Measure the statistics* (`s3_coherence.py` → `S3Coherence`)

**Files:** Create `projects/02_polarization/s3_coherence.py`.
**Interfaces:** Consumes `BaseScene`, `NumberPlane`, `TransverseField`, `CovarianceCloud`, `optics`, `MatrixField`.

- [ ] **Step 1: Write the scene**

```python
"""S3 — Second moments -> the coherence matrix J."""
import numpy as np
from manim import NumberPlane, Create, FadeIn, Text, UP, DOWN
from shared.scenes import BaseScene
from shared.em import CovarianceCloud, MatrixField
from shared import optics, theme


class S3Coherence(BaseScene):
    def construct(self):
        title = self.pin_title("we only measure averages — so, correlations")
        plane = NumberPlane(x_range=[-4, 4], y_range=[-3, 3],
                            background_line_style={"stroke_color": theme.MUTED,
                                                   "stroke_opacity": 0.25})
        self.play(Create(plane), FadeIn(title))

        # Elliptical partially-polarized state.
        v = np.array([1.1, 0.7j], dtype=complex)
        J = optics.jones_to_coherence(v)
        cloud = CovarianceCloud.from_coherence(plane, J, n=350)
        self.play(FadeIn(cloud.scatter, run_time=1.5))
        self.play(Create(cloud.ellipse))

        matrix = MatrixField().scale(0.8).to_edge(DOWN)
        cap = Text("J = ⟨Eᵢ Eⱼ*⟩ : the coherence matrix", font=theme.FONT,
                   font_size=theme.LABEL_SIZE, color=theme.HIGHLIGHT).next_to(matrix, UP)
        self.play(FadeIn(matrix), FadeIn(cap))
        self.wait(1.5)
```

- [ ] **Step 2: VERIFY** at `t≈4` (scatter+ellipse) and end (matrix visible). Confirm the ellipse hugs the scatter cloud; J matrix legible; theme colors.

- [ ] **Step 3: Commit**

```bash
git add projects/02_polarization/s3_coherence.py
git commit -m "feat(pol): S3 coherence-matrix scene"
```

---

### Task 12: S4 — *Phase makes the shape* (`s4_phase.py` → `S4Phase`)

**Files:** Create `projects/02_polarization/s4_phase.py`.
**Interfaces:** Consumes `BaseScene`, `NumberPlane`, `TransverseField`, `theme`.

- [ ] **Step 1: Write the scene**

```python
"""S4 — Relative phase turns the line into an ellipse/circle."""
import numpy as np
from manim import NumberPlane, Create, FadeIn, Text, UP, ValueTracker
from shared.scenes import BaseScene
from shared.em import TransverseField
from shared import theme


class S4Phase(BaseScene):
    def construct(self):
        title = self.pin_title("relative phase δ sets the shape")
        plane = NumberPlane(x_range=[-3, 3], y_range=[-3, 3])
        self.play(Create(plane), FadeIn(title))

        delta = ValueTracker(0.0)
        amp = 1.6

        def jones_fn(t):
            ex = amp * np.exp(1j * t)
            ey = amp * np.exp(1j * (t + delta.get_value()))
            return ex, ey

        field = TransverseField(plane, jones_fn)
        self.add(field)
        readout = Text("δ = 0  (linear)", font=theme.FONT,
                       font_size=theme.BODY_SIZE, color=theme.HIGHLIGHT).to_edge(UP)
        self.add(readout)
        # animate time so the tip traces; sweep delta 0 -> pi/2 (circle).
        self.play(field.t.animate.set_value(2 * np.pi), run_time=2)
        self.play(delta.animate.set_value(np.pi / 2),
                  field.t.animate.set_value(6 * np.pi), run_time=4)
        self.wait(0.5)
```

- [ ] **Step 2: VERIFY** frames across the sweep: δ=0 diagonal line → δ=π/2 circle. Confirm the traced path morphs line→ellipse→circle.

- [ ] **Step 3: Commit**

```bash
git add projects/02_polarization/s4_phase.py
git commit -m "feat(pol): S4 phase-to-shape scene"
```

---

### Task 13: S5 — *Amplitude makes the squeeze* (`s5_amplitude.py` → `S5Amplitude`)

**Files:** Create `projects/02_polarization/s5_amplitude.py`.
**Interfaces:** Consumes `BaseScene`, `NumberPlane`, `TransverseField`, `theme`.

- [ ] **Step 1: Write the scene**

```python
"""S5 — Unequal amplitudes squeeze the ellipse."""
import numpy as np
from manim import NumberPlane, Create, FadeIn, Text, UP, ValueTracker
from shared.scenes import BaseScene
from shared.em import TransverseField
from shared import theme


class S5Amplitude(BaseScene):
    def construct(self):
        title = self.pin_title("unequal amplitudes squeeze the light")
        plane = NumberPlane(x_range=[-3, 3], y_range=[-3, 3])
        self.play(Create(plane), FadeIn(title))

        ax = ValueTracker(1.6)
        ay = ValueTracker(1.6)

        def jones_fn(t):
            # 90° phase so shape is an ellipse whose axes are ax, ay.
            return ax.get_value() * np.exp(1j * t), ay.get_value() * np.exp(1j * (t + np.pi / 2))

        field = TransverseField(plane, jones_fn)
        self.add(field)
        self.play(field.t.animate.set_value(2 * np.pi), run_time=2)
        # squeeze: shrink Ey amplitude -> ellipse flattens toward horizontal.
        self.play(ay.animate.set_value(0.5), field.t.animate.set_value(8 * np.pi), run_time=4)
        self.wait(0.5)
```

- [ ] **Step 2: VERIFY** frames: starts circular, ends as a horizontally-elongated ellipse.

- [ ] **Step 3: Commit**

```bash
git add projects/02_polarization/s5_amplitude.py
git commit -m "feat(pol): S5 amplitude-squeeze scene"
```

---

### Task 14: S6 — *Polarized ↔ unpolarized* (`s6_depol.py` → `S6Depolarization`)

**Files:** Create `projects/02_polarization/s6_depol.py`.
**Interfaces:** Consumes `BaseScene`, `NumberPlane`, `CovarianceCloud`, `optics`, `theme`. Uses `optics.degree_of_polarization` for a live P readout.

- [ ] **Step 1: Write the scene**

```python
"""S6 — Random phase washes out correlations; degree of polarization P."""
import numpy as np
from manim import NumberPlane, Create, FadeIn, FadeOut, Text, UP, DOWN
from shared.scenes import BaseScene
from shared.em import CovarianceCloud
from shared import optics, theme


class S6Depolarization(BaseScene):
    def construct(self):
        title = self.pin_title("polarized vs unpolarized")
        plane = NumberPlane(x_range=[-4, 4], y_range=[-3, 3])
        self.play(Create(plane), FadeIn(title))

        # Fully polarized (P=1): tight ellipse.
        Jpol = optics.jones_to_coherence(np.array([1.4, 0.9j], dtype=complex))
        pol = CovarianceCloud.from_coherence(plane, Jpol, n=350)
        p_pol = optics.degree_of_polarization(Jpol)
        cap = Text(f"P = {p_pol:.2f}  (fully polarized)", font=theme.FONT,
                   font_size=theme.BODY_SIZE, color=theme.POSITIVE).to_edge(DOWN)
        self.play(FadeIn(pol), FadeIn(cap))
        self.wait(1.0)

        # Unpolarized (P=0): isotropic blob, J ∝ I.
        Junp = np.eye(2, dtype=complex) * 1.0
        unp = CovarianceCloud.from_coherence(plane, Junp, n=350)
        p_unp = optics.degree_of_polarization(Junp)
        cap2 = Text(f"P = {p_unp:.2f}  (unpolarized)", font=theme.FONT,
                    font_size=theme.BODY_SIZE, color=theme.NEGATIVE).to_edge(DOWN)
        self.play(FadeOut(pol), FadeIn(unp))
        self.play(FadeOut(cap), FadeIn(cap2))
        self.wait(1.5)
```

- [ ] **Step 2: VERIFY** frames: polarized (thin ellipse, P≈1) then unpolarized (round blob, P≈0). Confirm P readouts match.

- [ ] **Step 3: Commit**

```bash
git add projects/02_polarization/s6_depol.py
git commit -m "feat(pol): S6 polarized-vs-unpolarized scene"
```

---

### Task 15: S7 — *The Poincaré sphere* (`s7_poincare.py` → `S7Poincare`)

**Files:** Create `projects/02_polarization/s7_poincare.py`.
**Interfaces:** Consumes `Base3DScene`, `PoincareSphere`, `optics`, `theme`.

- [ ] **Step 1: Write the scene**

```python
"""S7 — Every state is one point on the Poincaré sphere."""
import numpy as np
from manim import Create, FadeIn, Text, DEGREES
from shared.scenes import Base3DScene
from shared.em import PoincareSphere
from shared import optics, theme


class S7Poincare(Base3DScene):
    def construct(self):
        self.set_camera_orientation(phi=65 * DEGREES, theta=-45 * DEGREES)
        sphere = PoincareSphere(radius=2.0)
        self.play(Create(sphere.sphere), Create(sphere.axes), run_time=2)

        states = [
            (np.array([1, 0], dtype=complex), theme.ACCENT_1, "H"),         # S1+
            (np.array([1, 1], dtype=complex) / np.sqrt(2), theme.ACCENT_2, "+45"),  # S2+
            (np.array([1, 1j], dtype=complex) / np.sqrt(2), theme.ACCENT_3, "circ"),  # S3
        ]
        for v, col, name in states:
            J = optics.jones_to_coherence(v)
            sphere.add_state(J, color=col, label=name)
        # unpolarized at center
        sphere.add_state(np.eye(2, dtype=complex) * 0.5, color=theme.MUTED, label="unpol")

        self.begin_ambient_camera_rotation(rate=0.2)
        self.wait(5)
        self.stop_ambient_camera_rotation()
```

- [ ] **Step 2: VERIFY** frames during rotation: sphere with labeled points — H/+45 on equator, circular at pole, unpolarized at center. Confirm axis colors S1/S2/S3.

- [ ] **Step 3: Commit**

```bash
git add projects/02_polarization/s7_poincare.py
git commit -m "feat(pol): S7 Poincaré sphere scene"
```

---

### Task 16: S8 — *Three faces of one correlation* (`s8_faces.py` → `S8Faces`)

**Files:** Create `projects/02_polarization/s8_faces.py`.
**Interfaces:** Consumes `BaseScene`, `TwoBeamInterference`, `CorrelationSlices`, `theme`. Fresnel–Arago cold open (laws 1&2 only) then the three slices.

- [ ] **Step 1: Write the scene**

```python
"""S8 — Fresnel–Arago hook, then polarization/temporal/spatial as one correlation."""
import numpy as np
from manim import FadeIn, FadeOut, Create, Text, UP, DOWN
from shared.scenes import BaseScene
from shared.em import TwoBeamInterference, CorrelationSlices
from shared import theme


class S8Faces(BaseScene):
    def construct(self):
        # --- Fresnel–Arago cold open: laws 1 & 2 (observation only) ---
        title = self.pin_title("a clue: polarization controls interference")
        tbi = TwoBeamInterference(angle1=0.0, angle2=0.0)
        self.play(FadeIn(title), FadeIn(tbi))
        obs = Text("parallel → fringes", font=theme.FONT, font_size=theme.BODY_SIZE,
                   color=theme.POSITIVE).to_edge(DOWN)
        self.play(FadeIn(obs))
        self.wait(1.0)
        obs2 = Text("perpendicular → no fringes", font=theme.FONT,
                    font_size=theme.BODY_SIZE, color=theme.NEGATIVE).to_edge(DOWN)
        self.play(tbi.animate_set_angles(0.0, np.pi / 2) if hasattr(tbi, "animate_set_angles")
                  else FadeIn(obs2))
        tbi.set_angles(0.0, np.pi / 2)
        self.play(FadeOut(obs), FadeIn(obs2))
        self.wait(1.0)
        self.play(FadeOut(tbi), FadeOut(obs2))

        # --- The reveal: three faces of one correlation ---
        title2 = self.pin_title("polarization, temporal & spatial coherence: one object")
        master = Text("⟨Eᵢ*(r₁,t) Eⱼ(r₂,t+τ)⟩", font=theme.FONT,
                      font_size=theme.TITLE_SIZE, color=theme.FG)
        self.play(FadeIn(title2), FadeIn(master))
        self.play(master.animate.to_edge(UP, buff=1.4))
        slices = CorrelationSlices().next_to(master, DOWN, buff=0.8)
        self.play(Create(slices))
        caption = Text("vary component → polarization · vary τ → temporal · vary r → spatial",
                       font=theme.FONT, font_size=theme.LABEL_SIZE, color=theme.MUTED).to_edge(DOWN)
        self.play(FadeIn(caption))
        self.wait(2.0)
```

- [ ] **Step 2: VERIFY** frames: (a) parallel fringes visible, (b) orthogonal → flat/no fringes, (c) master correlation + three labeled slice boxes + caption. Note: the `animate_set_angles` guard just falls back to a snap; if fringe transition looks abrupt, replace with a `Transform` of `tbi.fringes` — iterate.

- [ ] **Step 3: Commit**

```bash
git add projects/02_polarization/s8_faces.py
git commit -m "feat(pol): S8 three-faces-of-one-correlation scene"
```

---

### Task 17: S9 — *The unified matrix: J → W* (`s9_unified.py` → `S9Unified`)

**Files:** Create `projects/02_polarization/s9_unified.py`.
**Interfaces:** Consumes `BaseScene`, `MatrixField`, `theme`.

- [ ] **Step 1: Write the scene**

```python
"""S9 — Generalize J to the cross-spectral density matrix W; J = W(r,r)."""
from manim import FadeIn, FadeOut, Create, Text, Dot, MathTex, UP, DOWN, LEFT, RIGHT
from shared.scenes import BaseScene
from shared.em import MatrixField
from shared import theme


class S9Unified(BaseScene):
    def construct(self):
        title = self.pin_title("let each entry connect two points: J → W")
        r1 = Dot(LEFT * 3, color=theme.ACCENT_1)
        r2 = Dot(RIGHT * 3, color=theme.ACCENT_2)
        l1 = Text("r₁", font=theme.FONT, font_size=theme.LABEL_SIZE).next_to(r1, DOWN)
        l2 = Text("r₂", font=theme.FONT, font_size=theme.LABEL_SIZE).next_to(r2, DOWN)
        self.play(FadeIn(title), FadeIn(r1), FadeIn(r2), FadeIn(l1), FadeIn(l2))

        W = MathTex(r"W_{ij}(\mathbf{r}_1,\mathbf{r}_2,\omega)=\langle E_i^*(\mathbf{r}_1)E_j(\mathbf{r}_2)\rangle")
        W.set_color(theme.FG).move_to(UP * 1.5)
        self.play(FadeIn(W))

        eta = MathTex(r"\eta=\frac{\mathrm{tr}\,W_{12}}{\sqrt{\mathrm{tr}\,W_{11}\,\mathrm{tr}\,W_{22}}}")
        eta.set_color(theme.ACCENT_4).next_to(W, DOWN, buff=0.6)
        self.play(FadeIn(eta))
        self.wait(0.8)

        collapse = MathTex(r"\mathbf{r}_1=\mathbf{r}_2=\mathbf{r}\;\Rightarrow\;J(\mathbf{r})=W(\mathbf{r},\mathbf{r},\omega)")
        collapse.set_color(theme.HIGHLIGHT).to_edge(DOWN)
        self.play(r2.animate.move_to(r1.get_center()), l2.animate.next_to(r1, UP),
                  FadeIn(collapse))
        self.wait(2.0)
```

- [ ] **Step 2: VERIFY** frames: two points r₁,r₂ with W definition and η, then r₂ slides onto r₁ with the `J = W(r,r)` collapse line. Confirm LaTeX renders (MathTex requires the LaTeX toolchain — already installed).

- [ ] **Step 3: Commit**

```bash
git add projects/02_polarization/s9_unified.py
git commit -m "feat(pol): S9 unified J-to-W scene"
```

---

### Task 18: S10 — *The modern frontier* (`s10_frontier.py` → `S10Frontier`)

**Files:** Create `projects/02_polarization/s10_frontier.py`.
**Interfaces:** Consumes `BaseScene`, `theme`. Conceptual overview only.

- [ ] **Step 1: Write the scene**

```python
"""S10 — Conceptual frontier: eta vs mu, coherence–polarization nonseparability."""
from manim import FadeIn, Create, Text, MathTex, UP, DOWN
from shared.scenes import BaseScene
from shared.mobjects import Card
from shared import theme


class S10Frontier(BaseScene):
    def construct(self):
        title = self.pin_title("the 2×2 matrix is still a frontier")
        self.play(FadeIn(title))

        c1 = Card("two 'degrees of coherence'",
                  "Wolf η  vs  EM μ (Tervo–Setälä–Friberg)",
                  width=6.0, color=theme.ACCENT_1).shift(UP * 1.3)
        c2 = Card("coherence–polarization nonseparability",
                  "the CP matrix factorizes like an entangled state",
                  width=6.0, color=theme.ACCENT_3).shift(DOWN * 1.6)
        self.play(FadeIn(c1))
        self.play(FadeIn(c2))
        closing = Text("classical light, quantum-information language",
                       font=theme.FONT, font_size=theme.LABEL_SIZE,
                       color=theme.MUTED).to_edge(DOWN)
        self.play(FadeIn(closing))
        self.wait(2.5)
```

- [ ] **Step 2: VERIFY** frame near end: two cards + closing line, legible, theme colors, no overlap.

- [ ] **Step 3: Commit**

```bash
git add projects/02_polarization/s10_frontier.py
git commit -m "feat(pol): S10 frontier scene"
```

---

### Task 19: Series README, Makefile targets, full render

**Files:**
- Create: `projects/02_polarization/README.md`
- Modify: `Makefile`

- [ ] **Step 1: Write `projects/02_polarization/README.md`**

Include: one-line synopsis of each of the 10 scenes (from the design spec table), the render command per scene, and the concat instructions. Reference the spec at `docs/superpowers/specs/2026-07-24-polarization-series-design.md`.

- [ ] **Step 2: Add Makefile targets**

```make
test:
	uv run pytest -q

# Render every polarization scene at quality Q (default from top of Makefile).
pol-all:
	uv run manim render projects/02_polarization/s1_wave.py S1Wave -q$(Q)
	uv run manim render projects/02_polarization/s2_transverse.py S2Transverse -q$(Q)
	uv run manim render projects/02_polarization/s3_coherence.py S3Coherence -q$(Q)
	uv run manim render projects/02_polarization/s4_phase.py S4Phase -q$(Q)
	uv run manim render projects/02_polarization/s5_amplitude.py S5Amplitude -q$(Q)
	uv run manim render projects/02_polarization/s6_depol.py S6Depolarization -q$(Q)
	uv run manim render projects/02_polarization/s7_poincare.py S7Poincare -q$(Q)
	uv run manim render projects/02_polarization/s8_faces.py S8Faces -q$(Q)
	uv run manim render projects/02_polarization/s9_unified.py S9Unified -q$(Q)
	uv run manim render projects/02_polarization/s10_frontier.py S10Frontier -q$(Q)
```

(Add `test` and `pol-all` to the `.PHONY` line.)

- [ ] **Step 3: Full render sanity pass**

Run: `make test` → expected: all pytest pass.
Run: `make pol-all Q=l` → expected: all 10 scenes render without error. Spot-check one frame from each.

- [ ] **Step 4: Commit**

```bash
git add projects/02_polarization/README.md Makefile
git commit -m "docs(pol): series README and render/test Makefile targets"
```

---

## Self-Review Notes (author)

- **Spec coverage:** S1–S10 map 1:1 to the spec's scene list (S8 carries the Fresnel–Arago laws-1&2 hook + three faces; S9 = J→W; S10 = frontier). Every `optics`/`em` component in the spec has a build task (Tasks 1–8). Conventions block copied verbatim into Global Constraints.
- **Known iteration points (not placeholders — flagged real work):** high-polish depth/glow (Task 4 helpers exist; scenes apply them during their VERIFY loops), and the S8 fringe transition (Task 16 Step 2 notes the fallback→Transform iteration). These are visual-refinement loops, not undefined behavior.
- **Type consistency:** `jones_to_coherence(jones, ensemble=None)`, `CovarianceCloud.from_coherence(plane, J, n, seed)`, `PoincareSphere.stokes_to_point(stokes, radius)`, `TwoBeamInterference.set_angles(a1,a2)` used consistently across tasks and scenes.
- **Risk:** `Arrow3D`/`Sphere` opacity in Manim 0.19 can be finicky; if `EMWave._arrows` is slow to render, reduce arrow count via `n` — noted in Task 5.
