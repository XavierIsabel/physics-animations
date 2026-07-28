# Episode 2: What does matter actually do to light? — script & timings

> Part of a four-episode series; see `SERIES-PLAN.md` at the repo root.
> Directory numbers are creation order, not episode order (Ep 1 is
> `02_polarization`, Ep 4 is `03_coherence`), matching the repo's rule that
> nothing is ever renumbered once it is cross-referenced.

Narration paced at ~135 words/min. Each scene lists its **target duration**, what
is on screen, and the word-for-word narration. Scene durations are set from the
word counts, plus ~10% air.

**Status: all 14 scenes built, verified and paced. 13 min 46 s.**

## The one idea

There is a single mechanism, and everything in the episode is a consequence of
it: **light drives charges, and driven charges radiate.** Refraction is the
forward sum of what they radiate; reflection is the backward sum; polarization
effects come from the fact that a bound charge cannot move equally in every
direction, and from the fact that a charge radiates nothing along its own axis.

## The spine

Each construct is forced by an obstruction, never introduced:

```
light is slow in glass, but between the atoms there is only vacuum
  -> so "slow" must be a property of a SUM, not of any wavelet
  -> the same charges radiate backwards: that is the reflection
  -> a bound charge does not move along the push  (anisotropy)
  -> a charge radiates NOTHING along its own axis (the null)
       -> the sky at 90 deg     -> reflection prefers a polarization
       -> Brewster: the null aimed exactly at the observer
  -> the response differs in TIMING too      -> the wave plate
  -> and in DAMPING                          -> the polarizer
  -> one geometry vs an ensemble of them     -> glass vs milk
  -> a Jones matrix CANNOT reduce P, yet we watched P fall
       -> that impossibility forces Mueller
```

## Conventions carried from Episode 1

`e^{+iωt}`; `J[i,j] = <E_i E_j*>`; S3 sign and the quarter-wave plate
`diag(1, -i)` quoted together; "depolarization" never "drift"; "project" never
"mix". The Poincaré sphere returns as the continuity device, and S5's tissue
journey is re-explained as the ball contracting.

## House style

Title Case question pinned top, sentence case takeaway pinned bottom, at most
two captions, no dashes on screen, prose sans and mathematics the only serif.
Formalism arrives in S12 and S13 and nowhere earlier.

---

## S1 — Why Does Light Slow Down in Glass?  ·  ~64 s
**On screen:** a beam entering a slab drawn as a sparse lattice of charges with
visible *vacuum* between them. Each charge, as the wave reaches it, starts
oscillating and emits a circular wavelet; each wavelet visibly propagates at the
same speed as the incident wave (a pace marker proves it). Below, the running
sum: a wave of the same frequency whose crests sit progressively further behind
the vacuum reference wave the deeper it goes. A phase-lag readout climbs.
**Bottom:** "Nothing travelled slower: the delay accumulates".

> Light goes slower in glass. Everyone learns that. But look closely at what
> glass actually is: a sparse scattering of charges, and between them, vacuum.
> In vacuum light travels at c. Always. There is nothing in there to slow
> anything down. So what is really going on? The incoming wave drives every
> charge it passes, and a driven charge radiates. Each of those little wavelets
> also travels at c. But they are launched a quarter cycle behind the wave that
> drove them. Add them back to the original and you get a wave of the same
> frequency, very slightly delayed. Go deeper, more charges contribute, and the
> delay piles up. Nothing ever travelled slower than light. The delay
> accumulates, and the accumulated delay is what we call an index of refraction.

