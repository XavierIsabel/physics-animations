# Episode III·1: Counting Photons — How little light can you see? — script & timings

> Strand III of *Reading Matter with Light*; see `SERIES-PLAN.md` at the repo
> root. Directory numbers are creation order, not play order (I·1 is
> `02_polarization`, I·2 is `03_coherence`, II·1 is `04_matter`), matching the
> repo's rule that nothing is ever renumbered once it is cross-referenced.
>
> Source material: `understanding-light-detectors.md` at the repo root, Parts 1,
> 4, 5, 7 and Appendix A. Parts 2, 3 and 6 are deliberately out of scope and are
> recorded in `SERIES-PLAN.md` under "Recorded, not built".

Narration paced at ~135 words/min. Each scene lists its **target duration**, what
is on screen, and the word-for-word narration. Scene durations are set from the
word counts, plus ~10% air.

**Status: COMPLETE. All 14 scenes built, audited, frame-checked and paced.
1,720 words, 13 min 59 s.**

## The one idea

A detector turns photons into electrons, and every design choice in the field is
one of three answers to a single fact: **one electron is unmeasurable.** Follow
that far enough and you hit a floor that belongs to the light rather than to any
instrument — which changes what "a better detector" even means.

## The spine

Each construct is forced by an obstruction, never introduced:

```
light arrives in countable lumps, and a detector only ever counts them
  -> one photon frees exactly ONE electron
  -> any amplifier's own hiss is worth thousands of electrons     <- THE OBSTRUCTION
  -> so there are exactly three escapes: multiply / accumulate / use more light
        multiply    -> the PMT cascade ... but each stage is a coin flip
        accumulate  -> the bucket ... but heat fills the same bucket
        more light  -> the honest photodiode ... but QE is not sensitivity
  -> "just use more light" invites: how much more? is there a floor?
  -> YES: the count itself scatters as sqrt(N)                    <- THE IMPOSSIBILITY
          swap the detector and the scatter does not move: it is in the light
  -> which REDEFINES winning: not less noise, but detector noise BELOW the light's
  -> and the crossover has a wrong side: above ~2 e-/pixel/frame gain HURTS
  -> so buy a better detector? no: etendue says you never had the photons
  -> and the budget was fixed by the sample before you switched anything on
```

## The recurring object

**Three glasses under a UV lamp: tonic water, olive oil, milk.** Bright, faint,
and buried in scatter. Each of the three escapes claims one glass. I·1's
recurring object was the correlation drawn as an area, II·1's was a driven
charge; this episode's is that row. A scene that cannot be traced back to it does
not belong.

## Conventions carried from earlier episodes

Milk returns from II·1's S10, where it was the depolarizing scatterer; here it is
the faint, diffuse, self-destroying sample. The obstruction in S1 is the same
*shape* as I·1's opening ("you cannot watch E(t)") about a different quantity,
and is quoted as such. "Photons", never "particles of light". "Read noise" and
"dark current" keep their standard names; "the light's own randomness" is
preferred to "shot noise" until S10 names it.

## House style

Title Case question pinned top, sentence case takeaway pinned bottom, at most two
captions, no dashes on screen, prose sans and mathematics the only serif.
Formalism arrives in S14 and nowhere earlier: the SNR equation is the one hero
equation, and it appears only once the three regimes it describes have each been
watched.

---

## S1 — What Is the Smallest Amount of Light?  ·  ~54 s

**On screen:** three glasses in a row under a UV lamp — tonic water glowing
strong blue, olive oil a deep faint red, milk a dim greenish haze smeared through
its own scatter. A lamp-power slider drops. As it falls the glow of the tonic
water stops being smooth and resolves into discrete flashes appearing at random
positions and random times. **Bottom:** "Dim enough, and light is countable".

> Three glasses under an ultraviolet lamp. Tonic water blazes blue. Olive oil
> answers in deep red, much fainter. Milk barely answers at all. Now turn the
> lamp down. And down again. The blue does not fade smoothly. It breaks apart.
> What was a glow becomes a scatter of separate flashes, arriving at random, one
> at a time. That is the fact the rest of this hangs off: light arrives in
> countable lumps. And notice what the detector is not doing. It never sees the
> wave underneath. It cannot: the field wiggles five hundred trillion times a
> second. All it can do is count how many lumps landed while it was looking.

