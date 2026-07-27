# Polarization series — voiceover script & timings

Narration paced at ~135 words/min. Each scene lists a **target duration**, the
on-screen visual, and the word-for-word narration. Animations should be timed so
each line of text/equation stays up long enough to read *and* narrate (≈1 s of
hold per line minimum, on top of the spoken line). Total ≈ **9 minutes**.

> Convention reminders baked into the narration: the (x,y) basis is *our choice*;
> a definite polarization (incl. circular) is *real and deterministic*, P=1; the
> fast optical oscillation is a *measurement limit*, not the statistical part;
> statistics come from the polarization ellipse *drifting* (depolarization from
> interaction with matter); `J[i,j] = <E_i E_j*>`.

---

## S1 — Light you can't watch  ·  ~35 s
**Visual:** 3D E (blue) & B (pink) wave propagating left→right, each curve
labelled **E** / **B** in its own colour; then the wave speeds up until it
blurs; frequency label; lands on "we can never watch E(t) directly". (A
detector panel was tried at the end and cut — it added a prop without adding an
idea; the blur already carries the point.)

> Light is an electromagnetic wave — an electric field and a magnetic field,
> marching together through space. But it oscillates fantastically fast: around
> ten-to-the-fourteen times a second. No detector on Earth can follow the field
> as it wiggles. So we can never simply *watch* the electric field. Everything we
> know about light, we infer from quantities that survive this blur — and that is
> where the story of polarization begins.

---

## S1b — This Is Why We Measure Polarization  ·  ~20 s
**Visual:** a centred dictionary-style card. **Polarization** *def.* "the shape
the electric field traces in the plane across the beam", then the motivation
line. Nothing else on screen.

> So before we go further: what *is* polarization? Light's electric field
> points somewhere, and as the wave goes by, that direction traces out a shape
> in the plane across the beam. That shape is the polarization. It is worth
> measuring because it remembers: it records how the light was made, and
> everything it met on the way.

---

## S2 — Why the electric field?  ·  ~50 s
**Visual:** isometric view: E (blue, vertical) and B (pink, into the page) drawn
perpendicular on the propagation axis with faint axis guides, both labelled;
then a molecule (nucleus + electron cloud) dropped into the beam. The cloud is
driven hard along E by `qE`; the `q v×B` force points along k̂, runs at 2ω, and
is a twitch by ~v/c. Lands on **"Matter is driven by E"** and nothing further:
the measurement-access half of the argument is narration only (see the note
below), so the screen never claims more than the animation actually shows.

> The wave carries two fields — and each of them has a polarization of its own.
> So which one do we follow? Put a molecule in the beam and watch what happens.
> The electric field grabs the electron cloud and drives it hard, back and forth
> along E. The magnetic field pushes too — but that force points along the
> direction of travel, and for charges bound in matter, creeping along far slower
> than light, it is smaller by a factor v-over-c. Next to the electric push, it is
> a twitch. Matter responds to the electric field — and the electric field is what
> our instruments get at. So that is the one we follow.

> **Script note, deliberately not on screen:** the honest reason is *measurement
> access*, not that B is uninformative. The magnetic polarization carries real
> physics and is genuinely valuable to measure in some settings —
> magneto-optics, Faraday rotation, magnetometry — it is simply much harder to
> get at optical frequencies. Earlier cuts argued instead that `B = k̂×E/c` makes
> B redundant ("same information"); that argument is weak — it holds only for a
> plane wave in vacuum — and it was dropped, along with the μ-tensor / Faraday
> caveat, which was a distraction this early in the story.

---

## S3 — The field is two phasors  ·  ~50 s
**Visual:** transverse plane, we *choose* (x,y); component arrows Eₓ, E_y and
`E = Eₓ x̂ + E_y ŷ`; then a definite circular state drawn as a real circle, P=1.

> What do we actually know? Only that the electric field is transverse —
> perpendicular to the direction of travel. So it lives in a plane. From there, we
> *make a choice*: we pick two perpendicular axes, x and y, and describe the field
> by two phasors — Eₓ and E_y — each with its own amplitude and phase. Now, a
> *definite* relationship between those two phasors is a definite, real state of
> polarization. Circular light, for instance, is exactly equal amplitudes, ninety
> degrees out of phase — and it is completely determined. There is nothing fuzzy or
> statistical about it. If we *could* sample fast enough, we would see the field
> vector sweep a perfect circle, every time. It is real — just too fast to watch.

---

