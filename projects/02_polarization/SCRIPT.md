# Polarization series — voiceover script & timings

Narration paced at ~135 words/min. Each scene lists its **target duration**, what
is actually on screen, and the word-for-word narration. Scene durations are set
from the word counts below, plus a little air, so a line is never still being
spoken when the picture has moved on.

> Conventions baked in: the (x,y) basis is *our choice*; a definite polarization
> (including circular) is *real and deterministic*, P=1; the fast optical
> oscillation is a *measurement limit*, not the statistical part; statistics come
> from the state wandering as light meets matter; `J[i,j] = <E_i E_j*>` with the
> `e^{+iωt}` time convention (see `shared/optics.py`).

> **House style for on-screen text:** every scene opens with a Title Case
> question and lands on a sentence case takeaway pinned to the bottom. Prose is
> sans, mathematics is the only serif. No dashes. Titles are questions because
> each scene answers the one it opens with; S9's mid-scene title change is the
> single exception, because that change *is* the answer landing.

---

## S1 — What Is Light?  ·  ~30 s
**On screen:** 3D E (blue) and B (pink) wave running left to right, each curve
labelled in its own colour; the wave then speeds up until it blurs.
**Bottom:** "It is way too fast to measure directly".

> Light is an electromagnetic wave: an electric field and a magnetic field,
> marching together through space. But it oscillates fantastically fast, around
> ten to the fourteen times a second. No detector on Earth can follow the field
> as it wiggles. So we can never simply watch it. Everything we know about
> light, we infer from what survives that blur.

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
> relationship between the two phasors is a definite, real state of
> polarization. Nothing here is statistical. It is only too fast to watch.

---

## S4 — How Do We Measure Polarization?  ·  ~60 s
**On screen:** a math scene in two beats. Left: the transverse plane recalling
S3's Eₓ/E_y, later joined by `û_θ` labelled *a polarizer's axis*.
Beat 1: `I = (1/T)∫₀ᵀ|E(t)|²dt = ⟨|E|²⟩` → `E = Eₓx̂ + E_yŷ` →
**`⟨|E|²⟩ = Iₓ + I_y`**, captioned "No cross term: the total energy is blind to
the correlation".
Beat 2: project onto `û_θ` → `I(θ) = Iₓcos²θ + I_ysin²θ + 2cosθsinθ Re⟨EₓE_y*⟩`,
cross term boxed. **Bottom:** "The invisible field becomes measurable numbers".

> If we cannot measure the field, how do we pin down that relationship? With
> energy. A detector integrates: it averages the square of the field over a time
> enormously long compared with one optical cycle. So write E as its two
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
> appear when two beams of the *same* polarization interfere; that is S9.) The
> explicit 45° rearrangement `2Re⟨EₓE_y*⟩ = 2I₄₅ − (Iₓ+I_y)` was also cut, to
> keep the scene to one idea.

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
> The drawn ellipse is one representative realization.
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

## S8 — What Is the Poincaré Sphere?  ·  ~40 s
**On screen:** sphere with S1/S2/S3 axes (labels on the negative S1/S2 ends, so
they never collide with the plotted states), H, +45, circ and unpol plotted, then
one live point driven by phase, amplitude and P. It lands *exactly* on H and
*exactly* at the centre. **Bottoms:** "Phase turns the shape: equator to pole",
"Amplitude turns the angle: around the equator", "Depolarization means moving
inward, toward P = 0".

> Every one of these states is captured by three numbers, the Stokes parameters.
> Plot them and something elegant appears: the Poincaré sphere. Linear states
> live on the equator, circular states at the poles, and everything fully
> polarized sits on the surface. Watch one state move. Turning the phase carries
> it from the equator to the pole. Turning the amplitude carries it around the
> equator. And depolarization pulls it inward: completely unpolarized light sits
> dead at the centre. One point, one state of light.

---

