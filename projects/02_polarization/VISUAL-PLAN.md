# Visual redesign plan — make each scene *show* the idea

The storyline (SCRIPT.md) is locked. This plan replaces equation-dumps and
text-lists with real visuals. Status tracked here so the work can resume cleanly.

## Keep (already visual) — small enhancements only
- **S1 wave** ✅ — 3D wave blurring. *Enhanced:* ends on a detector panel reading
  a single steady `I = 1.00`.
- **S3 phasors** ✅ — *Enhanced:* two rotating phasor dials (Eₓ, E_y) drive the
  field vector; each drops a line onto the real axis so the projection *is* the
  component. `E=Eₓx̂+E_yŷ` dropped.
- **S5 drift** ✅ — **recut as a journey through tissue.** Everything hangs off one
  depth axis: marker walks the slab, the ellipse rides above it deforming
  *continuously* (no flashing) and leaving faded ghosts, `P(z)` plotted live
  below. Fixes "what is linked to what" — cause, effect and measure now share
  an axis. Drift walks the **Stokes direction**; see the physics note below.
- **S6 phase** ✅ — smooth morphing ellipse. keep.
- **S7 amplitude** ✅ — rotating line. keep.
- **S8 Poincaré** ✅ — *Enhanced:* one live point driven by (phase, amplitude, P):
  equator→pole (S6), around the equator (S7), then pulled inward (S5).

## Reworks (fall flat → real visuals)
- **S4 energy** — ✅ DONE. Geometric `(a+b)²` square: a²(blue) · b²(green) · two
  a·b(amber) = the correlation as a measurable area; analyzer rotates → cross-term
  area grows.
- **S2 why-E** — DONE (driven electron; renders, not yet frame-reviewed/paced). **Driven electron:** E shoves a charge back and forth
  (big); magnetic `v×B` force = tiny perpendicular twitch → "matter feels E". Then
  B as E's locked 90° twin ("same info — plane wave"); a quick Faraday-rotation
  vignette (ellipse rotating through a medium) for the μ-tensor caveat. Minimal
  equations.
- **S9 three faces** — ✅ DONE. Fresnel–Arago hook kept; the text-box slices are
  replaced by three live panels driven by the master correlation's own knobs
  (each lights up in the equation as its panel plays): component→morphing
  ellipse; τ→two wavetrains sliding apart, fringes washing out; r₁,r₂→two slits
  separating, visibility falling off (van Cittert–Zernike).
- **S10 unified-W** — ✅ DONE. Two points ride the beam joined by a correlation
  link whose brightness tracks η (live, 0.10→1.00); the 2×2 W rides above the
  pair; sliding r₂→r₁ folds the link to a point and W becomes J.
- **S11 conclusion** — ✅ DONE. Eight thumbnails replay one beat each, then
  collapse inward as ⟨Eᵢ*Eⱼ⟩ writes in. Laid out 4×2, not on a ring: on a ring
  the diagonal cells sit close enough that each caption lands on its
  neighbour's icon.

## As a whole
The correlation ⟨Eᵢ*Eⱼ⟩ recurs as ONE object: an *area* (S4), a *cloud* (S5), a
*link* (S10) — paid off by the S11 montage.

## Is depolarization continuous? (S5)
Both, at different levels — and the scene shows the split. The **ensemble
average** `P(z)` is smooth: propagation obeys a linear transfer equation, so
nothing about it can make P jump. A **single realization** is not: each
scattering event kicks the state discontinuously. Genuine discontinuities in P
come from interfaces and optical elements — a Fresnel boundary, a waveplate, a
polarizer (which snaps P to 1) — i.e. from *space*, not from propagation. And
P need not be monotonic: Mie scattering's "polarization memory" lets circular
outlive linear, and some media repolarize light.

## Physics note (S5) — why the drift had to change
Drifting only the ellipse's *orientation* can never depolarize: rotating an
ellipse never changes its handedness, so the orientation-averaged J keeps its
circular component and P is pinned at 2ab/(a²+b²) — 0.72 for the axes used —
no matter how long it runs. Real depolarization scrambles shape and handedness
too, so the drift walks the state's **Stokes direction** over the Poincaré
sphere. P is computed from the accumulated J, so the readout is the honest
number rather than a scripted countdown.

## Remaining: pacing (visuals are all done)
All 11 scenes render and stitch (`make series` → `media/polarization.mp4`), but
every scene runs short of its SCRIPT.md target — total **3 m 49 s vs ≈ 8 m 55 s**.
Each beat needs holding long enough to read *and* voice over. Measured at `-ql`:

| Scene | Actual | Target | | Scene | Actual | Target |
|------:|-------:|-------:|-|------:|-------:|-------:|
| S1 | 15.3 s | 35 s | | S7 | 8.1 s | 35 s |
| S2 | 16.7 s | 50 s | | S8 | 25.8 s | 40 s |
| S3 | 20.4 s | 50 s | | S9 | 39.2 s | 60 s |
| S4 | 9.7 s | 55 s | | S10 | 28.7 s | 45 s |
| S5 | 18.9 s | 55 s | | S11 | 33.5 s | 50 s |
| S6 | 12.5 s | 40 s | | | | |

Worst offenders (S4, S7, S6, S2) are the ones still closest to a single held
beat — they need extra intermediate beats, not just longer `wait()`s.