## S4 — We read it out with energy  ·  ~55 s
**Visual:** a **math scene** in three beats. Left: the transverse plane recalling
S3's Eₓ (blue), E_y (green), resultant (amber), later joined by `û_θ` (purple),
labelled *a polarizer's axis* — the projection is named as the instrument, so
the algebra stays tied to something physical without the prop coming back.
Right, beat 1: `I = (1/T)∫₀ᵀ|E(t)|²dt = ⟨|E|²⟩` →
`E = Eₓx̂ + E_yŷ` → **`⟨|E|²⟩ = Iₓ + I_y`** (no cross term). Beat 2: project onto
`û_θ = cosθ x̂ + sinθ ŷ` → `I(θ) = Iₓcos²θ + I_ysin²θ + 2cosθsinθ Re⟨EₓE_y*⟩`,
cross term boxed. Beat 3: `2Re⟨EₓE_y*⟩ = 2I₄₅ − (Iₓ+I_y)`.

> If we can't measure the field, how do we ever pin down that relationship? With
> energy. A detector cannot follow E of t — so it integrates: it averages the
> square of the field over a time enormously long compared with one optical
> cycle. So write E as its two components and square it. And here is the
> problem — because x and y are perpendicular, everything cancels but the two
> intensities. Iₓ plus I_y. The total energy is *blind* to the relationship
> between the components; it is the same whatever their phase. To see the
> correlation we have to *mix* them: project the field onto a direction that is
> neither x nor y — and that projection is exactly what a **polarizer** does.
> Its transmission axis is that direction; the detector behind it reads the
> projected energy. Do that, and a cross term appears — twice cosine theta sine
> theta times the real part of Eₓ times E-y-star. There it is. Set theta to
> forty-five degrees and rearrange: the correlation is a *difference of measured
> intensities*. A handful of readings — through horizontal, diagonal and circular
> filters — hands us the entire polarization state.

> **Script note — a real error that was fixed here.** An earlier cut wrote
> `|E|² = |Eₓ|² + |E_y|² + 2Re(EₓE_y*)`. That is simply false: for *orthogonal*
> components the cross term is identically zero, and `⟨|E|²⟩ = Iₓ + I_y` exactly.
> Worse, it inverted the lesson — the entire reason an analyzer is needed is
> that the cross term is *absent* until you rotate the basis. (A cross term does
> appear when two beams of the *same* polarization interfere; that is a
> different setup and belongs to S9.)
>
> A still earlier cut staged this as a rotating analyzer feeding a detector next
> to a geometric `(a+b)²` square. The square is a lovely picture of the identity,
> but on screen it was never clear which tile answered to which term. Note the
> analyzer survives — as the projection `û_θ`, which is doing real work rather
> than acting as a prop.

---

## S5 — Statistics come from drift  ·  ~55 s
**Visual:** one beam followed into a tissue slab, everything hung off **depth**.
A marker walks through the scatterers; the polarization ellipse rides above it,
deforming *continuously* and dropping a faded ghost behind it at intervals (the
trail spreads in shape and tilt with depth); `P(z)` is plotted live underneath,
falling smoothly 1 → 0.06.

> So far, nothing has been statistical — a definite state is definite.
> Polarization becomes a *statistical* object only when that state drifts. So
> let's follow one beam into a piece of tissue. It goes in fully polarized: one
> sharp ellipse, P equals one. Then it starts scattering. Every grain it meets
> nudges the relationship between Eₓ and E_y a little, and the ellipse wanders —
> tilting, opening, closing. Look at the trail it leaves behind: the deeper it
> goes, the more the states spread. No single ellipse describes the light any
> more, so we must average. The coherence matrix — E times E-dagger, averaged —
> captures what survives. And the degree of polarization measures that spread:
> it falls smoothly from one toward zero with depth. Fully polarized at the
> surface; unpolarized in the depths.

> **Script note — the model, and what's honest about it.** At a given depth the
> light is a mixture over many photon paths, so the scene simulates an
> *ensemble*: 1600 realizations launched in the same pure state, each
> random-walking its Stokes direction. Because J is linear in the Stokes vector,
> the DOP of the average is just the length of the mean Stokes direction,
> `P(z) = |⟨n⟩|` — so P starts at exactly 1 and decays as the directions spread.
> The drawn ellipse is one representative realization.
>
> On continuity: the ensemble-averaged `P(z)` is **smooth** — propagation obeys a
> linear transfer equation, so nothing about it can make P jump. A *single*
> realization is not: microscopically each scattering event kicks the state
> discontinuously. Genuine discontinuities in P come from interfaces and optical
> elements (a polarizer snaps P to 1), not from propagation. P is also not
> always monotonic — Mie scattering's "polarization memory" lets circular
> outlive linear, and some media repolarize light.
>
> Drifting only the ellipse's *orientation* cannot depolarize at all: rotating an
> ellipse never changes its handedness, so that average is pinned at
> `P = 2ab/(a²+b²)`. An earlier cut did exactly that and could not get below 0.72.

