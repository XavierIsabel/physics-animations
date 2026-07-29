# Reading Matter with Light — series plan

A series about how light carries information about matter, and how you get it
out. Molecular sensing, spectroscopy, imaging.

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
The coherence matrix and the Stokes parameters appear only *after* the
measurement problem is understood; Jones and Mueller only after depolarization
is; the SNR equation only after the three noise regimes are.

**Each construct should be forced by an obstruction.** Nothing is introduced;
everything is cornered into existence. Look for the impossibility result that
does the work.

**Avoid worn hooks.** Polarized sunglasses are a one-sentence corollary of
Brewster, not a framing device.

---

## How the series is arranged

Every optical measurement is the same chain, and each **strand** owns one link
in it:

```
light is prepared → it meets matter → it is collected → it becomes a number → it becomes a claim
    STRAND I           STRAND II            STRAND III                          STRAND IV
```

This is a spine at the series level, the same way each episode has one. Each
strand asks a different *kind* of question, so no episode is a longer version of
another.

Every episode carries two names:

- a **handle** — two or three words, the sayable name for a title card,
  thumbnail or playlist entry;
- a **question title** — what the episode actually answers, which is what gives
  its scenes their spine.

| Strand | The question it owns | Ep | Handle | Question title | Directory | Status |
|---|---|---|---|---|---|---|
| **I. The Signal** | What is the light carrying? | I·1 | **The State** | What can we know about light? | `02_polarization` | ✅ 9 min 51 s |
| | | I·2 | **Coherence** | When does a wave remember itself? | `03_coherence` | 2 scenes built |
| **II. The Encounter** | What does matter do to it? | II·1 | **The Mechanism** | What does matter actually do to light? | `04_matter` | ✅ 13 min 46 s |
| | | II·2 | **Handedness** | When does matter tell left from right? | — | planned |
| **III. The Catch** | How does light become a number? | III·1 | **Counting Photons** | How little light can you see? | `05_detectors` | ✅ 13 min 59 s |
| **IV. The Claim** | What may you conclude? | — | — | — | — | held |

**Directories are never renumbered.** They are cross-referenced from every
`SCRIPT.md`, `VISUAL-PLAN.md`, the `Makefile` and the build scripts, so
directory numbers are creation order and nothing else. Play order is a property
of the strand.

---

# Strand I — The Signal

*What is the light carrying, and how much of that can we get at?*

## I·1 · The State — What can we know about light? (9 min 51 s)

*One idea: a polarization state is two phasors, and every representation is a
way of writing that down.*

Status: **COMPLETE** (`projects/02_polarization/`). All 12 scenes built,
audited, frame-checked and paced.

| # | Question | Scene |
|---|---|---|
| 1 | What is light? | `s1_wave` |
| 2 | Why do we measure polarization? | `s1b_definition` |
| 3 | Both E and B have a polarization, so why track E? | `s2_why_electric` |
| 4 | How do we model polarization? | `s3_phasors` |
| 5 | What does the phase control? | `s6_phase` |
| 6 | What does the amplitude control? | `s7_amplitude` |
| 7 | What shape does the field actually trace? | `s7b_ellipse` |
| 8 | How do we measure polarization? | `s4_energy` |
| 9 | How many numbers pin a state down? | `s4b_stokes` |
| 10 | What happens to polarization with matter? | `s5_drift` |
| 11 | What is the Poincaré sphere? | `s8_poincare` |
| 12 | What did we learn? + teaser | `s11_conclusion` |

Play order is that table, top to bottom, and is deliberately not numerical.

The spine:

```
can't watch E(t)  →  can only measure time-averaged energy
                  →  orthogonal components have NO cross term
                  →  so you must project  (the polarizer, forced)
                  →  what survives is a correlation
                  →  correlations form J  →  Stokes, P, the sphere
```

**S7b, the ellipse**, is built on an impossibility rather than a definition. Two
perpendicular sinusoids can trace the whole Lissajous zoo, but only at
*different* frequencies; one wave means one frequency, and the conic's
discriminant is then negative for every phase and amplitude. An ellipse is the
only shape available. It ends on the one thing a frozen ellipse cannot show:
which way round the field goes.

**S4b, the Stokes parameters**, picks that up directly. Counting measurements
hits a wall: a linear polarizer reads exactly S₀/2 from circular light *and*
from unpolarized light at every angle, so S₀, S₁ and S₂ agree exactly on two
plainly different states. A fourth measurement is forced, not introduced, and it
is forced by precisely the quantity S7b left dangling.

## I·2 · Coherence — When does a wave remember itself? (~14 min)

*One idea: polarization is coherence at a single point.*