> **Script note, the quarter cycle is the whole trick.** A thin slab multiplies
> the field by `exp(-i(n-1)ωΔz/c)`, which to first order is
> `1 - i(n-1)(ω/c)Δz`. The added piece is `-i` times the driver: exactly 90°
> out of phase, and proportional to thickness. Checked against the exact
> exponential: at Δz = 5 nm the thin-slab form is right to 3.6e-4, at 20 nm to
> 5.7e-3, at 80 nm it has visibly broken down (9.1e-2), which is worth knowing
> before choosing how thick to draw the slab. For n = 1.5 at 589 nm the lag over
> 1 μm is 5.334 rad, about 306°.
>
> **Do not say "absorbed and re-emitted".** That is the relay picture and it is
> wrong: it would randomize direction and phase and destroy the beam. This is
> forced scattering, coherent with the driver, and the scene must show the
> wavelets adding, not a bucket brigade.
>
> **The honest name** for this is the Ewald-Oseen extinction theorem: inside the
> medium the radiated field also exactly cancels the original vacuum-speed wave
> and replaces it with the slow one. That cancellation is a nice thing to show,
> but it is a second idea; keep it out unless S1 turns out to run short.

---

## S2 — So Where Does the Reflection Come From?  ·  ~43 s
**On screen:** the same slab, camera pulled back. The wavelets now drawn in both
directions; the forward family sums to the transmitted beam (already built in
S1, kept faint), and the backward family is assembled crest by crest into the
reflected beam. Nothing is ever drawn turning round at the surface.
**Bottom:** "Reflected light is new light, made by the surface".

> Then where does the reflection come from? Nothing bounced. The same charges
> radiate backwards as well as forwards, and those backward wavelets add up too.
> That sum is the reflected beam. It was never the original wave turning round.
> It is new light, manufactured by the surface. And this is the thing to hold on
> to for the rest of the episode. Every single thing matter does to light, it
> does by driving charges and letting them radiate. Reflection, refraction,
> colour, polarization. One mechanism, the whole way down.

> **Script note.** This scene exists to kill the bouncing-ball picture before
> any polarization argument is attempted, because every later scene reasons
> about *where the driven charges are pointing relative to the observer*, which
> is meaningless if the viewer still thinks light reflects like a billiard ball.

---

## S3 — If Matter Only Wiggles Charges, Why Does Polarization Change?  ·  ~63 s
**On screen:** one charge in an anisotropic binding, drawn as an elliptical
potential well (soft axis long, stiff axis short). An E arrow pushes at 45°; the
displacement arrow does **not** follow it, but swings toward the soft axis, with
the angle between push and response labelled live. Then the radiated wave leaves
polarized along the *response*, and a ghost of the incident polarization stays on
screen so the two can be compared.
**Bottom:** "The charge radiates along the way it moved, not the way it was pushed".

> Here is the puzzle. If all matter does is shake charges along the electric
> field, and shaken charges radiate, then the light coming out should be
> polarized just like the light going in. Nothing should ever change. But it
> does. The missing ingredient is that a bound charge is not free to move
> equally in every direction. It sits in a structure. Push it one way and it
> gives easily. Push it another and it is stiff. So when the field pushes at an
> angle, the charge does not move along the push. It slides toward the easy
> direction. And the light it radiates is polarized along the way it actually
> moved, not the way it was pushed. Everything else in this episode comes out of
> that one sentence.

> **Script note.** This is the load-bearing scene: S6, S7, S8 and S9 are all
> consequences. Resist putting the susceptibility tensor on screen. It is the
> bookkeeping for this picture and it belongs in S12, if anywhere.

---

## S4 — Which Way Does a Wiggling Charge Not Radiate?  ·  ~55 s
**On screen:** a single charge oscillating vertically, with the `sin²Θ` radiation
pattern drawn as a lobed field around it. An observer marker orbits from the
equator up toward the axis; a live brightness bar tracks what that observer sees,
falling to exactly zero on axis. At the top the marker sees the charge only
end on, and the charge's apparent motion is a point.
**Bottom:** "A dipole radiates nothing along its own axis".

> There is a second fact about a radiating charge, and it does most of the work
> from here on. A charge shaking back and forth does not radiate equally in all
> directions. Look at it from the side, square on to the motion, and you see it
> moving, and you see bright light. Now swing around toward the line it is
> shaking along. The motion you see foreshortens, and the light dims. Keep going
> until you are looking straight down that line, end on. Now the charge is not
> moving across your view at all. There is nothing to see. A dipole radiates
> nothing along its own axis. Not a little. Nothing.

