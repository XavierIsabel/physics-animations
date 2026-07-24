# Polarization Series — Design Spec

**Date:** 2026-07-24
**Project folder:** `projects/02_polarization/`
**Status:** Approved arc, pending spec review → implementation plan

## Goal

A short animated series that builds the **statistical-optics** picture of light
polarization from scratch. The spine: *you can't watch the optical field, so you
characterize it statistically — those statistics have a shape, the shape has
meaning, and every state maps to one point on a sphere.*

Full statistical optics is covered, but spread across **7 short scenes** (one
clean idea each) so it never feels dense. Audience: physics-literate viewers
comfortable with vectors and complex numbers.

**Visual polish:** high — gradients/glow, depth cueing, deliberate camera
choreography, smooth easing.

## Physics conventions (fixed for the whole series)

Pinning these keeps every scene mutually consistent.

- **Geometry:** wave propagates along **+z**; transverse field lives in the
  (x, y) plane with `Ex` horizontal, `Ey` vertical.
- **Analytic signal / time convention:** `E(t) ∝ e^{−iωt}`.
- **Jones vector:** `E = (Ex, Ey)ᵀ` ∈ ℂ².
- **Coherence (correlation) matrix:** `J = ⟨E E†⟩`, i.e. `Jij = ⟨Ei Ej*⟩`.
  Hermitian, positive semi-definite.

  ```latex
  J = \begin{pmatrix} \langle E_x E_x^* \rangle & \langle E_x E_y^* \rangle \\
                      \langle E_y E_x^* \rangle & \langle E_y E_y^* \rangle \end{pmatrix}
  ```

- **Stokes parameters** (Born & Wolf convention, with `Jxy = ⟨Ex Ey*⟩`):
  - `S0 = Jxx + Jyy`
  - `S1 = Jxx − Jyy`
  - `S2 = 2 Re Jxy = Jxy + Jyx`
  - `S3 = 2 Im Jxy = i(Jyx − Jxy)`  (right-handed circular → +S3)
- **Degree of polarization:**
  `P = √(1 − 4·det J / (tr J)²) = √(S1² + S2² + S3²) / S0`, with `0 ≤ P ≤ 1`.
- **Poincaré sphere:** normalized `(s1,s2,s3) = (S1,S2,S3)/S0`, radius `P`.
  Surface (P=1) = fully polarized; center (P=0) = unpolarized. Equator = linear
  states, poles = circular.

## Story arc — 7 scenes

Each scene is a self-contained `Scene`/`ThreeDScene` subclass, renderable alone
or concatenated into the full film. Target ~15–30s each.

### S1 — *Light you can't watch* (`s1_wave.py` → `S1Wave`)
- 3D **E** (blue) and **B** (pink) travelling wave along +z, side-on camera.
- Label frequency ~5×10¹⁴ Hz. Ramp the animation speed up until the wave blurs
  into an untrackable smear.
- Beat: "No detector follows E(t). We only ever measure **averages**."

### S2 — *Just two numbers* (`s2_transverse.py` → `S2Transverse`)
- Camera rotates from side-on to **end-on** (looking down +z). The 3D wave
  collapses into a single **E** vector living in the (Ex, Ey) plane.
- Beat: the entire transverse field, at any instant, is just the pair (Ex, Ey).
  The tip traces a path as time advances.

### S3 — *Measure the statistics* (`s3_coherence.py` → `S3Coherence`)
- Because we only get averages, the field is described by **second moments**:
  ⟨|Ex|²⟩, ⟨|Ey|²⟩, ⟨Ex Ey*⟩. Assemble them into **J**.
- The E-tip scatters a cloud of samples in the (Ex, Ey) plane; its **covariance
  ellipse is J**. The coherence matrix *is* the measurable state of polarization.

### S4 — *Phase makes the shape* (`s4_phase.py` → `S4Phase`)
- Two perpendicular oscillations Ex, Ey; sweep relative phase δ.
  δ=0 → line, δ=90° (equal amplitude) → circle, general δ → ellipse.
- Tie it back: the **off-diagonal** `Jxy` is complex; its **argument = δ** (feeds
  S2, S3). Phase lives in the off-diagonal.

### S5 — *Amplitude makes the squeeze* (`s5_amplitude.py` → `S5Amplitude`)
- Unequal amplitudes stretch the ellipse along one axis ("squeezing" the light).
- Tie it back: the **diagonal** imbalance `Jxx − Jyy = S1` sets the elongation.

### S6 — *Polarized ↔ unpolarized* (`s6_depol.py` → `S6Depolarization`)
- Fully polarized: deterministic ellipse, cloud collapses onto a curve,
  `det J = 0`, `P = 1`.