## S9 — What Happens to Interference With Polarization?  ·  ~45 s
**On screen:** Fresnel–Arago cold open (parallel → fringes, perpendicular →
none), then the title changes to *Interference Is a Correlation Too* and the
master correlation appears with three knobs, each lighting up as its panel
plays: component → morphing ellipse; τ → two wavetrains sliding apart, fringes
washing out; r₁,r₂ → two slits separating, visibility falling off.
**Bottom:** "Three phenomena, one correlation".

> We have now mapped polarization. But look at what every step had in common: a
> correlation, how the two components relate. That idea is bigger than
> polarization. Here is the clue. Interfere two beams: parallel polarizations
> give fringes, perpendicular give none. Polarization is secretly controlling
> interference. Why? Because interference is a correlation too. Take the field's
> correlation with itself. Correlate the two components and you get
> polarization. Correlate across time and you get temporal coherence, how long
> the wave stays in step with itself. Correlate across space and you get spatial
> coherence. Three phenomena, one correlation.

---

## S10 — What Connects Polarization and Coherence?  ·  ~38 s
**On screen:** two points riding the beam joined by a correlation link whose
brightness tracks η (live, 0.10 → 1.00), with the 2×2 W above the pair. Sliding
r₂ onto r₁ folds the link to a point and W becomes J.
**Bottoms:** "η measures how coherent the two points are spatially", then
"Polarization is coherence at a single point".

> To carry all three at once, we let each entry of the matrix connect not one
> point, but two. That is the cross-spectral density, W, the heart of the modern
> unified theory of coherence and polarization. Its degree of coherence, eta,
> measures how well the field at two points marches together. And when the two
> points merge into one, W collapses back to the coherence matrix we started
> with. Polarization is simply coherence, at a single point.

> **Script note:** η here is the Gaussian Schell-model form evaluated directly,
> not computed from a simulated field the way S5's P is. Right functional form,
> asserted rather than derived. Also, `J_ij = W_ji(r,r)` and not `W_ij`: J
> conjugates its second index and W its first, so the collapse carries a
> transpose.

---

## S11 — What Did We Learn?  ·  ~52 s
**On screen:** eight thumbnails replay one beat each, then collapse inward as
⟨Eᵢ*Eⱼ⟩ writes in. **Bottom:** "Polarization is one face of the coherence of
light". Then a final beat: a framed thumbnail quoting S5's tissue journey, under
the heading "Next episode", landing on "What matter does to polarization".

> Let us retrace the path. We began with a field too fast to ever watch. So we
> made a choice, a basis, and asked not what the field is at an instant, but how
> its parts correlate. Projecting and reading energy made those correlations
> measurable. A definite correlation is a real, sharp polarization; and when
> matter scrambles it, polarization becomes statistical. Phase set the shape,
> amplitude set the angle, and every state became a single point on a sphere.
> And in the end, polarization was never alone: it is one face of the coherence
> of light. Next time, we go deeper into what matter does to it.

---

## Timing summary

| Scene | Content | Target | Actual |
|------:|---------|-------:|-------:|
| S1 | What is light? | 30 s | 30.1 |
| S1b | Why do we measure polarization? | 26 s | 26.1 |
| S2 | Why track E? | 55 s | 54.7 |
| S3 | How do we model polarization? | 45 s | 45.1 |
| S4 | How do we measure polarization? | 60 s | 60.0 |
| S5 | What matter does to polarization | 41 s | 40.9 |
| S6 | What the phase controls | 32 s | 32.5 |
| S7 | What the amplitude controls | 25 s | 24.6 |
| S8 | The Poincaré sphere | 40 s | 39.5 |
| S9 | Interference and polarization | 46 s | 44.9 |
| S10 | Polarization and coherence | 38 s | 38.1 |
| S11 | Recap, and the next episode | 52 s | 51.8 |
| **Total** | | | **8 min 08 s** |

Targets are the narration word count at 135 wpm plus roughly ten percent of
air. Every scene is now within about a second of its target, so a line is never
still being spoken once the picture has moved on.