> **Script note.** The "apparent motion across your line of sight" framing is
> doing real work: it makes the null obvious rather than a formula to accept,
> and it is exactly the projection the `sin Θ` factor represents. Show the
> foreshortening explicitly. The word "nothing" is literal here and it must stay
> literal, because S7 depends on the null being exact rather than merely small.

---

## S5 — Why Does the Sky Come Out Polarized?  ·  ~53 s
**On screen:** the sun off to one side, one molecule high in the air, and an
observer on the ground at 90° to the sunlight. The molecule is driven in the two
directions transverse to the sunlight: one is drawn shining toward the observer,
the other is pointing straight at them and drawn dark, reusing S4's null. A
polarizer held up to the sky patch, rotated, shows the transmitted brightness
swinging deeply.
**Bottom:** "Look at 90° to the sun and one of the two directions is aimed at you".

> Take that fact outside. Sunlight arrives at a molecule high in the atmosphere
> unpolarized, and drives it every which way across the beam. The molecule
> re-radiates, and that scattered light is what we see as sky. Now look at a
> patch of sky ninety degrees away from the sun. Those charges are being driven
> in the plane across the sunlight, and from where you are standing one of those
> two directions points straight at you. You are looking down its axis, so it
> sends you nothing. Only the other one reaches you. The sky at ninety degrees
> from the sun is strongly polarized, and bees navigate by it.

> **Script note, be honest about the number.** For an ideal single dipole
> scatterer the DOP at 90° is exactly 1.000 (verified: I_par = cos²Θ against
> I_perp = 1, giving DOP = 0.000, 0.600 and 1.000 at 0°, 60° and 90°). The real
> sky peaks around 0.75 to 0.80, because multiple scattering, aerosols and light
> bouncing off the ground all feed the other component. The narration says
> "strongly polarized", not "perfectly", for exactly this reason. If a number
> ever goes on screen it must be the real one with the idealization named.
>
> This scene is placed before the surface scenes deliberately: it is the
> simplest possible use of the null, one scatterer and one observer, so the
> surface case is an escalation rather than a first encounter.

---

## S6 — Why Does a Reflection Prefer One Polarization?  ·  ~60 s
**On screen:** an interface in cross section, with incident, reflected and
transmitted rays. Just under the surface, two families of driven charges: the
out-of-plane ones drawn as dots with motion into and out of the page, the
in-plane ones as arrows lying in the picture. A brightness indicator on each
family shows what it sends toward the *reflected* direction as the incidence
angle is swept. The out-of-plane family stays bright; the in-plane family dims.
A DOP readout for the reflected beam climbs.
**Bottom:** "The reflection is always richer in one polarization".

> Now put those two facts together at a surface. Unpolarized light arrives, so
> the charges just under the surface get driven every which way. Split that into
> two cases. Light polarized across the plane of this picture drives the charges
> across the picture, and from where the reflection goes, you are looking at
> those charges side on. They shine straight at you. Light polarized in the
> plane drives the charges in the plane, and as we swing the geometry round, the
> reflected direction begins to line up with the way those charges are moving.
> They dim. So the reflection is always richer in one polarization than the
> other. That is not a special material. It is just the shape of the radiation
> pattern.

> **Script note, verified numbers** (air to glass, n = 1.5). Reflected DOP for
> unpolarized input: 0.094 at 15°, 0.392 at 30°, 0.832 at 45°, 1.000 at 56.31°,
> 0.752 at 70°, 0.195 at 85°. Note it is *not* monotonic: it peaks at Brewster
> and falls away again toward grazing, which the sweep should show rather than
> stopping at the peak.
>
> The words "s" and "p" are deliberately not used on screen. "Across the
> picture" and "in the plane" say the same thing without a lookup.

---