*(111 words · 49 s spoken)*

---

## S2 — How Do You Weigh One Electron?  ·  ~55 s

**On screen:** one flash from S1 enters a slab; one electron pops free, labelled
`1.6 × 10⁻¹⁹ C`. A wire and an amplifier are drawn on. The amplifier's baseline
appears as a jittering trace — **drawn to the same scale**, thousands of
electrons tall. The single electron's step is a line so short it disappears into
the jitter. **Bottom:** "One electron is smaller than the noise of anything you
connect to it".

> Follow one of those flashes in. The photon is absorbed and it frees exactly one
> electron. One. That is the whole conversion, and it is where the trouble
> starts, because a single electron is an absurdly small amount of charge. Now
> connect a wire, and an amplifier, because you have to: an electron sitting in
> a semiconductor is not a number, and something has to turn it into one. But
> every amplifier has its own electrical hiss, and that hiss is typically worth
> thousands of electrons. Watch what happens when we draw both to the same
> scale. There is the amplifier's noise. Somewhere inside it is your electron.
> You will never find it.

*(113 words · 50 s spoken)*

---

## S3 — What Are Your Only Three Options?  ·  ~46 s

**On screen:** the S2 picture reduced to its bones — one electron against a noise
floor. Three branches grow out of it, each visibly attacking a different part of
the picture: one enlarges the electron *before* the wire, one collects many
electrons *before* the amplifier, one increases the arrival rate at the front.
Each branch ends on one of the three glasses. **Bottom:** "Three escapes, and
every detector ever built is one of them".

> So the problem is precise. One electron, against a noise floor of thousands.
> And that shape tells you your options, because there are only three places to
> attack it. Make the electron bigger before it ever reaches the wire: multiply
> it. Or stop measuring one at a time, pile them up, and read once: accumulate
> them. Or change the problem and bring more light. These are not three brands of
> the same thing. They are three answers to one physics problem, and which one is
> right depends entirely on which glass you are pointing at.

*(95 words · 42 s spoken)*

---

## S4 — How Do You Turn One Electron Into a Million?  ·  ~57 s

**On screen:** the multiply branch opens into a photomultiplier. Photon strikes
the photocathode, the electron is ejected *out of the solid into vacuum*, a
voltage arrow accelerates it into the first dynode, and it splashes four loose.
Then sixteen, sixty-four, and the count runs away to ~10⁶ at the anode. The S2
amplifier hiss returns **at the identical scale**, now dwarfed by the pulse.
**Bottom:** "Multiply before the wire, and the amplifier stops mattering".

> Take the first route. A photon hits a thin coating inside an evacuated tube and
> knocks an electron clean out of the solid, into vacuum. Now you have a
> free-flying electron and a few hundred volts to play with. Accelerate it into a
> metal plate; it arrives hard enough to splash three or four more loose.
> Accelerate those into the next plate. Do that ten times over, and one electron
> has become a million. All of it happened in vacuum, before any wire touched it.
> Now bring back the amplifier's hiss, at exactly the scale it had before. It has
> not changed at all. It has simply stopped mattering. This is how you detect a
> single photon.

*(117 words · 52 s spoken)*

---

## S5 — What Does Multiplication Cost?  ·  ~67 s

**On screen:** the same cascade, run five times from five identical single
photons. Five visibly different totals. A pulse-height histogram builds beside
it, and it is *wide*. Then two variants split off: an avalanche photodiode
(proportional output, visible fuzz) and a Geiger-mode device (every pulse
identical, followed by a dead-time bar during which arriving photons are drawn
falling through unrecorded). **Bottom:** "Gain is never free: the cascade adds a
randomness of its own".

> But look closely at that cascade. Whether any particular collision knocks
> another electron loose is a coin flip. So run it again, from an identical
> single photon. And again. Same input, wildly different totals. The
> multiplication amplified your signal and added a randomness that was not there
> before. Gain is never free. Push the voltage only a little and you get an
> avalanche photodiode: still proportional, still fuzzy, and only worth using
> when the readout would otherwise win. Push it past breakdown and you get
> something different in kind. One photon triggers a runaway, and every pulse
> comes out identical. You have thrown away how much light arrived and bought
> certainty that some did, plus timing to tens of picoseconds. The price is the
> pause afterwards, while the device recovers, and anything arriving in it is
> simply lost.

