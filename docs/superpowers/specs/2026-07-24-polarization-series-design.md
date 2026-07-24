# Polarization Series — Design Spec

**Date:** 2026-07-24
**Project folder:** `projects/02_polarization/`
**Status:** Approved arc, pending spec review → implementation plan

## Goal

A short animated series that builds the **statistical-optics** picture of light
polarization from scratch. The spine: *you can't watch the optical field, so you
characterize it statistically — those statistics have a shape, the shape has
meaning, and every state maps to one point on a sphere.*

Full statistical optics is covered, but spread across **11 short scenes** (one
clean idea each) so it never feels dense. The series runs from the single-point
coherence matrix **J** all the way to the modern **unified theory of coherence
and polarization** (Wolf, 2003) — via the Fresnel–Arago laws as the bridge, and
culminating in the key unifying insight: **polarization, temporal coherence, and
spatial coherence are all the same second-order correlation object**, sliced
along the component, time, and space axes respectively. Audience:
physics-literate viewers comfortable with vectors and complex numbers.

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
- **Master coherence tensor (the one object underlying everything):**
  `Γ_ij(r1, r2, τ) = ⟨Ei*(r1, t) Ej(r2, t+τ)⟩`. Polarization, temporal coherence,
  and spatial coherence are its **slices**:
  - freeze `r1=r2, τ=0`, keep indices → `J` (**polarization**).
  - fix a component, `r1=r2`, sweep `τ` → `Γ(τ)`, normalized
    `g⁽¹⁾(τ) = Γ(τ)/Γ(0)` (**temporal coherence**); width = coherence time
    `τ_c`; Fourier transform → power spectrum (Wiener–Khinchin).
  - fix a component, `τ=0`, sweep `r1,r2` → mutual intensity, normalized
    complex degree `μ(r1,r2)` (**spatial coherence**); width = coherence area;
    Fourier-related to source intensity distribution (van Cittert–Zernike).
  These interferometric links are used at **framing depth only** (named/motivated,
  not derived) — see Non-goals.
- **Cross-spectral density matrix (two-point generalization of J):**
  `W_ij(r1, r2, ω) = ⟨Ei*(r1, ω) Ej(r2, ω)⟩`, the space-frequency form of the
  coherence tensor. The single-point limit recovers the coherence matrix:
  `J(r, ω) = W(r, r, ω)`.
- **Spectral degree of coherence (Wolf):**
  `η(r1, r2, ω) = tr W(r1, r2, ω) / √[ tr W(r1,r1,ω) · tr W(r2,r2,ω) ]`.
- **Electromagnetic degree of coherence (Tervo–Setälä–Friberg):**
  `μ²(r1, r2, ω) = tr[ W†(r1,r2) W(r1,r2) ] / [ tr W(r1,r1) · tr W(r2,r2) ]`
  (Frobenius-norm normalization; differs from Wolf's η — this distinction is the
  subject of S10).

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

### S8 — *Fresnel–Arago laws* (`s8_fresnel_arago.py` → `S8FresnelArago`)
- Two-beam interference (Young-style) where the relative polarization of the two
  beams is varied. Walk the four laws:
  1. Orthogonally polarized beams → **no fringes**.
  2. Parallel polarized beams → **full fringes** (like ordinary light).
  3. Orthogonal components of *unpolarized* light, rotated parallel → still **no
     fringes** (no fixed phase relation).
  4. Those same orthogonal components taken from a *common linear* source → **do
     interfere** once realigned.
- Beat: interference visibility is gated by polarization ⇒ **coherence and
  polarization are not independent**. This is the bridge to the unified theory.

### S9 — *Three faces of one correlation* (`s9_faces.py` → `S9Faces`)
- The conceptual crown of the series. Present the master correlation
  `⟨Ei*(r1,t) Ej(r2,t+τ)⟩` and show that everything is a **slice** of it:
  - vary the **component** index (i,j) → **polarization** (the J from S3, recalled).
  - vary the **time** separation τ → **temporal coherence**: correlation decays
    over the coherence time τ_c; wide spectrum ↔ short τ_c (Wiener–Khinchin, named).
  - vary the **space** separation (r1,r2) → **spatial coherence**: fringe
    visibility falls with separation; small source ↔ wide coherence area
    (van Cittert–Zernike, named).
- Beat: polarization, temporal coherence, and spatial coherence are the **same
  statistical object** of the field — sliced along component, time, and space.
  Framing depth only (no interferometer derivations; see Non-goals).

### S10 — *The unified matrix: J → W* (`s10_unified.py` → `S10Unified`)
- Formalize S9's insight: the **cross-spectral density matrix**
  `W(r1, r2, ω) = ⟨E*(r1) Eᵀ(r2)⟩` (Wolf, 2003) holds all the slices at once.
- Show the reduction `J(r) = W(r, r)` — everything in S1–S7 is the single-point
  special case. Introduce Wolf's **spectral degree of coherence** η, and show the
  degree of polarization P(r) emerging from the single-point block W(r,r).
- Beat: one 2×2 matrix field unifies interference *and* polarization.