## S7 — Is There an Angle Where the Null Is Exact?  ·  ~56 s
**On screen:** the same geometry, now sweeping to Brewster. A right-angle marker
appears between the reflected and transmitted rays exactly when the in-plane
dipole arrow becomes parallel to the reflected ray. The reflected in-plane
brightness hits exactly zero; the readout reads 0.0000. A rotating analyzer on
the reflected beam shows it extinguishing completely at one setting.
**Bottom:** "Nothing cancelled: there was nothing emitted that way".

> So is there an angle where those in plane charges point exactly at the
> reflected beam? There is, and it is pure geometry. Swing the incidence angle
> until the reflected ray and the transmitted ray sit at right angles to each
> other. The in plane charges are driven at right angles to the transmitted ray,
> and that puts them pointing exactly along the reflected ray. You are looking
> straight down their axis. Nothing comes out that way. At that angle, about
> fifty six degrees for glass, the reflection is perfectly polarized. Notice
> that nothing cancelled. There was never anything there to cancel. And yes,
> this is why polarized sunglasses kill the glare off a road.

> **Script note, the geometry is exact and worth drawing as such.**
> `θ_B = arctan(n₂/n₁) = 56.31°`, `θ_t = 33.69°`, and their sum is 90.0000°.
> In vectors: the transmitted ray is (0.5547, −0.8321), the in-plane dipole axis
> is perpendicular to it at (0.8321, 0.5547), and the reflected ray is
> (0.8321, 0.5547) — the *same vector*, to 1e-6. `r_p = 6.7e-17`, i.e. zero;
> `r_s = −0.3846`, i.e. not. The scene should let the viewer see the two arrows
> become one, because that coincidence *is* Brewster's law.
>
> **Sunglasses get one sentence** and no visual, per the series rule that they
> are a corollary and not a framing device.

---

## S8 — Why Reshape the Ellipse Instead of Filtering It?  ·  ~61 s
**On screen:** back to S3's anisotropic charge, but now the two axes are driven
side by side and their *responses* are plotted against time: same amplitude,
different lag. Then the two components recombine and the outgoing ellipse is
drawn deforming as the accumulated retardance grows with thickness, with the
incoming ellipse held as a ghost for comparison. A quarter-wave marker is
flagged as it passes.
**Bottom:** "Same sizes, different relative phase: a new ellipse".

> So far the material has been picking a favourite: pass one polarization more
> than the other. Some materials do something stranger. They take an ellipse in
> and hand you a different ellipse out, without dimming either component at all.
> Where does that come from? Go back to the charge in its structure. We said it
> moves more easily along one axis than the other. But easily does not only mean
> further. It also means sooner. The stiff direction lags behind. So the two
> components come out with the sizes they went in with, and a different relative
> phase. And relative phase, from the first episode, is exactly what sets the
> shape of the ellipse. One axis fast, one axis slow. That is a wave plate.

> **Script note, thickness numbers.** At 589 nm, calcite (n_o 1.658, n_e 1.486,
> Δn 0.172) reaches quarter-wave in **0.86 μm**, which is thinner than anyone
> cuts; quartz (Δn 0.0091) needs **16.18 μm**, which is a real plate. If the
> scene puts a thickness on screen it should be the quartz one, or say plainly
> that practical plates are multiple-order. Implying a waveplate is a thin chip
> of calcite would be a quiet falsehood.
>
> The callback to Episode 1 is load-bearing: "relative phase sets the shape" is
> S6 of Ep 1 and the viewer has watched it. Quote that beat visually.

---

## S9 — Why Does a Polarizer Absorb the Other Half?  ·  ~66 s
**On screen:** the picket-fence intuition first, drawn honestly as most people
imagine it: a rope wave slipping through a slotted fence. Then the real thing: a
grid of fine parallel wires. Field along the wires drives charges freely along
them, drawn heating and back-radiating, and that component dies. Field across
the wires barely moves anything and passes. The transmission axis is then marked
and it is **perpendicular** to the wires, with the wrong guess struck out.
**Bottom:** "It transmits the axis its charges cannot move along".

