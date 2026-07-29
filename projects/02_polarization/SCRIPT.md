# Episode 1: What can we know about light? — script & timings

> Part of a four-episode series; see `SERIES-PLAN.md` at the repo root.
> The coherence material (old S9/S10) has moved to Episode 4 and now
> lives in `projects/03_coherence/`.

Narration paced at ~135 words/min. Each scene lists its **target duration**, what
is actually on screen, and the word-for-word narration. Scene durations are set
from the word counts below, plus a little air, so a line is never still being
spoken when the picture has moved on.

**Sections are in play order**, which is the order in `scripts/build_series.sh`.
Note that it is not numerical: the scenes are numbered by when they were built
and are deliberately not renumbered, because they are cross-referenced by number
in both documents, the `Makefile` and the build script.

> Conventions baked in: the (x,y) basis is *our choice*; a definite polarization
> (including circular) is *real and deterministic*, P=1; the fast optical
> oscillation is a *measurement limit*, not the statistical part; statistics come
> from the state wandering as light meets matter; `J[i,j] = <E_i E_j*>` with the
> `e^{+iωt}` time convention (see `shared/optics.py`). That time convention also
> fixes the sign of S3 and the quarter-wave plate as `diag(1, -i)`; the two must
> always be quoted together.

> **The quantum point of view.** This episode never says "light is a wave and
> a particle". There is one electromagnetic field and its quanta are photons.
> Laser light and thermal light (a lamp, the sun) can both be written as a
> definite classical wave with its amplitude and phase jittering, so for them
> the classical field is exact rather than approximate. That is the light this
> episode works with, and it is stated in S1 rather than assumed.
>
> **Photon number is NOT the criterion, and an earlier cut of S1 said it was.**
> It claimed that piling many quanta into one mode makes the field classical.
> That is false: a Fock state with 36 quanta in a single mode has a field
> expectation of exactly zero and g2(0) = 0.97, below the classical bound of 1,
> so no classical field reproduces it however you jitter it. Classicality is a
> property of the STATE, not of the count.
>
> Two facts were being welded into one, and they are separate:
>
> 1. **whether a classical field description exists at all** — the state must be
>    a genuine mixture of coherent states. Laser and thermal light qualify;
>    single photons and squeezed light do not;
> 2. **whether that classical field is sharp or noisy** — this is the large-n
>    effect, relative uncertainty falling as 1/√n.
>
> **S1's opening visual shows (2), not (1).** The bundle tightening as n climbs
> is about sharpness. It is not an argument that the light is classical, and
> the narration must not be read as making one.
>
> This costs nothing, because **polarization is the part of light that
> quantisation does not change**: a single photon's polarization is the same
> two complex numbers as the classical field's, the Jones vector *is* a qubit
> state, and the Poincaré sphere *is* the Bloch sphere — pure states on the
> surface, mixed states inside. So the classical description here is exact for
> polarization, not an approximation. What quantisation changes is *how much
> light there is* (photon statistics), not *what polarization is*.
>
> Two consequences the narration respects: a detector does not square the
> field, it **absorbs quanta** (the rate involves the normally-ordered
> correlation, which is why vacuum fluctuations do not make detectors click);
> and no state of light has a noiseless field, so "nothing here is
> statistical" would be false — what is definite in S3 is the *polarization*,
> a pure state, not the field amplitude.