*(138 words · 61 s spoken)*

---

## S6 — Can You Just Wait Instead?  ·  ~51 s

**On screen:** the accumulate branch. A grid of buckets; electrons drop in and
stay. Two runs side by side against the same photon stream: the left one reads
continuously and pays the amplifier's toll every time; the right one lets the
bucket fill and reads once at the end. A signal bar and a read-noise bar grow
side by side — signal climbs with exposure, read noise does not move.
**Bottom:** "A longer stare beats a better amplifier".

> Second route, and it is almost embarrassingly simple. Stop trying to measure
> electrons as they arrive. Give each one a bucket, and let them pile up. A
> millisecond, a second, an hour. Then read the bucket once, at the end. You
> still pay the amplifier's toll, but you pay it once instead of continuously.
> That changes the arithmetic completely, because doubling your exposure doubles
> the signal and leaves the read noise exactly where it was. So a photon-starved
> measurement often does not need a better camera. It needs a longer stare. Put a
> million of these buckets side by side and you have built one.

*(105 words · 47 s spoken)*

---

## S7 — What Fills the Bucket in the Dark?  ·  ~46 s

**On screen:** a lid closes over the buckets. They keep filling, slowly, from
heat. Two noise contributions plotted against exposure time: the read-noise
contribution flat, the dark contribution rising, crossing at around a second.
Then one bucket overfills and its charge spills sideways into its neighbour.
**Bottom:** "Heat and light are indistinguishable once they are in the bucket".

> So stare for longer. Stare forever? No, and here is why. Put the lid on, and
> the buckets still fill. Electrons appear out of heat, they land in the same
> bucket, and nothing whatsoever about them says they did not come from light.
> Over a short exposure the readout dominates and cooling buys you very little.
> Over a long one, this does, and that is the real reason scientific cameras are
> refrigerated. The bucket also has a rim. Overfill it and charge spills into the
> neighbouring pixel, which looks exactly as bad as it sounds.

*(95 words · 42 s spoken)*

---

## S8 — What If You Have Plenty of Light?  ·  ~64 s

**On screen:** the tonic water glass, bright. A bare photodiode: photon absorbed
in silicon, electron and hole swept apart by the junction field, current out.
Nothing else. Two QE bars side by side, photodiode ~90% against the
photomultiplier's ~30%. Then the reversal: the same two detectors given a
*single* photon, and only the tube produces anything readable. **Bottom:**
"Quantum efficiency and sensitivity are not the same property".

> Third route, and the simplest detector there is. A photon is absorbed in
> silicon and frees an electron; a field at the junction sweeps it out as current
> before it can recombine. No cascade, no vacuum, no coin flips. And because the
> electron never has to leave the solid, it is extraordinarily efficient: eighty
> to ninety-five percent of arriving photons produce an electron, against maybe
> thirty for the tube. Which sets up the pairing worth remembering. The
> photodiode has far better quantum efficiency than the photomultiplier, and far
> worse sensitivity. Those are different properties: one asks what fraction of
> photons you convert, the other how few you can notice at all. The photodiode
> wins the first and loses the second badly, because it hands you one naked
> electron and walks away.

*(131 words · 58 s spoken)*

---

## S9 — Is There a Floor No Detector Can Beat?  ·  ~67 s

**On screen:** a source emitting photons at a fixed *average* rate. A counting
window opens and closes; the count is printed each time and dropped into a
histogram: 109, 112, 108, 87, 96, drawn from `poisson_counts(100, n, seed=42)`
and not invented. The source's rate readout never moves. Then the
move the whole scene exists for: the *same* photon stream is fed in turn to the
photomultiplier, the camera and the photodiode, three counters side by side —
**and the histogram width does not change.** A √N marker sits over all three.
**Bottom:** "The randomness is in the light, not in the instrument".