> We have explained the wave plate: two axes, two delays. The other kind of
> element, the polarizer, we have only described. Where does it actually come
> from? Almost everyone pictures a picket fence, with light slipping through the
> slots like a rope through a railing. It is a lovely picture and it is exactly
> backwards. Take a grid of fine parallel wires. Line the field up along the
> wires and the charges are free to run up and down them. They get driven hard,
> and that energy goes into heat and back-radiation, so that component is
> removed. Turn the field across the wires and the charges have nowhere to go.
> They barely move, they barely radiate, and the light sails through. The axis a
> polarizer transmits is the axis along which its charges cannot move.

> **Script note, why this scene exists.** Without it the episode explains
> retarders and merely *asserts* diattenuators, and S12's "rotate or pull" would
> have a mechanism for the rotate and none for the pull. It also supplies the
> damping half of the response: S3 gave the charge a direction-dependent
> stiffness, and this gives it a direction-dependent *loss*.
>
> **The picket fence is worth showing and demolishing**, not just skipping. It
> is the one intuition nearly every viewer arrives with, it predicts the
> opposite of the truth, and the mechanism this episode has been building is
> exactly what settles it. That is a demonstration, not a caption.

---

## S10 — Why Does Light Depolarize in Milk but Not Glass?  ·  ~63 s
**On screen:** two slabs side by side, same charges, same driving. Left (glass):
every scatterer in the same geometry, dipoles aligned, wavelets in step, one
sharp ellipse out, P = 1.00. Right (milk): a handful of photon paths, each
zig-zagging through its own random sequence, each arriving with its own
perfectly sharp but *different* ellipse; the fan of them is then averaged into
one faint blob. Two P readouts.
**Bottom:** "One geometry, or an ensemble of them".

> Glass is full of charges being driven and re-radiating, and light comes out of
> it still perfectly polarized. Milk is also full of charges being driven and
> re-radiating, and light comes out of it with no polarization at all. Same
> mechanism, opposite outcome. The difference is not what any one scatterer
> does. It is whether they all do the same thing. In glass every charge sits in
> the same beam in the same geometry and re-radiates in step, so their
> contributions add coherently and one definite transformation acts on the whole
> beam. In milk, every photon takes its own path through its own sequence of
> scattering events, each with its own random geometry. There is no single
> transformation any more. There is an ensemble of them.

> **Script note.** Reuse Episode 1's model exactly, so the two episodes cannot
> disagree: each realization random-walks its Stokes direction and
> `P = |<n>|`. Verified decay for 4000 realizations: P = 1.000, 0.807, 0.653,
> 0.431, 0.288, 0.156, 0.068 after 0, 1, 2, 4, 6, 9 and 12 events. Every
> individual realization stays at P = 1 throughout; only the average falls.
> That distinction is the whole of S11, so the animation must show individual
> sharp ellipses, never a single blurry one.

---

## S11 — So Is Depolarized Light Damaged?  ·  ~54 s
**On screen:** the fan of individual outgoing ellipses from S10, each labelled
P = 1.00 and each perfectly sharp. They are averaged, and only the *average*
goes soft, P falling to 0.07. An energy tally beside it does not move. Then one
beat of recovery: select a subset of the ensemble and its P jumps back up.
**Bottom:** "The correlation was spread, not destroyed".

> So has something been destroyed? It is tempting to think so. But follow one
> photon along its path through the milk. At every single event its polarization
> is transformed sharply and completely. It arrives in a definite state and it
> leaves in a definite state. Nothing along the way is fuzzy, and no energy is
> lost. Every individual realization is still fully polarized. What we call
> depolarized light is what you get when you average over an ensemble of them.
> Depolarization is not damage. It is that one correlation spread out across
> many different transformations. And because it was only spread, and not
> destroyed, some of it can be gathered back.

> **Script note.** The recovery beat should be honest about *how*: you recover
> polarization by selecting a sub-ensemble (gating on path length, angle or
> time), not by undoing the scattering. Polarization-gated imaging is the real
> application and it is exactly this. Keep the energy tally on screen while P
> falls, because "no energy is lost" is the claim most viewers will doubt.

---