> **The S1 quantum visual, built.** Before the clean E/B wave appears the field
> is drawn as a *bundle of sampled realizations* whose relative spread shrinks as
> the quantum number climbs, resolving into the smooth sinusoid. A mode's state
> is a blob in the quadrature plane; the blob's size is fixed by the vacuum and
> adding quanta displaces its centre to |α| = √n, so the relative uncertainty
> falls as 1/√n. Each drawn curve is one draw from that blob, which is why it is
> a bundle and not a blur: a blur reads as out-of-focus video, i.e. as a
> rendering fault, whereas a spread of distinct sinusoids reads as an ensemble.
> Every individual curve is sharp; only the spread is uncertain, which is also
> the honest statement. It ties S1 to S3, since a phasor dial arm is the centre
> of that blob. Photons are never drawn as balls flying along the beam.
>
> The count starts at n = 6, not n = 1. The drawing is normalized to constant
> mean amplitude (physically the amplitude grows as √n at fixed vacuum noise; on
> screen the amplitude is held and the noise shrinks, which is the same ratio),
> and at n = 1 the widest realizations reach |z| = 2.76 against an axis range of
> 2.0 and ran up into the pinned title. n = 6 is the lowest value that stays
> inside, and is still plainly a bundle. One tracker drives both the spread and
> the readout, so the picture and the number cannot disagree.

> **House style for on-screen text:** every scene opens with a Title Case
> question and lands on a sentence case takeaway pinned to the bottom. Prose is
> sans, mathematics is the only serif. No dashes. Titles are questions because
> each scene answers the one it opens with.

---

## S1 — What Is Light?  ·  ~49 s
**On screen:** the field first appears as a *bundle* of sampled realizations,
visibly fuzzy, beside a single readout whose number counts up from 6 to 10 000
on a log sweep; as it climbs the bundle tightens and resolves seamlessly into
the smooth sinusoid, which is the many-quanta limit rather than a different
object. Then
3D E (blue) and B (pink) running left to right, each curve labelled in its own
colour; the wave then speeds up until it blurs. The title is pinned from the
first frame, since a fifteen second beat now precedes the wave. On the promise
clause a **forward-reference card** slides into the bottom right corner for
2.8 s and back out, over the still-travelling wave: a beamsplitter with one
detector lit, "Never two clicks", "I·2 · Coherence".
**Bottom:** "It is way too fast for any ordinary detector".

> Light is an excitation of the electromagnetic field. Not a wave and a
> particle: one field. Add energy to it and it goes up in steps, and one step
> is what we call a photon. A laser or a lamp fills a mode so that the field
> really is a classical wave. Not every state does, and a later episode shows
> where it stops. It oscillates ten to the fourteen times a second, far
> faster than any ordinary detector can follow. So we never watch the field
> itself. Everything we know about light, we infer from what survives that
> blur.

> **The narration is unchanged by the card**, deliberately. The card carries
> the address ("I·2 · Coherence") that the words leave open, so no words were
> added and S1 stays at 100 words and 48.87 s. That is the whole reason the
> device is a visual one: a spoken "see episode two" would cost a re-pace of a
> scene that has already been mis-paced three times.

---

## S1b — Why Do We Measure Polarization?  ·  ~26 s
**On screen:** a centred dictionary card. **Polarization** *def.* "the shape the
electric field traces in the plane across the beam", then the motivation lines.
Nothing else.

> So what is polarization? The electric field points somewhere, and as the wave
> goes by, that direction traces out a shape in the plane across the beam. That
> shape is the polarization. It is worth measuring because it remembers: it
> records how the light was made, and everything it met on the way.

---

## S2 — Both E and B Have a Polarization, So Why Track E?  ·  ~55 s
**On screen:** isometric view with E (blue, vertical) and B (pink, into the
page) drawn perpendicular on the propagation axis, both labelled against faint
axis guides. A molecule drops into the beam: red "+" nucleus, blue signed
electron cloud. `qE` drives the cloud hard along E; `q v×B` points along k̂, runs
at 2ω and is a twitch. **Caption:** "Molecule". **Bottom:** "Matter is driven
more strongly by E".

> The wave carries two fields, and each has a polarization of its own. So which
> one do we follow? Put a molecule in the beam and watch. The electric field
> grabs the electron cloud and drives it hard, back and forth along E. The
> magnetic field pushes too, but that force points along the direction of
> travel, it runs at twice the frequency, and for charges bound in matter,
> creeping along far slower than light, it is smaller by a factor v over c.
> Next to the electric push it is a twitch. Matter is driven far more strongly
> by the electric field, and that is the field our instruments get at.