> Now the question the third route forces. Just use more light — but how much
> more? Is there a point where the measurement simply becomes exact? Watch. This
> source is perfectly steady: a hundred photons per window, on average. Open the
> window. A hundred and nine. Again: a hundred and twelve. A hundred and eight.
> Eighty-seven. Nothing is drifting, and nothing is broken. Photons arrive
> independently, like raindrops on one roof tile, so the count itself scatters,
> and it scatters as the square root. A hundred photons carries about ten of
> wobble: ten percent. Count a million and the wobble is a thousand, which is a
> tenth of a percent. Now the part that matters. Change the detector. Change it
> again. The scatter does not move, because it was never in the detector at all.
> It is in the light.

*(137 words · 61 s spoken)*

---

## S10 — So What Does Winning Look Like?  ·  ~60 s

**On screen:** noise against signal, log-log. The detector's own noise as a flat
red floor; the light's own randomness as an amber line rising with slope ½. They
cross. Left of the crossing the red line is on top, right of it the amber one is.
A label lands only at the end: "shot-noise limited". **Bottom:** "You have won
when the detector has become invisible".

> Which changes what you are trying to do. You are not trying to build a detector
> with no noise. That is not on offer. You are trying to push the detector's own
> noise below the light's. Here is the detector's: flat, the same whether one
> photon arrives or a million. Here is the light's own randomness, rising as the
> square root. Left of where they cross, your instrument is the problem. Right of
> it, the instrument has become invisible, and the only way left to improve the
> measurement is to collect more photons. Bigger lens, longer exposure, brighter
> source. That state has a name: shot-noise limited. It is not a specification.
> It is somewhere you have either got to or you have not.

*(123 words · 55 s spoken)*

---

## S11 — When Does Gain Start Hurting?  ·  ~71 s

**On screen:** the S10 plot, now with numbers on it for a camera: read noise
1.5 e⁻, crossing at ~2 e⁻ per pixel per frame. An operating point sits left of
the crossing; gain lifts it clear of the floor and the SNR improves. The point is
then dragged right of the crossing and the same gain now *lowers* SNR by √2.
Finally, binning 2×2 and halving the frame rate visibly slide the operating point
rightward across the line. **Bottom:** "Above the crossover, gain is dead
weight".

> For a camera you can put a number on that crossing. Read noise of about one and
> a half electrons, and the light's noise is the square root of the count, so the
> two meet at roughly two photoelectrons per pixel per frame. Below that, gain is
> free money: lift the signal clear of the floor and you win outright. Above it,
> the light's own randomness is already in charge, so the gain's coin flips are
> pure cost — about a factor of root two, which is the same as throwing away half
> your quantum efficiency. And here is the useful part. That number is per pixel
> per frame. It is not a property of your sample. Bin two by two and you have
> quadrupled the signal per bucket. Halve the frame rate and you do it again. You
> can walk yourself across the line.

*(145 words · 64 s spoken)*

---

## S12 — Then Why Does an Old Tube Still Win?  ·  ~74 s

**On screen:** the milk glass emitting from its whole volume in every direction.
A spectrometer downstream accepts a narrow cone through a slit; the accepted
wedge is drawn, everything else greyed. The collecting lens grows — **the
accepted wedge does not** and the discarded fraction is unchanged. Then the
collector moves closer instead and the intercepted fraction visibly grows, ×4 for
half the distance. Closing comparison: a small high-QE sensor against a large
low-QE tube, with the tube collecting far more light. **Bottom:** "You can move
light around. You cannot concentrate it".

> So buy a good detector and you are finished. You are not, and this is where the
> subject turns over. Area times solid angle is conserved through any passive
> optics. You can trade one against the other; you can never shrink the product.
> It is essentially thermodynamics: beat it and you could make an image hotter
> than the thing it came from. Milk emits from a whole volume, in every
> direction. Your spectrometer accepts one slit and one narrow cone. So once your
> collecting lens fills that acceptance, a bigger lens buys you nothing at all:
> more light lands on the slit, and the slit discards the same fraction of it.
> What does work is getting closer. Halve the working distance and you quadruple
> what you intercept. Which is why a decades-old tube with poor efficiency and a
> face two centimetres across still beats a superb camera on a glass of milk.

*(152 words · 68 s spoken)*

---

