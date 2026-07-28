# Polarization of light — series plan

Four episodes. Each answers one question, completely. 10–20 min each; length is
set by the subject being finished, not by a target runtime.

> **Read `.claude/skills/physics-video/SKILL.md` before building any of this.**
> It holds the house style, the verification gate, the Manim traps and the
> physics-rigor checklist. This file holds only the *content* plan.

---

## The framing principle (this is the important part)

Every episode is built **bottom-up from a physical question**, never top-down
from a formalism. The test for a good question:

> Would a researcher ask this while trying to *understand the world*, or only
> while trying to *organize the mathematics*?

"What is the most general linear map on a 2-vector?" fails the test: it is a
question about the formalism. "If matter only makes charges wiggle, why does
the polarization change at all?" passes: it is about the world.

**Formalism arrives last, as bookkeeping for something already understood.**
Episode 1 works because the coherence matrix and the Stokes parameters appear
only *after* the measurement problem is understood. Episode 2 must do the same
with Jones and Mueller matrices, and Episode 3 with the tensors.

**Each construct should be forced by an obstruction.** Episode 1's spine:

```
can't watch E(t)  →  can only measure time-averaged energy
                  →  orthogonal components have NO cross term
                  →  so you must project  (the polarizer, forced)
                  →  what survives is a correlation
                  →  correlations form J  →  Stokes, P, the sphere
```

Nothing is introduced; everything is cornered into existence. Episode 2 has the
same shape, with an impossibility result doing the work (a Jones matrix cannot
depolarize, yet we watched light depolarize).

**Avoid worn hooks.** Polarized sunglasses are a one-sentence corollary of
Brewster, not a framing device.

---

## Ep 1 — What can we know about light? (~9 min 32 s)

*One idea: a polarization state is two phasors, and every representation is a
way of writing that down.*

Status: **COMPLETE** (`projects/02_polarization/`). All 12 scenes built,
audited, frame-checked and paced. The restructure is done.

| # | Question | Scene |
|---|---|---|
| 1 | What is light? | `s1_wave` |
| 2 | Why do we measure polarization? | `s1b_definition` |
| 3 | Both E and B have a polarization, so why track E? | `s2_why_electric` |
| 4 | How do we model polarization? | `s3_phasors` |
| 5 | What does the phase control? | `s6_phase` |
| 6 | What does the amplitude control? | `s7_amplitude` |
| 7 | What shape does the field actually trace? | `s7b_ellipse` ✅ |
| 8 | How do we measure polarization? | `s4_energy` |
| 9 | How many numbers pin a state down? | `s4b_stokes` ✅ |
| 10 | What happens to polarization with matter? | `s5_drift` |
| 11 | What is the Poincaré sphere? | `s8_poincare` |
| 12 | What did we learn? + teaser to Ep 2 | `s11_conclusion` |

Play order is that table, top to bottom, and is deliberately not numerical:
scenes keep their build numbers so the cross-references in `SCRIPT.md`,
`VISUAL-PLAN.md`, the `Makefile` and `scripts/build_series.sh` stay valid.

### How the two new scenes were forced

**S7b, the ellipse**, is built on an impossibility rather than a definition.
Two perpendicular sinusoids can trace the whole Lissajous zoo, but only at
*different* frequencies; one wave means one frequency, and the conic's
discriminant is then negative for every phase and amplitude. An ellipse is the
only shape available. It ends on the one thing a frozen ellipse cannot show:
which way round the field goes.

**S4b, the Stokes parameters**, picks that up directly. Counting measurements
hits a wall: a linear polarizer reads exactly S₀/2 from circular light *and*
from unpolarized light at every angle, so S₀, S₁ and S₂ agree exactly on two
plainly different states. A fourth measurement is forced, not introduced, and
it is forced by precisely the quantity S7b left dangling. Only afterwards do
the four readings become J and P.

**On the runtime.** This plan estimated ~13 min for Episode 1; it came out at
9:32. The estimate was optimistic, not the scenes thin: both are paced from
their own word counts. Adding length means adding a *question*, not holds.

---

## Ep 2 — What does matter actually do to light? (13 min 46 s)

*One idea: there is only one mechanism — charges get driven, and driven charges
radiate. Everything else follows.*

Status: **COMPLETE** (`projects/04_matter/`). All 14 scenes built, audited,
frame-checked and paced.
Directory numbers are creation order, not episode order.

The chain below is the scripted one. It is the eight questions this plan
originally listed, with two added during scripting because the chain had real
gaps: the sky (a single scatterer paying off the dipole null before the harder
surface case) and the polarizer (the mechanism for diattenuation, without which
"rotate or pull" explains only the rotate).

| # | Question | Target |
|---|---|---:|
| 1 | Why does light slow down in glass? | 64 s |
| 2 | So where does the reflection come from? | 43 s |
| 3 | If matter only makes charges wiggle, why does the polarization change? | 63 s |
| 4 | Which way does a wiggling charge not radiate? | 55 s |
| 5 | Why does the sky come out polarized? | 53 s |
| 6 | Why does a reflection prefer one polarization? | 60 s |
| 7 | Is there an angle where the null is exact? | 56 s |
| 8 | Why do some materials reshape the ellipse instead of filtering it? | 61 s |
| 9 | Why does a polarizer absorb the other half? | 66 s |
| 10 | Why does light lose its polarization in milk but not in glass? | 63 s |
| 11 | So is depolarized light damaged? | 54 s |
| 12 | Can one matrix hold all of this? | 61 s |
| 13 | Why isn't one matrix enough? | 76 s |
| 14 | What did we learn? + teaser to Ep 3 | 52 s |