> **Script note, deliberately not on screen:** the honest reason is *measurement
> access*, not that B is uninformative. Magnetic polarization carries real
> physics and is genuinely worth measuring in some settings (magneto-optics,
> Faraday rotation, magnetometry); it is simply much harder to get at optical
> frequencies. An earlier cut argued instead that `B = k̂×E/c` makes B redundant.
> That argument is weak, holding only for a plane wave in vacuum, and was
> dropped along with the μ-tensor caveat.

---

## S3 — How Do We Model Polarization?  ·  ~45 s
**On screen:** transverse plane on the left, two rotating phasor dials (Eₓ blue,
E_y green) **side by side** on the right, sharing the plane's vertical centre.
Each dial drops a line onto its real axis, and those feet drive the field
vector; the vector traces a circle. **Captions:** "E is transverse, so we
choose x and y" and "Each component is a phasor: an amplitude and a phase",
on one row and held for the whole scene.

> What do we actually know? Only that the field is transverse, perpendicular to
> the direction of travel. So it lives in a plane. From there we make a choice:
> we pick two perpendicular axes, x and y, and describe the field by two
> phasors, one for each. Each phasor carries an amplitude and a phase. Turn them
> both, and their projections drive the field vector around. A definite
> relationship between the two phasors is a definite state of polarization.
> And this is not a classical approximation: a single photon's polarization is
> the same two numbers. Quantising light changes how much of it there is, not
> what polarization is.

---

## S6 — What Does the Phase Control?  ·  ~32 s
**On screen:** smooth analytic ellipse morphing as δ sweeps 0° → 180°, with a
phasor dot riding the curve. **Bottom (live):** "δ = 100°  (elliptical)", the
word switching between linear, elliptical and circular.

> Two knobs shape the light. First, the relative phase. Hold the amplitudes
> equal and turn the phase up from zero. At zero the field is pinned to a line.
> As the phase grows, the line opens into an ellipse; at ninety degrees it is a
> perfect circle; and beyond that it closes back down to a line, tilted the
> other way. Phase controls the shape.

---

## S7 — What Does the Amplitude Control?  ·  ~25 s
**On screen:** a linearly polarized locus drawn persistently while the field
vector oscillates along it; sweeping the amplitude ratio rotates the line.
**Bottom (live):** "Ay/Ax = 1.41  gives angle = 55°".

> Now the other knob. Keep the two components in phase, so the light stays
> linear, and change how much goes into y versus x. The line simply rotates. Its
> tilt is nothing but the arctangent of the amplitude ratio. Phase set the
> shape; amplitude sets the angle.

---

## S7b — What Shape Does the Field Actually Trace?  ·  ~64 s
**On screen, four beats.** (1) Three thumbnail panels showing Lissajous curves
at frequency ratios 1:2, 2:3, 3:4, captioned "Two perpendicular oscillations can
trace all of these". (2) The ratios are forced to 1:1 and all three collapse
into ellipses, the caption turning over with the collapse. (3) One ellipse,
large, on a plane at left; a dashed major axis with the azimuth arc, a dashed
minor axis, and a legend right of centre whose rows arrive as their feature is
drawn: "size / how much energy", "ψ = 23° / how it is tilted", "χ = 15° / how
fat it is". (4) The ellipse splits into two identical copies running opposite
ways, each with a curved arrow on the *same* arc of the *same* curve, and a
fourth legend row "sense / which way round". **Bottom:** "A pure state is one
ellipse, plus a sense of rotation".