## S12 — Can One Matrix Hold All of This?  ·  ~61 s
**On screen:** the Poincaré sphere returns from Episode 1, same look, several
states plotted. A retarder is applied and the whole ball turns rigidly, every
dot moving together, `|S|` readout pinned at 1.00. Then a diattenuator, and the
dots slide *across the surface* toward one favoured state, `|S|` still 1.00.
The 2×2 Jones matrix writes in beside it, last.
**Bottom:** "Every fixed element is a rotation, a pull, or both".

> Now, and only now, is it worth writing this down. For one fixed piece of
> matter in one fixed geometry, everything we have seen is a linear map: two
> components in, two components out. Two by two, complex. That is a Jones
> matrix. And there turn out to be only two things it can do. It can delay one
> axis relative to the other, which is the wave plate, and on the Poincaré
> sphere that is a rotation, the whole ball turning rigidly. Or it can pass one
> axis more than the other, which is the polarizer, and on the sphere that drags
> every point across the surface toward one favoured state. Rotate, or pull.
> Every fixed optical element is some combination of those two.

> **Script note, verified.** A retarder with fast axis along x acting on +45
> linear takes (S1,S2,S3) through (0, 1, 0), (0, 0.707, 0.707), (0, 0, 1),
> (0, −0.707, 0.707), (0, −1, 0) as retardance runs 0° to 180°: a rotation about
> S1 by exactly the retardance, with |S| = 1.0000 throughout. A diattenuator
> passing y at 1.0, 0.7, 0.4, 0.1, 0.0 takes it to S1 = 0, 0.342, 0.724, 0.980,
> 1.000 with |S| = 1.0000 throughout. **Both keep the point on the surface**,
> which is the setup for S13 and must be visible here, not merely stated.
>
> The formalism arrives fourteen minutes into the series' second episode and
> after every mechanism it encodes. Keep it that way.

---

## S13 — Why Isn't One Matrix Enough?  ·  ~76 s
**On screen:** the sphere with the surface highlighted as a surface. A sequence
of arbitrary Jones matrices is thrown at a point and it skates around, never
leaving the shell. Then Episode 1's tissue journey is replayed beside it, the
point visibly sinking inward to the centre. The two are put side by side: one
cannot do what the other plainly did. Only then does the 4×4 Mueller matrix
write in, acting on the four measured energies from Ep 1's S4b.
**Bottom:** "An ensemble of geometries needs a bigger object".

> But look hard at what both of those did. Rotate, and every point stays on the
> surface. Pull, and every point stays on the surface. A Jones matrix takes a
> definite state to a definite state, so a point that starts on the surface can
> never end up inside it. It cannot reduce the degree of polarization. Not by a
> little. Ever. And yet we watched exactly that happen: light entering tissue at
> P equals one and leaving near zero, the point sinking into the middle of the
> ball. So no Jones matrix describes milk. What we need is not a map of the
> surface at all. It has to act on the four measured energies directly, and it
> has to be able to shrink the ball. That is a Mueller matrix: four by four,
> real, acting on the Stokes vector. Jones is what one geometry does. Mueller is
> what an ensemble of geometries does.

> **Script note, this is the episode's impossibility and it is exact.** If J is
> pure it has rank 1, so `M J M†` has rank ≤ 1, so its determinant is zero, so
> P = 1. Verified over 4000 random Jones matrices applied to random pure states:
> `max |P − 1| = 3.3e-15`. There is no approximation and no "usually" here.
> Contrast a depolarizing Mueller matrix `diag(1, d, d, d)` with d = 0.4, which
> takes H, circular and +45 all from P = 1.00 to P = 0.40.
>
> **The callback must be to what Episode 1 actually showed** (`s5_drift`, P
> falling from 1 to 0.06 through tissue), not to a paraphrase. Ep 1's verified
> figure is 0.06; quote that.

---

## S14 — What Did We Learn?  ·  ~52 s
**On screen:** a montage in play order, **eight** thumbnails collapsing inward
onto a single icon: a charge being driven, radiating. **Bottom:** "One
mechanism: driven charges radiate". Then a next-episode teaser keeping the house
structure, quoting a beat the viewer has seen: a helix, and a polarization plane
turning as it passes through, under "Next episode", landing on "How matter tells
left from right".