---

## S6 — Phase sets the shape  ·  ~40 s
**Visual:** smooth analytic ellipse morphing as δ sweeps 0°→180°; phasor dot;
degree readout.

> Let's see how the two knobs shape the light. First, the *relative phase*. Hold
> the amplitudes equal and turn the phase up from zero. At zero, the field is
> pinned to a line — linear polarization. As the phase grows, the line opens into
> an ellipse; at ninety degrees it is a perfect circle; and beyond that it closes
> back down to a line, tilted the other way. Phase controls the *shape* — from
> line, to ellipse, to circle, and back.

---

## S7 — Amplitude sets the angle  ·  ~35 s
**Visual:** linearly polarized line; sweeping Aᵧ/Aₓ rotates it; angle readout.

> Now the other knob: the *amplitude ratio*. Keep the two components in phase — so
> the light stays linear — and change how much goes into y versus x. The line
> simply rotates. Its tilt angle is nothing but the arctangent of the amplitude
> ratio. Phase set the shape; amplitude sets the angle.

---

## S8 — The Poincaré sphere  ·  ~40 s
**Visual:** sphere with S1/S2/S3 axes; H, +45, circular, unpolarized states plotted.

> Every one of these states — every shape, every angle, every degree of
> polarization — is captured by three numbers, the Stokes parameters. Plot them,
> and something elegant appears: the Poincaré sphere. Linear states live on the
> equator, circular states at the poles, and everything fully polarized sits on the
> surface. Drift pulls a state *inward*; completely unpolarized light sits dead at
> the center. One point, one state of light.

---

## S9 — Three faces of one correlation  ·  ~60 s
**Visual:** Fresnel–Arago cold open (parallel → fringes, perpendicular → none);
then the master correlation and its three slices (component / time / space).

> We've now mapped polarization completely. But look at what every step had in
> common: a *correlation* — how the two components, Eₓ and E_y, relate. That idea
> is bigger than polarization. Here's the clue: interfere two beams — parallel
> polarizations give fringes, perpendicular give none. Polarization is secretly
> controlling *interference*. Why? Because interference is a correlation too. Take
> the field's correlation with itself — E here, E there. Correlate the two
> *components*, and you get polarization. Correlate across *time*, and you get
> temporal coherence — how long the wave stays in step with itself. Correlate
> across *space*, and you get spatial coherence. Three phenomena — one correlation.

---

## S10 — The unified matrix  ·  ~45 s
**Visual:** two points r₁, r₂; cross-spectral density `W_ij(r₁,r₂,ω)`; Wolf's η;
then r₂ slides onto r₁ giving `J(r) = W(r,r)`.

> To carry all three at once, we let each entry of our matrix connect not one
> point, but two. That is the cross-spectral density matrix, W — the heart of the
> modern, unified theory of coherence and polarization. Its single degree of
> coherence, eta, measures how well the field at two points marches together. And
> when the two points merge into one, W collapses back to the coherence matrix J we
> started with. Polarization is simply coherence, at a single point — two faces of
> one object.

---

## S11 — What we learned (conclusion)  ·  ~50 s
**Visual:** a clean recap — key phrases/icons from earlier scenes assemble in
sequence (two phasors → energy readout → drift/DOP → sphere → the three slices),
landing on the correlation `⟨Eᵢ*Eⱼ⟩`.

> Let's retrace the path. We began with a field too fast to ever watch. So we made
> a choice — a basis, Eₓ and E_y — and asked not what the field *is* at an instant,
> but how its parts *correlate*. Energy detection made those correlations
> measurable. A definite correlation is a real, sharp polarization; and when it
> drifts — when light scatters through matter — polarization becomes statistical,
> and the degree of polarization measures that drift. Phase set the shape, amplitude
> set the angle, and every state became a single point on a sphere. And in the end,
> polarization was never alone — it is one face of the coherence of light, sliced
> across component, time, and space. From two phasors, a whole picture of light.

---

## Timing summary

| Scene | Content | Target |
|------:|---------|-------:|
| S1 | light you can't watch | 35 s |
| S2 | why the electric field | 50 s |
| S3 | two phasors | 50 s |
| S4 | read it out with energy | 55 s |
| S5 | statistics from drift | 55 s |
| S6 | phase sets the shape | 40 s |
| S7 | amplitude sets the angle | 35 s |
| S8 | Poincaré sphere | 40 s |
| S9 | three faces of one correlation | 60 s |
| S10 | the unified matrix | 45 s |
| S11 | what we learned (conclusion) | 50 s |
| **Total** | | **≈ 8 min 55 s** |
