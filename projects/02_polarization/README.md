# Polarization Series

A 10-scene Manim series that builds the **statistical-optics** picture of
light polarization from scratch: you can't watch the optical field directly,
so you characterize it by its second-order statistics — the coherence matrix
**J**. That matrix's shape encodes everything (linear/circular/elliptical,
degree of polarization), maps onto a single point on the **Poincaré sphere**,
and turns out to be one slice of a more general object, the cross-spectral
density matrix **W**, that also governs temporal and spatial coherence. The
arc runs from "light is too fast to watch" (S1) to the modern research
frontier of coherence–polarization nonseparability (S10).

See the full design spec for conventions, physics background, and shared
component design:
[`docs/superpowers/specs/2026-07-24-polarization-series-design.md`](../../docs/superpowers/specs/2026-07-24-polarization-series-design.md)

## Scenes

| # | File | Class | Idea |
|---|------|-------|------|
| S1 | `s1_wave.py` | `S1Wave` | Light is a 3D travelling EM wave, too fast to track — you only ever measure averages. |
| S2 | `s2_transverse.py` | `S2Transverse` | Camera rotates end-on: the transverse field at any instant is just the pair (Ex, Ey). |
| S3 | `s3_coherence.py` | `S3Coherence` | The measurable statistics are second moments, assembled into the coherence matrix J — its covariance ellipse *is* the polarization state. |
| S4 | `s4_phase.py` | `S4Phase` | Sweeping the relative phase δ between Ex, Ey morphs line → ellipse → circle; δ lives in the off-diagonal (complex) entry of J. |
| S5 | `s5_amplitude.py` | `S5Amplitude` | Unequal amplitudes squeeze the ellipse; the diagonal imbalance Jxx − Jyy = S1 sets the elongation. |
| S6 | `s6_depol.py` | `S6Depolarization` | Fully polarized (deterministic ellipse, P=1) vs. unpolarized (isotropic blob, P=0), with a live degree-of-polarization readout. |
| S7 | `s7_poincare.py` | `S7Poincare` | J → Stokes parameters → one point on the Poincaré sphere; linear on the equator, circular at the poles, unpolarized at the center. |
| S8 | `s8_faces.py` | `S8Faces` | Fresnel–Arago cold open (laws 1 & 2: parallel beams fringe, perpendicular don't), then the reveal — polarization, temporal coherence, and spatial coherence are all slices of one master correlation. |
| S9 | `s9_unified.py` | `S9Unified` | Formalizes S8: the cross-spectral density matrix W(r1, r2, ω) generalizes J; the single-point limit J(r) = W(r, r) recovers everything from S1–S7. |
| S10 | `s10_frontier.py` | `S10Frontier` | Conceptual capstone: Wolf's η vs. the electromagnetic degree μ, and coherence–polarization nonseparability ("classical entanglement") as an active research frontier. |

## Rendering

From the repo root, render any scene individually at low quality:

```bash
uv run manim render projects/02_polarization/s1_wave.py S1Wave -ql
uv run manim render projects/02_polarization/s2_transverse.py S2Transverse -ql
uv run manim render projects/02_polarization/s3_coherence.py S3Coherence -ql
uv run manim render projects/02_polarization/s4_phase.py S4Phase -ql
uv run manim render projects/02_polarization/s5_amplitude.py S5Amplitude -ql
uv run manim render projects/02_polarization/s6_depol.py S6Depolarization -ql
uv run manim render projects/02_polarization/s7_poincare.py S7Poincare -ql
uv run manim render projects/02_polarization/s8_faces.py S8Faces -ql
uv run manim render projects/02_polarization/s9_unified.py S9Unified -ql
uv run manim render projects/02_polarization/s10_frontier.py S10Frontier -ql
```

Or render all ten at once via the Makefile (quality from `Q`, default `l`):

```bash
make pol-all           # low quality (-ql)
make pol-all Q=h       # 1080p
```

**Full stitched film** — render all ten and concatenate them, in order, into a
single video at `media/polarization.mp4`:

```bash
make series            # low quality
make series Q=h        # 1080p
```

Add `-p` to any individual `manim render` command to open the result after
rendering, or use `make preview SCENE=... CLASS=...` (see the top-level
`Makefile`/`README.md`).

## Tests

`shared/optics.py` (the pure-math layer these scenes are built on) has unit
tests under `tests/`. Run them with:

```bash
make test               # uv run pytest -q
```