> One mechanism, the whole way down. Light drives charges, and driven charges
> radiate. Everything else was a consequence. The interference of those wavelets
> is refraction. Their backward sum is reflection. That a charge cannot move
> equally in every direction is why reflection prefers a polarization, and why a
> wave plate reshapes the ellipse. That a charge radiates nothing along its own
> axis is Brewster's angle. And whether every scatterer shares one geometry or
> each gets its own is the entire difference between glass and milk, and between
> a Jones matrix and a Mueller matrix. Next time, a harder question. How can
> matter tell left from right?

> **Script note, eight thumbnails and not fourteen.** Five columns would drop
> the shared caption fit factor under the composition auditor's 0.80 "shrunk to
> fit" threshold, which is the same wall Episode 1's recap hit. A recap does not
> have to be exhaustive to retrace the path, and the eight chosen are the beats
> the narration actually names; S5 folds into S4's null, S6 into S7's angle, and
> S11 into S10's ensemble.
>
> The montage order must match play order and be re-checked if scenes are ever
> reordered: Episode 1's recap silently went stale exactly that way, and the
> module docstring now says so. The teaser quotes the next episode's subject
> directly, never a beat that was cut.

---

## Timing summary

| # | Scene | Question | Target | Actual |
|--:|------:|----------|-------:|-------:|
| 1 | S1 | Why does light slow down in glass? | 64 s | 63.5 |
| 2 | S2 | So where does the reflection come from? | 43 s | 43.3 |
| 3 | S3 | If matter only wiggles charges, why does polarization change? | 63 s | 62.5 |
| 4 | S4 | Which way does a wiggling charge not radiate? | 55 s | 55.0 |
| 5 | S5 | Why does the sky come out polarized? | 53 s | 53.0 |
| 6 | S6 | Why does a reflection prefer one polarization? | 60 s | 59.9 |
| 7 | S7 | Is there an angle where the null is exact? | 56 s | 56.0 |
| 8 | S8 | Why reshape the ellipse instead of filtering it? | 61 s | 61.1 |
| 9 | S9 | Why does a polarizer absorb the other half? | 66 s | 66.0 |
| 10 | S10 | Why milk and not glass? | 63 s | 63.0 |
| 11 | S11 | So is depolarized light damaged? | 54 s | 54.0 |
| 12 | S12 | Can one matrix hold all of this? | 61 s | 61.0 |
| 13 | S13 | Why isn't one matrix enough? | 76 s | 76.0 |
| 14 | S14 | What did we learn? | 52 s | 52.0 |
| | **Total** | | | **13 min 46 s** |

Every scene is within ~1 s of its target (worst: S1 at -0.5 s).

**On the length.** `SERIES-PLAN.md` estimated 18 to 20 minutes. Two scenes were
added during scripting because the chain had real gaps, not to reach a number:
S5 (the sky) pays off the dipole null on a single scatterer before the harder
surface case, and S9 (the polarizer) supplies the mechanism for diattenuation,
without which S12's "rotate or pull" would explain only the rotate. With both,
the chain is complete at ~13:45.

Getting to 18 minutes honestly would need further *questions*, not longer holds.
The candidates, in the order they would earn their place:

1. **Why does total internal reflection make circular light?** The phase shift
   on TIR is polarization dependent, which is a Fresnel rhomb. Same mechanism,
   genuinely about polarization, and it would sit after S7.
2. **Why does a metal mirror barely polarize?** Free charges rather than bound
   ones. Fits after S9 and completes the response picture.
3. **Why is the index different for different colours?** Dispersion, from how
   close the driving frequency sits to the binding resonance. Same one
   mechanism, but it is not about polarization, so it is the weakest fit and
   would be the first to cut.

Recommendation: build the 14 as scripted. Add (1) and (2) only if the episode
wants length, and leave (3) out.
