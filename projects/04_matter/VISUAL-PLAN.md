# Episode 2 visual plan — make each scene *show* the mechanism

> Part of a four-episode series; the plan is `SERIES-PLAN.md` at the repo root,
> the story and narration are in `SCRIPT.md` beside this file.
> **Status: COMPLETE. All 14 scenes built, verified and paced (13 min 46 s).**

## Status

| # | Scene | Visual | Status |
|--:|------:|--------|--------|
| 1 | S1 slow | lattice of charges, wavelets at c, running sum lags | **done** |
| 2 | S2 reflection | same charges, backward family sums | **done** |
| 3 | S3 anisotropy | charge in an elliptical well; response ≠ push | **done** |
| 4 | S4 null | `sin²Θ` lobes, orbiting observer, brightness → 0 | **done** |
| 5 | S5 sky | sun, molecule, observer at 90°, one axis aimed at you | **done** |
| 6 | S6 prefers | interface, two dipole families, DOP climbing | **done** |
| 7 | S7 Brewster | right-angle marker; dipole arrow meets reflected ray | **done** |
| 8 | S8 wave plate | two responses, same size different lag; ellipse morphs | **done** |
| 9 | S9 polarizer | picket fence shown then demolished; wire grid | **done** |
| 10 | S10 milk | two slabs: one geometry vs an ensemble | **done** |
| 11 | S11 damaged? | fan of sharp ellipses; only the average goes soft | **done** |
| 12 | S12 Jones | Ep 1's sphere: rigid rotation, then a slide | **done** |
| 13 | S13 Mueller | surface stays a surface; then the ball contracts | **done** |
| 14 | S14 recap | montage in play order → one driven charge | **done** |

## The visual through-line

One image recurs and must look the same every time it appears: **a charge being
driven, and radiating.** It is the whole episode. S1 builds it, S2 turns it
round, S3 makes it anisotropic, S4 gives it a null, S5 to S9 are consequences,
and S14 collapses everything back onto it. If a scene cannot be traced to that
picture, it does not belong in this episode.

Episode 1's recurring object was the correlation `<Eᵢ*Eⱼ>` as an area, a cloud
and a link. Episode 2's is the driven charge. They meet in S12 and S13, where
the correlation matrix from Ep 1 turns out to be what the driven charges act on.

## Colour, carried from Episode 1

E blue (`ACCENT_1`), B pink (`ACCENT_3`), analyzer/polarizer purple
(`ACCENT_5`), the measured or highlighted quantity amber (`HIGHLIGHT`),
depolarization and impossibility results red (`NEGATIVE`). New for this
episode: **radiated wavelets** need their own colour distinct from the incident
beam, or the sum in S1 will be unreadable; `ACCENT_2` (green) is free.

## Callbacks that must match what Episode 1 actually showed

Verify these against the built scenes before using them, not against memory:

- **S12/S13 reuse the Poincaré sphere** from `02_polarization/s8_poincare.py`.
  Same radius, same axis-label placement (labels on the negative S1/S2 ends,
  which exists because states plotted on the positive ends collide with them).
- **S13 replays the tissue journey** from `s5_drift.py`. Ep 1's verified figure
  is P falling from 1 to **0.06**; quote that number, not a paraphrase.
- **S8 quotes Ep 1's S6**, "relative phase sets the shape of the ellipse". The
  viewer has watched that exact beat.
- **S13's Mueller matrix acts on the four energies from Ep 1's S4b.** That scene
  ends on exactly the object S13 needs, so the visual should be recognisable.

## Physics already verified (numbers are safe to put on screen)

Checked numerically while scripting; see the script notes for context.

- **Brewster, air to glass:** `θ_B = 56.31°`, `θ_t = 33.69°`, sum `90.0000°`.
  Transmitted ray `(0.5547, −0.8321)`, in-plane dipole axis `(0.8321, 0.5547)`,
  reflected ray `(0.8321, 0.5547)` — the same vector to 1e-6. `r_p = 6.7e-17`,
  `r_s = −0.3846`.
- **Reflected DOP from unpolarized input:** 0.094 / 0.392 / 0.832 / 1.000 /
  0.752 / 0.195 at 15° / 30° / 45° / 56.31° / 70° / 85°. **Not monotonic**: it
  peaks at Brewster and falls toward grazing.
- **Thin-slab phase:** the added field is `−i(n−1)(ω/c)Δz` times the driver.
  Against the exact exponential the error is 3.6e-4 at 5 nm, 5.7e-3 at 20 nm,
  9.1e-2 at 80 nm, so do not draw the "thin" slab thick. Lag over 1 μm of glass
  is 5.334 rad.