> So far we have turned one knob at a time: the phase, with the amplitudes held
> equal, and the amplitude, with the components held in phase. Turn both at
> once, and what comes out? You might expect a zoo. Two perpendicular
> oscillations really can trace all of these. But every one of them needs the
> two to run at different frequencies, and ours cannot: both components are the
> same wave, so they share one frequency. Force that, and the whole zoo
> collapses. Whatever you do to the two knobs, the field traces an ellipse. So
> the shape takes just three numbers: how much energy, how it is tilted, and how
> fat it is. And one more thing, which the frozen picture will not give you.
> Which way round is it going? Watch.

> **Script note, why the zoo is the right foil.** The scene is built on an
> impossibility, not on a definition. Eliminating t from `Ex = Ax cos ωt`,
> `Ey = Ay cos(ωt + δ)` gives the conic
> `(x/Ax)² + (y/Ay)² − 2(x/Ax)(y/Ay)cos δ = sin²δ`, whose discriminant
> `4(cos²δ − 1)/(AxAy)²` is negative for every δ except 0 and π. So an ellipse is
> not one option among many: it is the only shape available, and the straight
> line is its degenerate case. Showing the Lissajous zoo first and then
> collapsing it is what makes that a result rather than an assertion.
>
> **The handedness beat is a deliberate setup for S4b.** What a frozen ellipse
> cannot show is exactly what a linear polarizer cannot measure, so this is the
> debt S4b's fourth Stokes parameter pays off.
>
> **Convention.** Under `e^{+iωt}` the real field is `(Ax cos ωt, Ay cos(ωt+δ))`,
> whose velocity at t=0 is `(0, −Ay sin δ)`: for δ in (0, π) that is clockwise as
> drawn, and `S3 = −2AxAy sin δ < 0`. Left/right naming is deliberately kept off
> screen, because it flips with the observer convention; the animation shows the
> sense instead. Pinned by `tests/test_ellipse.py`.

> **Script note, quantum stance.** The ellipse drawn here is the *field
> expectation* of a many-quanta coherent state. A single photon has the same
> polarization — the same two complex numbers, the same point on the sphere —
> but no field trajectory to trace. The shape is the classical limit; the state
> it encodes is exact. See the stance note at the top of this file.

---

## S4 — How Do We Measure Polarization?  ·  ~60 s
**On screen:** a math scene in two beats. Left: the transverse plane recalling
S3's Eₓ/E_y, later joined by `û_θ` labelled *a polarizer's axis*.
Beat 1: `I = (1/T)∫₀ᵀ|E(t)|²dt = ⟨|E|²⟩` → `E = Eₓx̂ + E_yŷ` →
**`⟨|E|²⟩ = Iₓ + I_y`**, captioned "No cross term: the total energy is blind to
the correlation".
Beat 2: project onto `û_θ` → `I(θ) = Iₓcos²θ + I_ysin²θ + 2cosθsinθ Re⟨EₓE_y*⟩`,
cross term boxed. **Bottom:** "The invisible field becomes measurable numbers".

> How do we pin any of this down? With energy. A detector never follows the
> field: it absorbs quanta, at a rate set by the field squared, averaged over a
> time enormously long compared with one optical cycle. So write E as its two
> components and square it. And here is the problem. Because x and y are
> perpendicular, everything cancels but the two intensities. The total energy is
> blind to the relationship between the components; it is the same whatever
> their phase. To see it we have to project the field onto a direction that is
> neither x nor y, and that projection is exactly what a polarizer does. Do
> that, and a cross term appears: the correlation between the two components,
> written in measurable energy.

> **Script note, a real error fixed here.** An earlier cut wrote
> `|E|² = |Eₓ|² + |E_y|² + 2Re(EₓE_y*)`. That is false: for *orthogonal*
> components the cross term is identically zero and `⟨|E|²⟩ = Iₓ + I_y` exactly.
> Worse, it inverted the lesson, since the whole reason a polarizer is needed is
> that the cross term is *absent* until you rotate the basis. (A cross term does
> appear when two beams of the *same* polarization interfere; that is Episode 4.)
> The explicit 45° rearrangement `2Re⟨EₓE_y*⟩ = 2I₄₅ − (Iₓ+I_y)` was also cut, to
> keep the scene to one idea.
>
> **Opening line changed with the reorder.** It used to read "how do we pin down
> *that relationship*", pointing back at S3's two phasors. S7b now sits between
> them, so the referent had moved; "any of this" points at everything since S3.