- Unpolarized: relative phase randomizes over the averaging window → cloud
  becomes an isotropic blob, off-diagonals → 0, `J ∝ I`, `P = 0`.
- Show a partially polarized case in between; display `P` as a live readout.

### S7 — *The Poincaré sphere* (`s7_poincare.py` → `S7Poincare`)
- Map `J → (S0…S3)`. Plot the normalized Stokes vector as one point.
- Build the **Poincaré sphere**: linear states on the equator, circular at the
  poles, unpolarized at the center (radius = P). Drop in a few labeled example
  states. Payoff: every polarization state is one point on/in this sphere.

## Shared components (reused across scenes, live in `shared/`)

Building these once keeps the series DRY and lets future polarization videos
reuse them.

### `shared/optics.py` — pure math (numpy, no manim)
- `jones_to_coherence(jones, ensemble=None) -> 2x2 complex` — J from a Jones
  vector, or averaged over an ensemble of Jones vectors.
- `coherence_to_stokes(J) -> (S0,S1,S2,S3)`
- `degree_of_polarization(J) -> float`
- `polarization_ellipse(J) -> {semi_major, semi_minor, tilt}` — covariance
  ellipse geometry (eigen-decomposition of Re J for the fully polarized part).
- `sample_transverse_field(J, n, seed) -> (Ex[], Ey[])` — deterministic sample
  cloud consistent with J (seeded; **no** `Math.random`/`np.random` without a
  fixed seed, so renders are reproducible).

### `shared/em.py` — polarization/EM mobjects
- `EMWave` — 3D travelling-wave group: E-field arrows/curve (blue) + B-field
  curve (pink) along a propagation axis, driven by a phase `ValueTracker`.
  Used by S1–S2. Supports depth-cued opacity for polish.
- `TransverseField` — (Ex, Ey) 2D axes + instantaneous E vector + fading tip
  trace. Used S2–S6.
- `CovarianceCloud` — sample scatter + covariance ellipse built `from_coherence(J)`.
  Used S3–S6.
- `PoincareSphere` — sphere, S1/S2/S3 axes, `add_state(stokes, label)` plotting
  points on/inside by degree of polarization. Used S7.

### `shared/scenes.py` additions
- `Base3DScene(ThreeDScene)` — applies the shared background and provides camera
  helpers (`face_beam()` end-on, `side_view()`), mirroring `BaseScene`.

## Repo layout

```
projects/02_polarization/
├── README.md          # series synopsis + render order + concat instructions
├── s1_wave.py         # S1Wave
├── s2_transverse.py   # S2Transverse
├── s3_coherence.py    # S3Coherence
├── s4_phase.py        # S4Phase
├── s5_amplitude.py    # S5Amplitude
├── s6_depol.py        # S6Depolarization
└── s7_poincare.py     # S7Poincare

shared/
├── optics.py          # NEW — polarization math
├── em.py              # NEW — EMWave, TransverseField, CovarianceCloud, PoincareSphere
├── scenes.py          # + Base3DScene
├── theme.py           # (existing; may add depth-cue / glow helpers)
└── mobjects.py        # (existing)
```

## Polish approach

- Colors from `shared.theme`: E = `ACCENT_1` (blue), B = `ACCENT_3` (pink),
  highlights = `HIGHLIGHT` (amber). Consistent across scenes.
- Glow: layered strokes at decreasing opacity / increasing width behind primary
  strokes. Depth cueing: stroke opacity scaled by camera-facing depth.
- Motion: `rate_functions.smooth` / `ease_in_out_sine`; deliberate camera moves
  (the S1→S2 side-on→end-on rotation is the key narrative device).
- Titles/beats via `BaseScene`/`Base3DScene` helpers for a uniform look.

## Rendering & verification

- Iterate at low quality: `uv run manim render projects/02_polarization/sN_*.py <Class> -ql`.
- Verify each scene by extracting representative frames (ffmpeg) and inspecting
  them — check the wave, camera end-on transition, scatter/ellipse, sphere.
- Final passes at `-qh` (1080p).
- **Full-series concat:** a `make series` target / small ffmpeg concat step
  stitches S1…S7 into one `polarization.mp4` (added once individual scenes pass).

## Non-goals (this series)

- Quantum polarization / photon qubits (that's the earlier "spin/quantum" branch).
- Polarizers & Malus's law (a separate future video; the shared `EMWave` and
  `TransverseField` will be reused there).
- Real detector physics beyond the "too fast to measure" motivation.

## Open risks

- Manim's native 3D is flat; achieving "high polish" depth/glow needs manual
  layering and camera work — budget iteration time on S1 and S7 especially.
- `CovarianceCloud` must be seeded for reproducible renders.
- Keeping Stokes sign conventions consistent between `optics.py` and the
  on-screen labels — single source of truth is `optics.py`.