## S13 — How Many Photons Does the Sample Owe You?  ·  ~66 s

**On screen:** the milk glass under the lamp, with a population counter of
riboflavin molecules still able to emit. The lamp stays on; the counter falls and
the glow visibly dims with it. Then the budget as a single pot, with four straws
drawing from it at once, labelled space, spectrum, time and signal-to-noise —
widening any one visibly starves the rest. **Bottom:** "The budget was fixed by
the sample, before you switched anything on".

> There is one more constraint, and it sits underneath everything else. That glow
> in the milk is riboflavin, and riboflavin does not survive being looked at.
> Blue light breaks it down: leave milk under a lamp for three days and most of
> it is gone. That is why milk is not sold in clear bottles. So each molecule
> emits some finite number of photons and is then finished, which means your
> total photon budget was fixed before you switched anything on. A brighter lamp
> does not buy you more photons. It spends them faster. And you are spending that
> one budget across four things at once: more pixels, more wavelengths, more time
> bins, better signal to noise. Every one of them takes from the others. It is
> zero sum, and no purchase fixes it.

*(134 words · 60 s spoken)*

---

## S14 — What Did We Learn?  ·  ~61 s

**On screen:** thumbnails of the episode in play order, sliding in and collapsing
onto the one hero equation at `MATH_DISPLAY_SIZE`:

```latex
\mathrm{SNR} = \frac{\eta N}{\sqrt{\,F(\eta N + Dt) + \sigma_r^2\,}}
```

Each denominator term lights up as its own scenes' thumbnails settle beside it:
`F·ηN` with S9 and S10, `F·Dt` with S7, `σ_r²` with S2 and S6. Then the equation
fades and the three glasses return. **Teaser:** a framed thumbnail quoting S1's
"the detector never sees the wave", with the title morphing to the next question.
**Bottom:** "Whichever term is largest is the only one worth fixing".

> One picture, then. Photons in, electrons out, and a single expression holding
> every scene we just built. On top, the photons you actually converted.
> Underneath, three ways to lose them: the light's own randomness, which is a
> floor and not a fault; heat, which cooling fights; and the readout, which gain
> fights. Whichever of those three is largest is the only one worth spending
> money on, and every detector ever made is an answer to one of them. But the
> sample fixed your budget before you arrived, and collection almost always beats
> efficiency. One last thing. To count photons at all, the detector squared the
> field and threw the phase away. There is a way to get it back. It needs a
> second beam.

*(124 words · 55 s spoken)*

---

## What was cut, and why

- **The photodiode amplifier triangle** (fast, quiet, sensitive: pick two). A
  genuine engineering law and a good fact, but it is a *fourth* idea in S8, whose
  one idea is that QE is not sensitivity. Cutting it is the house rule about one
  idea per scene, applied against a fact that was fun.
- **CCD versus CMOS architecture**, fixed-pattern noise, EMCCD internals. The
  crossover argument in S11 needs the *trade*, not the two product histories.
  Fixed-pattern noise in particular is a Strand IV idea: it is an artefact that
  looks like signal.
- **Responsivity, NEP, D\*, bit depth, the photon transfer curve** (Part 6).
  Datasheet literacy is a real subject and it is not this one — it belongs to
  Strand IV, "what may you conclude".
- **Superconducting nanowire detectors.** One more device in a family list,
  attached to no obstruction in the spine.
- **Afterpulsing, pile-up, crosstalk, the instrument response tail.** Strand IV.
- **Coherent detection and two-photon absorption.** Recorded in `SERIES-PLAN.md`;
  coherent detection is reserved for a future interferometry episode, two-photon
  is shelved.

## If the episode wants length

Ranked, most to least aligned with the spine:

1. **Why does a photocathode go blind in the red?** Ejecting an electron out of a
   solid into vacuum costs more than moving it around inside one, so the tube
   that wins on area loses on colour. It is forced by S4's own mechanism and it
   would sit directly after S4.
2. **Why cool the detector at all, and when does it stop helping?** S7 states
   this in one line; it could carry its own scene with the two contributions
   raced against exposure time.
3. **Where does the light go before the detector?** Fibre bundles and image
   slicers reformatting étendue. Extends S12 but does not deepen it.