---

## S4b — How Many Numbers Pin a State Down?  ·  ~96 s
**On screen, four beats.** (1) Transverse plane at left with the worked
elliptical state and a rotating analyzer axis; a live reading `I(θ)` under it;
`S₀ = I_H + I_V = 1.00`, `S₁ = I_H − I_V = 0.34`, `S₂ = I₄₅ − I₁₃₅ = 0.60`
writing in at right as the analyzer visits each setting. (2) Two panels: a
circular state (blue circle, spinning dot) and unpolarized light (grey scatter
cloud), one shared analyzer angle named between them, and below, `I` against θ
with **two** traces, the circular one solid blue and the unpolarized one dashed
white, lying exactly on top of each other at 0.5 for two full turns.
**Interim bottom, in red:** "Identical at every angle, yet not the same light".
(3) A `λ/4` badge appears under each panel; the sweep runs again and the blue
trace becomes a full sinusoid from 0 to 1 while the dashed white one stays flat.
(4) The four readings, centred, then sliding left as `J = ½(…)` and
`P = √(S₁²+S₂²+S₃²)/S₀ = 1.00` arrive at right, captioned "Four is not a
coincidence: it is all of the correlation matrix". **Bottom:** "Four energies
pin the state down completely".

> So we can put a filter in the beam and read an energy. That is the whole
> toolkit. How many such numbers before the state is completely pinned down?
> Start counting. Add the horizontal and vertical readings: that is the total
> intensity. Subtract them instead, and you learn how far the light leans toward
> horizontal. Turn the filter to forty five degrees and take the difference
> again. Three numbers. Now watch this. Here is circular light, and here is
> completely unpolarized light. Spin the analyzer all the way round. Neither
> reading ever moves, and the two are identical at every single angle. Three
> numbers agreeing exactly, on two states that are plainly not the same. A
> linear filter is blind to which way the field turns. So put a quarter wave
> delay in front of it. Now the circular light answers, and the unpolarized
> light still does not. There is the fourth number. And four is not a
> coincidence. A two by two correlation matrix holds exactly four real numbers,
> so these four carry all of it. The Stokes parameters are not a new object.
> They are the correlation, written as things a detector can actually read.

> **Script note, the obstruction is the scene.** A linear polarizer transmits
> exactly `S₀/2` from circular light *and* from unpolarized light, at every
> angle, so `S₀`, `S₁` and `S₂` agree exactly on two plainly different states.
> Those three are everything linear projection can ever yield, which is what
> forces a fourth measurement rather than introducing one. Verified over a full
> turn to 1e-12 in `tests/test_stokes.py`.
>
> **Convention, and an error caught while building this.** The quarter-wave
> plate is `diag(1, −i)` in its fast-axis frame under `e^{+iωt}`. The first
> version used `diag(1, +i)`, which is the `e^{−iωt}` convention, and it flipped
> the sign of S3. It went unnoticed at first because the wrong plate is
> *indistinguishable* from the right one on H, V, +45 and −45: every state with
> S3 = 0, which is exactly what a quick check reaches for. This is the same
> failure shape as the old `cos²Δ` visibility bug. Both plates are now compared
> explicitly in `tests/test_stokes.py`.
>
> **Nothing on screen is typed in.** Every number is computed through
> `shared.optics` from the state being drawn, including the traces, which are
> re-evaluated from `transmitted_intensity` each frame rather than from a closed
> form, so the curves cannot drift from the readings quoted beside them.
>
> **Why the second lap.** Pacing added a second full analyzer turn rather than
> slowing the first: `run_time` was scaled with the target so the angular rate is
> unchanged, and a flat line surviving a second lap is better evidence than the
> same lap in slow motion.