### S11 — *The modern frontier* (`s11_frontier.py` → `S11Frontier`) — conceptual
- Conceptual overview (light on formalism):
  - Two inequivalent "degrees of coherence": Wolf's η vs the electromagnetic
    degree μ (Tervo–Setälä–Friberg) — same field, different questions.
  - **Coherence–polarization nonseparability** ("classical entanglement",
    Eberly/Qian): the CP matrix factorizes like an entangled state, linking this
    classical theory to quantum-information language.
- Beat: the humble 2×2 correlation matrix we built in S3 is still an active
  research frontier. Series capstone.

*(Scene-number note: S9 `s9_faces.py`, S10 `s10_unified.py`, S11 `s11_frontier.py`.)*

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
- `temporal_g1(field_samples, tau) -> complex` — normalized temporal coherence
  g⁽¹⁾(τ) = ⟨E*(t)E(t+τ)⟩/⟨|E|²⟩, for the S9 temporal slice (framing).
- `spatial_mu(field_r1, field_r2) -> complex` — normalized spatial coherence
  (complex degree μ), for the S9 spatial slice (framing).
- `cross_spectral_density(fields_r1, fields_r2) -> 2x2 complex` — W(r1,r2,ω) from
  ensembles at two points; `W(r,r)` reduces to J (used S10).
- `wolf_degree_of_coherence(W12, W11, W22) -> complex` — Wolf's η (S10).
- `em_degree_of_coherence(W12, W11, W22) -> float` — Tervo–Setälä–Friberg μ (S11).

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
- `TwoBeamInterference` — Young-style two-source interference with per-beam
  polarization (arrow) and a fringe pattern whose visibility tracks the beams'
  polarization overlap. Used S8.
- `CorrelationSlices` — a diagram of the master correlation with three selectable
  slices (component / time / space) and their small companion plots (covariance
  ellipse, g⁽¹⁾(τ) decay, μ vs separation). Used S9.
- `MatrixField` — a lightweight visual of the two-point W(r1,r2) as a 2×2 matrix
  attached to a pair of points, with the `J = W(r,r)` collapse animation. Used S10.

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
├── s7_poincare.py     # S7Poincare
├── s8_fresnel_arago.py# S8FresnelArago
├── s9_faces.py        # S9Faces  (three faces of one correlation)
├── s10_unified.py     # S10Unified  (J → W)
└── s11_frontier.py    # S11Frontier

shared/
├── optics.py          # NEW — polarization & coherence math (J, Stokes, W, η, μ, g1)
├── em.py              # NEW — EMWave, TransverseField, CovarianceCloud, PoincareSphere,
│                      #        TwoBeamInterference, CorrelationSlices, MatrixField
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
  stitches S1…S11 into one `polarization.mp4` (added once individual scenes pass).

## Non-goals (this series)

- Quantum polarization / photon qubits (that's the earlier "spin/quantum" branch).
- Polarizers & Malus's law (a separate future video; the shared `EMWave` and
  `TransverseField` will be reused there).
- Real detector physics beyond the "too fast to measure" motivation.
- **Full temporal/spatial coherence** (Michelson & Young interferometers,
  Wiener–Khinchin and van Cittert–Zernike derivations). S9 introduces them only
  as *slices* of the master correlation at framing depth; the full treatment is a
  **future companion series** that will reuse `optics.temporal_g1`,
  `optics.spatial_mu`, and the shared mobjects.
- Deep frontier formalism in S11 (kept conceptual by choice). Rigorous treatment
  of classical entanglement, intrinsic degrees of coherence (Réfrégier–Goudail),
  and the η-vs-μ debate is a **future extension**, noted here so the shared
  `optics.py` primitives (`wolf_degree_of_coherence`, `em_degree_of_coherence`)
  are already in place to support it.

## References (for physical accuracy)

- E. Wolf, *Unified theory of coherence and polarization of random
  electromagnetic beams*, Phys. Lett. A **312**, 263 (2003).
- E. Wolf, *Introduction to the Theory of Coherence and Polarization of Light*,
  Cambridge (2007).
- J. Tervo, T. Setälä, A. Friberg, *Degree of coherence for electromagnetic
  fields*, Opt. Express **11**, 1137 (2003).
- Born & Wolf, *Principles of Optics* — Stokes/coherence-matrix conventions.
- L. Mandel & E. Wolf, *Optical Coherence and Quantum Optics*, Cambridge (1995)
  — coherence tensor, Wiener–Khinchin, van Cittert–Zernike (S9 slices).
- X.-F. Qian & J. Eberly, *Entanglement and classical polarization states*,
  Opt. Lett. **36**, 4110 (2011) — coherence–polarization nonseparability.

## Open risks

- Manim's native 3D is flat; achieving "high polish" depth/glow needs manual
  layering and camera work — budget iteration time on S1 and S7 especially.
- `CovarianceCloud` must be seeded for reproducible renders.
- Keeping Stokes sign conventions consistent between `optics.py` and the
  on-screen labels — single source of truth is `optics.py`.