Status: **two scenes built**, in `projects/03_coherence/`: `s1_faces.py`
(`S1Faces`) and `s6_unified.py` (`S6Unified`). Numbering follows the chain below
and is deliberately gapped, so nothing has to be renumbered later.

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
8. **Which light may be treated as a wave at all?** Everything above is
   *first-order* coherence. Go up one order and the classical field finally
   fails. The test needs no formalism: *can you make this light by taking a
   definite classical wave and letting its amplitude and phase jitter?* Laser
   light yes (tiny jitter); thermal light yes (jitter over everything); a single
   photon **no** — send it at a beamsplitter and it never gives two clicks,
   while every classical field sometimes does. Only then name it: that is the
   Glauber–Sudarshan P function, and the light is classical exactly when P is a
   genuine probability distribution. Photon *number* is not the criterion: a
   Fock state with 36 quanta in one mode has zero field expectation and
   g2(0) < 1.

   This is the episode's closer, not an insert; item 7 becomes penultimate.
   It retroactively licenses the classical treatment used in I·1 and throughout
   this episode, which is currently assumed rather than earned.

   Both halves of that claim are now verified numerically and pinned by
   `tests/test_classicality.py`: |n=36⟩ has ⟨a⟩ = 0 exactly and
   g2(0) = 0.9722 = 1 − 1/n, against 1 for a coherent state of the *same* mean
   photon number and 2 for thermal light. Raising n moves g2 towards the
   classical bound but never reaches it and never buys a field at all, which is
   the sharpest way to say the count is not the criterion.

   **I·1's S1 already forward-references this beat on screen**, with a
   beamsplitter thumbnail and the words "Never two clicks". Building it is
   therefore a promise the series has made to the viewer, not just a plan.

   **Placement was contested, and the alternative is III·1.** That episode's
   impossibility is "the count scatters as √N and it belongs to the light, not
   the detector" — and √N is precisely the *coherent-state* answer, which
   nonclassical light beats. So this material is equally the sequel to III·1's
   own punchline. It is parked here because g2 is second-order *coherence* and
   this is the coherence episode, and because III·1 is already complete. If
   III·1 is ever reopened, the √N floor should at least gain a sentence saying
   whose floor it is.

This episode goes late because `W` generalizes `J`, so `J` must be solid first,
and because "it was all one thing" is a stronger ending than a middle chapter.
It also lets II·1's depolarization be reused as *lost coherence*.

---

# Strand II — The Encounter

*What does matter actually do to the light, and by what mechanism?*

## II·1 · The Mechanism — What does matter actually do to light? (13 min 46 s)

*One idea: there is only one mechanism — charges get driven, and driven charges
radiate. Everything else follows.*

Status: **COMPLETE** (`projects/04_matter/`). All 14 scenes built, audited,
frame-checked and paced.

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
| 14 | What did we learn? + teaser | 52 s |

The impossibility that does the work: **a Jones matrix cannot depolarize.** A
pure J has rank 1, so `M J M†` has rank at most 1 and P stays exactly 1
(verified to 3.3e-15 over 4000 random Jones matrices). Rotations and
diattenuations both keep the point on the *surface* of the sphere. Yet I·1
watched P fall from 1 to 0.06 in tissue. Nothing on the surface can do that,
which is what forces Mueller.

Three further questions are ranked at the end of its `SCRIPT.md` if the episode
ever wants length: total internal reflection making circular light, why a metal
mirror barely polarizes, and dispersion.

## II·2 · Handedness — When does matter tell left from right? (~12–15 min)

*One idea: anisotropy explains linear birefringence, but handedness is a
different question — it is about broken symmetry.*

Status: **not started.**

1. Anisotropy gave us retarders and diattenuators. But some materials treat
   left- and right-circular light differently. **Why should nature have a
   handedness at all?**
2. Chiral molecules: a helix is not its mirror image. Sugar solutions rotate the
   plane of polarization; the rotation direction is a property of the molecule,
   not the geometry of the experiment.
3. Circular birefringence as the clean way to say it: left and right circular
   are the eigenstates, with different indices.
4. **Faraday rotation**: a magnetic field *imposes* a handedness on a medium
   that had none, and breaks time-reversal symmetry. This pays off the debt from
   I·1's S2, which promised that magnetic polarization is genuinely valuable but
   harder to get at.
5. Why it matters: optical isolators, magnetometry, measuring sugar.

The conceptual boundary with II·1 is real, not editorial: II·1 is about
*direction*, II·2 is about *sense of rotation*.

---

# Strand III — The Catch

*The light has met the sample and is on its way to you. How does it become a
number, and what does that cost?*

## III·1 · Counting Photons — How little light can you see? (~13–14 min)

*One idea: a detector turns photons into electrons, and every design choice is
one of three answers to the fact that one electron is unmeasurable — until you
hit a floor that belongs to the light and not to any detector.*

Status: **COMPLETE** (`projects/05_detectors/`). All 14 scenes built,
audited, frame-checked and paced. Source material:
`understanding-light-detectors.md` at the repo root, Parts 1, 4, 5, 7 and
Appendix A.

The spine:

```
light arrives in countable lumps, and a detector only ever counts them
  →  one photon frees exactly ONE electron
  →  any amplifier's own hiss is worth thousands of electrons     ← the obstruction
  →  so there are exactly three escapes: multiply / accumulate / use more light
        multiply    → the PMT cascade ... but each stage is a coin flip
        accumulate  → the bucket ... but heat fills the same bucket
        more light  → the honest photodiode ... fast, quiet, sensitive: pick two
  →  "just use more light" invites: how much more? is there a floor?
  →  YES: the count itself scatters as √N                         ← the impossibility
          swap the detector and the scatter does not change: it belongs to the light
  →  which REDEFINES winning: not less noise, but detector noise pushed BELOW the light's
  →  and the crossover has a wrong side: above ~2 e⁻/pixel/frame gain HURTS
  →  so pick a better detector? no: étendue says you never had the photons
  →  and the budget was fixed by the sample before you switched anything on
```

The impossibility is the same *shape* as I·1's ("you cannot watch E(t), so you
can only measure time-averaged energy") but about a different quantity. That is
the callback that earns Strand I → Strand III.

**The visual through-line** is three glasses under a UV lamp: **tonic water,
olive oil, milk** — bright, faint, and buried in scatter. Each of the three
escapes claims one glass. I·1's recurring object was the correlation as an area
and II·1's was a driven charge; this episode's is that row, and any scene that
cannot be traced back to it does not belong.

Scene list and narration are in `projects/05_detectors/SCRIPT.md`.

## Recorded, not built

Material from `understanding-light-detectors.md` that is real but deliberately
out of scope, so it is not lost and not padded into III·1:

- **Coherent detection** (Part 3): the local oscillator, the beat term,
  homodyne and heterodyne, and **coherence gating**. This belongs with
  interferometry and OCT, not with a detector episode. Park it for a future
  interferometry episode, which will also want I·2's temporal coherence.
- **The order of nonlinearity** (Part 2): two-photon absorption, the virtual
  level, quartic detectors, autocorrelators, non-descanned detection. Shelved —
  it needs pulsed lasers, which the series is not covering.
- **Instrument and artefact work** (Part 6, rest of Part 7): responsivity versus
  QE, NEP and D\*, afterpulsing, pile-up, optical crosstalk, the instrument
  response function and its diffusion tail, etaloning, the photon transfer
  curve, and the multiplex advantage's reversal between the read-noise and
  shot-noise regimes. This is Strand IV's material and should wait until III
  exists to build on.

---

# Strand IV — The Claim

*You have numbers. What may you actually conclude from them?*

Status: **held.** Do not plan this until Strand III has an episode built. The
candidate material is listed above under "Recorded, not built" — spectra,
artefacts that look like signal, and how you tell a real feature from your own
instrument. It is a genuine strand and probably an episode, but planning it now
would be planning against nothing.

---

## Open risks

- **Every episode so far has come in well under its planned runtime** (I·1: 13
  planned, 9:32 built; II·1: 18–20 planned, 13:46 built). The estimates are
  optimistic, not the content thin. Treat the figures for unbuilt episodes as
  similarly soft, and **add a question rather than a hold** if length is wanted.
- **III·1 came in ON its estimate**, which is the first time in the series: 13-14
  planned, 13 min 59 s built. That is not the plan getting better at estimating,
  it is the first episode whose scene list was priced from a finished script
  rather than from a chapter outline. Price future episodes the same way.
- **III·1's riskiest scene was S9**, the √N scene, the way II·1's was S1, and
  building it first was the right call: it needed three rounds before the claim
  read. The fallback was never used.
- **II·2 is the most likely to be thin.** If it will not fill 12 minutes
  honestly, fold chirality and Faraday into II·1 as its final act rather than
  padding.
- **Brewster is explained twice** from different directions (II·1 geometry, II·2
  dipole radiation), which is a feature.

---

## The forward-reference card (built)

A device for mid-episode promises ("a later episode shows where it stops"): a
small framed thumbnail that overlays the running scene, names its destination
episode, and slides out without ever pausing the explanation. **Built**:
`shared/promise.py`, pinned by `tests/test_promise.py`, first used in I·1's S1.
The design rules, the reasoning behind each, the verification traps and the
as-built geometry are all at the end of
`projects/02_polarization/VISUAL-PLAN.md`.

It is a series-wide device, not an Ep 1 one. Any episode that defers something
should use the same card, in the same corner, at the same size, since its whole
economy depends on being recognised rather than re-read. Call
`promise_card(...).over(scene, under)` rather than hand-rolling one, and take
its 2.8 s out of a beat that already existed.

**One card exists, and it creates a cross-reference debt.** I·1's S1 now points
at I·2's closing beat with the words "Never two clicks" over a beamsplitter
with one detector lit. That beat is only *planned* (item 8 below). If it is
ever cut, renamed or moved to III·1 (see the placement note there), the card in
S1 must change with it, and S1 must be re-rendered **and re-stitched**.

Two of the three sanctioned slots are still free, and S1's is the only promise
in I·1 that is currently on screen. I·1's S2 is a candidate and is deliberately
**not** built: its debt is not in the narration, so a card there needs new
words, which changes S2's word count and target. That is a story decision plus
a re-pace, not a visual one.