---

## S5 — What Happens to Polarization With Matter?  ·  ~41 s
**On screen:** one beam followed into a tissue slab, everything hung off
**depth**. A marker walks through the scatterers; the polarization ellipse rides
above it, deforming continuously and leaving faded ghosts; `P(z)` is plotted
live underneath, falling smoothly from 1 to 0.06. **Bottom:** "Each scattering
event nudges the state".

> Polarization becomes a statistical object only when the state drifts. So
> follow one beam into a piece of tissue. It goes in fully polarized, one sharp
> ellipse. Then it starts scattering. Every grain it meets nudges the
> relationship between the components, and the ellipse wanders: tilting,
> opening, closing. Look at the trail it leaves behind. The deeper it goes, the
> more the states spread, and the degree of polarization falls smoothly from one
> toward zero. Fully polarized at the surface; unpolarized in the depths.

> **Script note, the model.** At a given depth the light is a mixture over many
> photon paths, so the scene simulates an *ensemble*: 1600 realizations launched
> in the same pure state, each random-walking its Stokes direction. Because J is
> linear in the Stokes vector, the DOP of the average is just the length of the
> mean Stokes direction, `P(z) = |⟨n⟩|`, so P starts at exactly 1 and decays.
> The drawn ellipse is one representative realization. P is now *defined* before
> this scene rather than after it, which is one of the reasons for the reorder.
>
> On continuity: the ensemble-averaged `P(z)` is **smooth**, since propagation
> obeys a linear transfer equation. A *single* realization is not: each
> scattering event kicks the state discontinuously. Real discontinuities in P
> come from interfaces and optical elements (a polarizer snaps P to 1), not from
> propagation. P is also not always monotonic: Mie scattering's "polarization
> memory" lets circular outlive linear, and some media repolarize light.
>
> Drifting only the ellipse's *orientation* cannot depolarize at all: rotating
> an ellipse never changes its handedness, so that average is pinned at
> `P = 2ab/(a²+b²)`. An earlier cut did exactly that and could not get below 0.72.

---

## S8 — What Is the Poincaré Sphere?  ·  ~40 s
**On screen:** sphere with S1/S2/S3 axes (labels on the negative S1/S2 ends, so
they never collide with the plotted states), H, +45, circ and unpol plotted, then
one live point driven by phase, amplitude and P. It lands *exactly* on H and
*exactly* at the centre. **Bottoms:** "Phase turns the shape: equator to pole",
"Amplitude turns the angle: around the equator", "Depolarization means moving
inward, toward P = 0".

> We measured four numbers. Divide out the total intensity, and three are left.
> Plot them and something elegant appears: the Poincaré sphere. Linear states
> live on the equator, circular states at the poles, and everything fully
> polarized sits on the surface. Watch one state move. Turning the phase carries
> it from the equator to the pole. Turning the amplitude carries it around the
> equator. And depolarization pulls it inward: completely unpolarized light sits
> dead at the centre. One point, one state of light.

> **Opening line changed with the reorder.** It used to introduce the Stokes
> parameters here ("captured by three numbers, the Stokes parameters"). S4b now
> derives them two scenes earlier, and says there are *four*, so leaving that
> line in would have both re-introduced a known object and contradicted the
> count. The sphere's three coordinates are what is left after normalizing by
> S₀, and the narration now says exactly that. Word count is unchanged, so the
> scene's timing is untouched.

---

## S11 — What Did We Learn?  ·  ~58 s
**On screen:** ten thumbnails on a 5x2 grid replay one beat each **in play
order**, then collapse inward as ⟨Eᵢ*Eⱼ⟩ writes in. **Bottom:** "Polarization is
a correlation you can measure". Then a final beat: a framed thumbnail quoting
S5's tissue journey, under the heading "Next episode", landing on "What matter
does to polarization".