- **Quarter-wave thickness at 589 nm:** calcite 0.86 μm, quartz 16.18 μm. Use
  quartz if a number goes on screen.
- **Rayleigh at 90°:** DOP exactly 1.000 for an ideal dipole; the real sky peaks
  at 0.75 to 0.80. Say "strongly", never "perfectly".
- **Retarder is a rotation, diattenuator is a slide, both keep `|S| = 1.0000`.**
  This is the setup for S13 and must be visible on screen.
- **A Jones matrix cannot depolarize:** `max |P − 1| = 3.3e-15` over 4000 random
  Jones matrices on random pure states. Exact, not approximate.
- **Depolarization by ensemble:** P = 1.000, 0.807, 0.653, 0.431, 0.288, 0.156,
  0.068 after 0, 1, 2, 4, 6, 9, 12 events, from Ep 1's model.

## Traps specific to this episode

- **Never say or draw "absorbed and re-emitted"** for refraction. That is the
  relay picture; it would randomize phase and direction and destroy the beam.
  S1 must show forced scattering coherent with the driver.
- **The wire-grid transmission axis is perpendicular to the wires.** The picket
  fence intuition gives the opposite answer. S9 exists to demolish it, so
  getting it backwards would be the worst possible error in the episode.
- **S10 and S11 must draw individual sharp ellipses**, never one blurry one.
  The entire point of S11 is that each realization stays at P = 1 and only the
  average is soft. A blurry single ellipse asserts the opposite.
- **The dipole null is exact.** S4's "nothing" is literal, and S7 depends on it;
  drawing a small residual lobe on axis would quietly break Brewster.
- **S6's DOP sweep must continue past Brewster** so the fall-off is visible.
  Stopping at the peak implies DOP rises monotonically with angle.
- Ep 1's Manim traps all still apply: guard zero-length `DashedLine`/`Arrow` at
  sinusoid zero crossings, `clear_updaters()` before animating `always_redraw`
  groups, derive animated targets from `run_time`, and remember that
  `Mobject.width` lies for `NumberPlane`. Cross-fade text, never `Transform` it.

## Open questions for the build

- **S1 is the riskiest scene in the episode** and `SERIES-PLAN.md` already flags
  it. The wavelets-summing-to-a-lagged-wave animation either works or it does
  not. Fallback named in the plan: keep the mechanism qualitative and lean on
  the sphere geometry later, but do *not* retreat to a formalism-first telling.
  Build S1 first, before committing to the rest.
- **Runtime.** The 14 scenes came out at 13:46 against the plan's 18 to 20
  minutes, within a second of the scripted 13:47. Three candidate extra
  questions are ranked at the end of `SCRIPT.md` if the episode wants length:
  total internal reflection making circular light, why a metal mirror barely
  polarizes, and dispersion. The first two fit the through-line.

## What went wrong while building, and why the fixes are right

Kept for the same reason as Episode 1's audit section: every one of these
rendered perfectly and was caught only by looking at frames.

- **S2's backward wavelets never appeared.** The front tracker was left static
  and the arcs' radii are front-relative, so every one was culled. The real
  error was conceptual: `radius = front - source` only means anything DURING a
  sweep, and I had written a steady state. Rebuilt as the switch-on transient,
  which also makes the reflected beam's leading edge fall out correctly.
- **S1's wavelets were unreadable at ±40°.** An arc that narrow is nearly
  straight, so the family read as vertical dashes hugging the front line. ±60°
  curves visibly. Radiating three chosen charges also left the screen empty for
  most of the sweep; every charge radiates now, so a whole column shares a
  radius and their common tangent is the front.
- **Coincident curves read as one curve.** Hit twice: S8's fast and slow
  responses at zero delay, exactly as Ep 1's S4b hit it. Dashed overlay plus an
  explicit `z_index` both times.
- **Panel headings collide with the caption band.** Hit in S5, S10 and S11.
  S11 now carries the clearance as a named constant.
- **Things that are not text are invisible to the auditor.** S1's slab band,
  S4's orbiting observer marker, S6's reflected ray and S12's S3 axis label all
  ran into captions without being flagged. Arrows, dots and rays are not `Text`.
- **Clearing the auditor is not the same as clearing the eye.** S5's drive
  labels were flagged, moved, and then sat just far enough apart to pass while
  still plainly colliding. S7's readout and disc caption overlapped by 0.02
  units, under the threshold and clearly touching.
