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

## Ep 1 — What can we know about light? (~9 min 25 s)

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
9:25. The estimate was optimistic, not the scenes thin: both are paced from
their own word counts. Adding length means adding a *question*, not holds.

---

## Ep 2 — What does matter actually do to light? (~18–20 min)

*One idea: there is only one mechanism — charges get driven, and driven charges
radiate. Everything else follows.*

Status: **not started.**

The question chain, in order:

1. **What actually happens when light hits glass?** Nothing bounces. The field
   drives the charges, the charges re-radiate, and the "reflected" and
   "transmitted" beams are the interference of the original wave with
   everything those charges emit. (Ewald–Oseen, told physically.)
2. **If matter only makes charges wiggle, why does the polarization change?**
   Because a charge is not free to wiggle equally in every direction. The
   response is direction-dependent. This is the origin of everything below.
3. **Why does a reflection prefer one polarization?** Because a wiggling charge
   radiates *nothing along its own axis*. Look where the driven dipoles point
   and there is nothing to see.
4. **Is there an angle where that null is exact?** Brewster — a geometry
   result, not an algebra result. Sunglasses: one sentence, then move on.
5. **Why do other materials reshape the ellipse instead of filtering it?**
   Because the response can differ in *timing* as well as strength. A delay
   that depends on direction changes the relative phase, so the ellipse changes
   shape. (Birefringence, from binding anisotropy.)
6. **Why does light lose its polarization in milk but not in glass?** In glass
   every scatterer sees the same geometry, so re-radiation adds coherently and
   the state survives. In tissue each event has its own random geometry: an
   *ensemble* of different transformations.
7. **So is depolarized light damaged?** No. No energy is lost. Polarization was
   a *correlation* (Ep 1); depolarization spreads that correlation across an
   ensemble, and some of it can be recovered.
8. **Can we bookkeep all this?** *Now* the matrices: Jones for one fixed
   geometry, Mueller when you must average over an ensemble. On the sphere:
   retarders rotate it, diattenuators pull states toward a point, and
   depolarization shrinks the ball — which no map of the surface can do. That
   impossibility is what forces Mueller.

Callbacks to set up: reuse the Poincaré sphere from Ep 1 as the continuity
device; re-explain `s5_drift`'s tissue journey as the ball contracting.

---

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

- **Ep 2 is the longest and most mechanism-heavy.** If the re-radiation picture
  proves hard to animate, the fallback is to keep the mechanism qualitative and
  lean harder on the sphere geometry — but do not retreat to a formalism-first
  telling.
- **Ep 3 is the most likely to be thin.** If it will not fill 12 minutes
  honestly, fold chirality and Faraday into Ep 2 as its final act rather than
  padding.