> Let us retrace the path. We began with a field too fast to watch. So we made
> a choice, a basis, and asked not what the field is at an instant, but how its
> parts correlate. Phase set the shape, amplitude set the angle, and together
> they could only make an ellipse. Then we projected and read energy: four
> filtered intensities pin the state down completely. A definite correlation is
> a real, sharp polarization; and when matter scrambles it, polarization becomes
> statistical and the point falls inward. Every state, one point on a sphere.
> And underneath all of it, one object: the correlation between the two
> components, which we can actually measure. Next time, what matter does to it.

> **Script note, the montage order is load-bearing and had gone stale.** The
> narration opens by promising to retrace the path, so the thumbnails have to
> run in play order. Inserting S7b and S4b reordered the episode, and the icon
> list was still running S4 and S5 ahead of S6 and S7: the recap was walking a
> path the episode no longer takes. Now: wave, phasors, phase, amplitude,
> ellipse, project, four energies, depolarization, sphere, J.
>
> **Two icons added.** S7b's is a figure-eight that morphs into an ellipse,
> blended pointwise between the two curves rather than by sweeping the
> frequency ratio, because at a non-integer ratio the curve does not close and
> scribbles over a thumbnail this small. S4b's is a dashed flat line with a
> sinusoid that *starts exactly on top of it* and then swings out: the
> obstruction and its resolution in one tracker.
>
> **Why the captions are all two lines now.** Ten icons means a 5-column grid,
> whose columns are 2.09 units against the old 2.75. At one line the shared fit
> factor came out at 0.77, under the composition auditor's 0.80 "shrunk to fit"
> threshold. Broken over two lines it is 0.91, set by "Depolarization", which
> is a single unbreakable word and the house term (never "drift"), so it keeps
> its slight shrink. The captions also had to drop further below their icons:
> two-line blocks are twice as tall and at the old offset the top row's caption
> reached into the bottom of its own icon.

---

## Timing summary

Play order, which is the order in `scripts/build_series.sh`.

| # | Scene | Content | Target | Actual |
|--:|------:|---------|-------:|-------:|
| 1 | S1 | What is light? | 49 s | 48.9 |
| 2 | S1b | Why do we measure polarization? | 26 s | 26.1 |
| 3 | S2 | Why track E? | 55 s | 54.9 |
| 4 | S3 | How do we model polarization? | 45 s | 44.1 |
| 5 | S6 | What the phase controls | 32 s | 32.5 |
| 6 | S7 | What the amplitude controls | 25 s | 24.6 |
| 7 | **S7b** | **The polarization ellipse** | **64 s** | **64.2** |
| 8 | S4 | How do we measure polarization? | 60 s | 60.1 |
| 9 | **S4b** | **The Stokes parameters** | **96 s** | **96.7** |
| 10 | S5 | What matter does to polarization | 41 s | 40.9 |
| 11 | S8 | The Poincaré sphere | 40 s | 39.5 |
| 12 | S11 | Recap, and the next episode | 58 s | 58.2 |
| | **Total** | | | **9 min 51 s** |

Every scene is within ~1 s of its target (S7b −0.3, S4b +0.4, S11 +0.5,
S1 −0.1).

**S1's target was itself wrong until now.** Its 100 words are 44.4 s of
speech, so the documented `+10%` air rule gives 48.9 s, not the 45 s the
table carried; the scene rendered 44.9 s, i.e. 1% air, which means the
narration was still running when the picture stopped. Adding the quantum
opening was the occasion to fix it, not the cause: the beat is paid for out
of a 30.5 s terminal hold on the blurred wave, now 14.3 s.

**On the length.** `SERIES-PLAN.md` estimated these two scenes would bring
Episode 1 to ~13 minutes. They bring it to ~9 min 32 s. The estimate was
optimistic rather than the scenes being thin: both are paced from their own word
counts, and padding either to hit a runtime would break the rule that length is
set by the subject being finished. If the episode should be longer, it needs
another *question*, not longer holds.