The impossibility that does the work: **a Jones matrix cannot depolarize.** A
pure J has rank 1, so `M J M†` has rank at most 1 and P stays exactly 1
(verified to 3.3e-15 over 4000 random Jones matrices). Rotations and
diattenuations both keep the point on the *surface* of the sphere. Yet Ep 1
watched P fall from 1 to 0.06 in tissue. Nothing on the surface can do that,
which is what forces Mueller.

Callbacks set up: the Poincaré sphere from Ep 1 returns as the continuity
device in S12 and S13; `s5_drift`'s tissue journey is re-explained as the ball
contracting; S8 quotes Ep 1's "relative phase sets the shape".

**On the runtime.** This plan estimated 18 to 20 minutes and the honest script
comes to ~13:45, the same over-estimate as Ep 1 (13 planned, 9:32 built). Three
further questions are ranked at the end of `SCRIPT.md` if the episode wants
length: total internal reflection making circular light, why a metal mirror
barely polarizes, and dispersion. The first two fit the through-line; the third
is not about polarization and would be the first to cut.

## Ep 3 — When does matter tell left from right? (~12–15 min)

*One idea: anisotropy explains linear birefringence, but handedness is a
different question — it is about broken symmetry.*

Status: **not started.**

1. Anisotropy gave us retarders and diattenuators. But some materials treat
   left- and right-circular light differently. **Why should nature have a
   handedness at all?**
2. Chiral molecules: a helix is not its mirror image. Sugar solutions rotate
   the plane of polarization; the rotation direction is a property of the
   molecule, not the geometry of the experiment.
3. Circular birefringence as the clean way to say it: left and right circular
   are the eigenstates, with different indices.
4. **Faraday rotation**: a magnetic field *imposes* a handedness on a medium
   that had none, and breaks time-reversal symmetry. This pays off the debt
   from Ep 1's S2, which promised that magnetic polarization is genuinely
   valuable but harder to get at.
5. Why it matters: optical isolators, magnetometry, measuring sugar.

The conceptual boundary with Ep 2 is real, not editorial: Ep 2 is about
*direction*, Ep 3 is about *sense of rotation*.

---

## Ep 4 — Polarization is one face of coherence (~14 min)

*One idea: polarization is coherence at a single point.*

Status: **two scenes already built**, in `projects/03_coherence/`:
`s1_faces.py` (`S1Faces`) and `s6_unified.py` (`S6Unified`). Numbering follows
the chain below and is deliberately gapped — scenes 2–4 and 7 are still to
build and slot into the gaps, so nothing has to be renumbered later.

1. **A clue that does not fit**: interfere two beams. Parallel polarizations
   give fringes, perpendicular give none (Fresnel–Arago). Polarization is
   secretly controlling interference — why? — *built* (`s1_faces`).
2. Because interference is a correlation too. What is coherence?
3. **Temporal coherence**: how long does the wave stay in step with itself?
   Coherence time, and its link to the spectrum.
4. **Spatial coherence**: two points, van Cittert–Zernike.
5. The master correlation with three knobs: component, delay, separation —
   *built* (the three panels of `s1_faces`).
6. **The cross-spectral density W**: let each entry connect two points —
   *built* (`s6_unified`). Wolf's η, and `J = W(r,r)`.
7. Why it matters: speckle, imaging resolution, interferometry.

---

## Why this order

- Ep 1 is about **epistemic access**; Ep 2 about **mechanism**; Ep 3 about
  **symmetry**; Ep 4 about **unification**. Each is a different kind of
  question, so no episode is a longer version of another.
- Coherence goes last because `W` generalizes `J`, so `J` must be solid first,
  and because "it was all one thing" is a stronger ending than a middle
  chapter. It also lets Ep 2's depolarization be reused as *lost coherence*.
- Brewster is explained twice from different directions (Ep 2 geometry, Ep 3
  dipole radiation), which is a feature.

## Open risks

- **Ep 2's opener is the riskiest scene in the series.** S1 has to show
  wavelets summing to a progressively lagged wave, and it either works or it
  does not. Build S1 before committing to the rest. Fallback unchanged: keep
  the mechanism qualitative and lean harder on the sphere geometry, but do not
  retreat to a formalism-first telling.
- **Both episodes so far have come in well under their planned runtime** (Ep 1:
  13 planned, 9:32 built; Ep 2: 18-20 planned, 13:45 scripted). The estimates
  are optimistic, not the content thin. Treat the Ep 3 and Ep 4 figures below
  as similarly soft, and add questions rather than holds if length is wanted.
- **Ep 3 is the most likely to be thin.** If it will not fill 12 minutes
  honestly, fold chirality and Faraday into Ep 2 as its final act rather than
  padding.
