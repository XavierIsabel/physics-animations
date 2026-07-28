# Understanding Light Detectors

*From first principles, for someone doing spectroscopy and imaging of scattering, autofluorescent media.*

This is written to be read in order. Each part depends on the one before it, and the later
practical sections (datasheets, system design) only make sense once the four foundational
ideas in Part 1 are in place.

---

## Contents

1. [The Foundations](#1-the-foundations)
2. [The Order of Nonlinearity: Quadratic, Quartic, and Beyond](#2-the-order-of-nonlinearity)
3. [Coherent Detection: Tricking a Square-Law Detector](#3-coherent-detection)
4. [Detector Families: What Happens Inside](#4-detector-families)
5. [Cameras: The Accumulate-Them Branch](#5-cameras)
6. [Reading a Datasheet Without Being Fooled](#6-reading-a-datasheet)
7. [System-Level Thinking: Where the Leverage Actually Is](#7-system-level-thinking)
8. [Appendix A: The Noise Equation](#appendix-a-the-noise-equation)
9. [Appendix B: Rules of Thumb](#appendix-b-rules-of-thumb)

---

## 1. The Foundations

### Light arrives in lumps

The one fact everything else hangs off: light doesn't arrive continuously, it arrives in
indivisible packets. A dim red laser pointer might be delivering a few hundred thousand
packets per second — a lot, but a *countable* lot. And at the light levels that matter for
weak autofluorescence deep in scattering tissue, you might be down to a few dozen packets
per second per resolution element.

So a light detector is, at bottom, a machine that answers one question over and over:
**did a packet just arrive, and can I turn it into an electron I can measure?**

That reframing tells you what the fundamental limits will be. A detector can fail by missing
packets, by inventing packets that never arrived, or by being sloppy about counting the
electrons it does produce. Those three failure modes are the entire subject.

### The detector never sees the wave

Light is also a wave — an electric field wiggling back and forth. In the visible, it wiggles
about 500 trillion times a second. Nothing you can build follows that. Not an electron in a
semiconductor, not a wire, not an amplifier.

So detectors don't record the wiggle. They record *how much light was there*, averaged over
however long they take to respond — nanoseconds for a fast photodiode, milliseconds for a
camera frame. Everything faster than that response time is smeared out and lost.

The practical consequence is a real limitation: **a photodiode cannot tell the difference
between a 100-femtosecond laser pulse and a continuous beam**, as long as both deliver the
same total energy. It also cannot tell you anything about the phase of the light. Both are
recoverable, but only with tricks built on top of a detector that is fundamentally blind to
them (see Part 3).

### One electron is not enough

Here's the problem that shapes every real instrument. One packet of light frees one electron.
One electron is an absurdly small amount of charge. Any amplifier you connect has its own
electrical hiss, and that hiss is typically worth *thousands* of electrons. Connect a bare
detector to a bare amplifier and your single electron vanishes without a trace.

There are only three ways out, and they define the whole product landscape:

```
                    One photon in, one electron freed
                                  │
            ┌─────────────────────┼─────────────────────┐
            ▼                     ▼                     ▼
      Multiply it           Accumulate them        Use more light
    PMT, APD, SPAD          CCD, CMOS cameras     Plain photodiode
```

**Multiply it.** Build a cascade inside the detector so one electron becomes a million,
*before* any wire or amplifier touches it. Now it's an easily visible pulse. This is how you
detect single photons.

**Accumulate them.** Don't measure electrons one at a time. Drop each into a tiny bucket and
let them pile up — a millisecond, a second, an hour. Read the bucket once at the end, so you
pay the amplifier's hiss once instead of continuously. This is a camera.

**Use more light.** With plenty of photons the amplifier hiss stops mattering, and you can
use the simplest, most honest, most linear detector there is: a bare photodiode. This is why
a cheap photodiode is the right answer for a power meter and the wrong answer for
single-molecule fluorescence.

These aren't three brands of the same thing. They're three answers to a physics problem, and
which one is correct depends entirely on how much light you have.

### Noise, in plain words

Two kinds, and the distinction is the most useful thing in this whole subject.

**Noise that belongs to the light.** Because photons arrive as independent random packets, the
number arriving in any given window fluctuates — like raindrops hitting one roof tile. If 100
arrive on average, a given second might bring 89, or 107. That scatter is roughly the square
root of the count: 100 photons carries about ±10 of wobble, so ~10% uncertainty. Count a
million and the wobble is ±1000, or 0.1%. **No detector can fix this.** It's a property of
light itself.

**Noise that belongs to the detector.** Electrons that appear from heat instead of light
(*dark current* — why sensitive detectors get cooled). And the fuzz added by the act of
reading the number out (*read noise*).

Now the punchline that makes the whole field make sense: **the goal of detector engineering is
to push the detector's own noise below the light's own noise.** Once you've done that, you've
won — the detector has become invisible, and the only remaining way to improve your
measurement is to collect more photons: bigger lens, longer exposure, brighter source, better
optics. That's what *shot-noise limited* means. It's not a spec. It's a state you either have
or haven't reached.

```
 noise
   │
   │                                            ____/   ← shot noise, √N
   │                                      ____/
   │────────────────────────────────_____/
   │   read-noise floor (flat)      ↑
   │   detector's noise wins        crossover
   │   SNR ∝ N                      ~2 e⁻/pixel/frame     SNR ∝ √N
   └──────────────────────────────────────────────────── signal
```

Flat region on the left: the detector's own noise dominates, you haven't won yet. Rising
region on the right: the light's own randomness dominates, you have.

---

## 2. The Order of Nonlinearity

### Why an ordinary detector is called "quadratic"

For any wave, the energy it carries goes as the *square* of its amplitude. A water wave twice
as tall carries four times the energy. Sound twice as loud in pressure swing is four times the
power. Light is the same: brightness is proportional to the electric field amplitude squared.

So when someone calls a photodiode a *quadratic* or *square-law* detector, all they mean is:
**it responds to the square of the field.** It's not a special device. It's what every normal
detector does, phrased in terms of the wave rather than in terms of brightness.

One thing worth nailing down, because the terminology actively misleads people: quadratic does
**not** mean the detector's output curves. Output versus brightness is beautifully straight —
twice the photons, twice the current. The "squared" refers only to the relationship with the
field amplitude, which you never measure and never see. A datasheet claim of
"linearity: 0.1%" is about output versus brightness, and it is a completely separate claim
from the detector being square-law.

### The energy threshold, and how to cheat it

One photon frees one electron — but only if that photon carries enough energy to do the job.
There's a step the electron has to climb (the bandgap in a semiconductor, the work function in
a photocathode). A photon with less energy than the step just passes through and does nothing.

This single fact sets every detector's colour range. Silicon's step corresponds to about
1.1 µm, so silicon is simply blind to anything redder — which is why you can't buy a silicon
detector for telecom wavelengths and must switch to a material like InGaAs.

Now the cheat. Suppose two feeble photons, each individually too weak, arrive at the same spot
at *essentially the same instant*. They can pool their energy and lift the electron together.

```
  excited  ═════════════════════      ═════════════════════
                    ▲                            ▲
                    │                            │ red photon
               blue │ photon        - - - - - - - - - - - -  virtual level (~fs)
                    │                            ▲
                    │                            │ red photon
  ground   ═════════════════════      ═════════════════════
              ordinary absorption        two-photon absorption
```

That dashed "virtual level" isn't a real place the electron can sit. It's bookkeeping for a
transaction caught halfway through, and it lasts only a few femtoseconds. That window is the
whole story: the second photon has to show up within a few femtoseconds of the first, or the
first one's opportunity has evaporated.

### What quartic buys and costs

Because the process needs a *coincidence*, its rate depends on the chance of two photons
showing up together. Double the brightness and you double the chance of the first photon *and*
double the chance of the second — so you get four times the signal. Signal goes as brightness
squared. And since brightness is already field squared, this is field to the fourth power.
That's **quartic**. Same logic, one rung up.

Three things follow, and they're the reasons anyone bothers:

**You need pulses, not more power.** Since signal grows as brightness squared, concentrating a
fixed amount of light into brief bursts beats spreading it evenly — even at identical average
power. To break a rock, one hammer blow beats leaning on it. Squeeze a gentle average power
into 100-femtosecond bursts eighty million times a second and the instantaneous brightness
becomes astronomical while the average stays mild enough not to cook your sample. This is the
entire reason two-photon microscopy runs on femtosecond lasers rather than bigger continuous
ones.

**You get depth sectioning for free.** Brightness drops off as you move away from the focus —
and since signal follows brightness *squared*, it drops off dramatically faster. In practice
essentially all the two-photon signal comes from a tiny volume right at the focus. No pinhole
needed. And this is the deep reason two-photon imaging penetrates scattering tissue better
than confocal: you no longer need the emitted light to travel back cleanly, because you
already know where it came from. You just need to *collect* it. Photons that scattered on the
way out still count. (This has a large practical payoff — see non-descanned detection in
Part 7.)

**It becomes a coherence meter.** Anything sensitive to coincidences is sensitive to whether
photons arrive smoothly or in clumps. Two sources with identical average brightness but
different clumpiness give different two-photon signals — thermal light, being clumpier than
laser light, gives exactly twice as much. That sensitivity is what an autocorrelator exploits:
slide a pulse against a copy of itself and watch the two-photon signal peak when they overlap.
The peak's width tells you the pulse duration. That's how you measure something far too fast
for any detector to resolve directly.

**The cost is noise**, and it's unavoidable: if signal follows brightness squared, a 1% wobble
in your laser becomes a 2% wobble in your data. Fluctuations get doubled on the way through.
And the signal is intrinsically tiny, so you're firmly back in photon-starved territory.

### One clarification that trips people up

In two-photon microscopy, the *detector* is a completely ordinary photomultiplier tube — a
plain quadratic device. The two-photon behaviour lives in the **sample**. The specimen absorbs
photon pairs and then emits ordinary single fluorescence photons, which an ordinary detector
counts.

The quartic *detector* is a different, less common object: a photodiode deliberately made from
a material that is blind to your wavelength — a GaP diode used with near-infrared light, for
instance. Since single photons can't possibly do anything, any current it produces *must* have
come from a pair. Elegantly self-filtering, and mostly used for pulse diagnostics rather than
imaging.

Same physics, two very different places to put it. "Two-photon detector" in a paper usually
means the first thing and occasionally means the second.

And it keeps going — three-photon microscopy exists, signal goes as brightness cubed,
sectioning is tighter still, penetration is deeper, and everything is correspondingly harder.

---

## 3. Coherent Detection

This isn't a new kind of detector. It's a way of *tricking* an ordinary quadratic detector into
doing things it shouldn't be able to do — including handing back the phase that Part 1 said was
permanently lost.

### Waves add before they get squared

If two beams land on the same detector, the field the detector squares is the *sum* of both
fields. And squaring a sum isn't the same as summing the squares:

```
(A + B)² = A² + B² + 2AB
```

That last term is where everything happens. It contains both beams multiplied together. So:
take your weak signal from the sample, and deliberately overlap it on the detector with a
strong reference beam split off from the same laser before it ever reached the sample. This
reference is called the **local oscillator**, a name borrowed straight from radio engineering.

```
 weak signal ──┐
               ├──► one detector ──► reference²  +  signal²  +  2 × signal × reference
 strong ref ───┘                     big and       tiny         ← THE BEAT
                                     constant                     (the useful part)
```

Three things fall out of that beat term, and each solves a problem raised earlier.

**It amplifies your signal, optically, for free.** The beat term is signal *multiplied by*
reference. Crank the reference up to a million times the signal's power and the beat becomes
roughly two thousand times larger than the signal-alone term. Your weak signal has been
levered up before any wire or amplifier touched it. And unlike a photomultiplier's cascade,
this multiplication adds no noise of its own, because the reference is a clean quiet laser beam
rather than a chain of random avalanche events.

**Phase comes back.** The beat term depends on whether the two waves are *in step*. In step,
they reinforce and the detector reads brighter. Out of step, they cancel and it reads dimmer.
So relative phase has been converted into brightness — the one thing the detector *can* see.
The detector stays as phase-blind as ever; you just gave it a translator. This is how
holography works, how OCT gets depth, how gravitational-wave detectors work.

**It filters by mode — and this is the one that matters for scattering media.** The beat only
survives if the two beams genuinely match: same direction, same wavefront shape, same
polarisation, same instant, same colour. If the signal wavefront is scrambled relative to the
reference, some parts of the beam add while others cancel, and averaged across the detector
face the beat term goes to zero.

That's a wavefront purity test happening automatically, in hardware, for free. In a scattering
medium it's exactly the discrimination you want: photons that went straight through, or
scattered once, still carry a clean wavefront and produce a beat. Photons that bounced around
twenty times contribute nothing. **This**, not any lens or pinhole, is the actual engine of
OCT's sectioning — *coherence gating*.

There's a lovely inversion in the "same instant" requirement. If your source is broadband
rather than a clean single colour, the beat only appears when the two path lengths match to
within a very short distance — tens of micrometres. Sweep the reference arm and you scan a thin
slice through depth. So here, uniquely, a *messy* light source is better than a pure one: the
broader your spectrum, the finer your depth resolution.

### Where the trick fails

**Fluorescence can't play this game.** Coherent detection needs a fixed phase relationship
between signal and reference. Fluorescence has none — the molecule absorbs, waits a nanosecond
or two, then emits spontaneously in a random direction with random phase. There is nothing to
beat it against. The emitted light has forgotten the excitation. So every advantage above is
available for backscattered laser light and simply unavailable for autofluorescence. If your
signal is fluorescent, you are back to counting photons honestly, and your battle is quantum
efficiency, dark counts, and collection optics.

There's a related throughput cost even for coherent light: the trick only accepts light in one
spatial mode. Diffuse light emerging from tissue is spread across millions of modes, and
coherent detection discards all but one. It's a filter, and filters throw things away.

**You reach the shot-noise limit, then stop.** That big constant reference term brings its own
photon randomness. So coherent detection doesn't give unlimited sensitivity — it gives you the
light's own noise floor and nothing better. But reaching that floor *is* the win condition. The
honest description: coherent detection is a reliable way to guarantee you get there, even with
a signal far below your read noise.

### Two words you'll see

**Homodyne** — reference exactly the same colour as the signal. The beat is a steady brightness
offset that shifts as phase changes.

**Heterodyne** — reference shifted slightly in colour, so the beat oscillates at the difference
frequency, typically kHz to MHz. Enormously useful, because it lifts your measurement away from
the slow drift, thermal wander, and 1/f rumble that plague any signal near zero frequency. You
detect it with a lock-in amplifier, which listens only at that frequency and ignores everything
else.

If that sounds like radio, it is exactly radio. An AM receiver mixes the incoming station
against a local oscillator to bring it down to an audible beat. OCT does the same thing five
orders of magnitude higher in frequency.

---

## 4. Detector Families

### Photomultiplier tubes: knock the electron clean out

A photon strikes a thin coating inside an evacuated tube and ejects an electron *out of the
solid entirely*, into vacuum. Now you have a free-flying electron and a few hundred volts to
play with. Accelerate it onto a metal plate; it arrives hard enough to splash loose three or
four more. Accelerate those onto the next plate. Repeat ten times.

```
 photon → [photocathode] → dynode → dynode → dynode → … → [anode]
                1 e⁻          4        16       64          ~10⁶ e⁻
                              (each plate at a higher voltage)
```

A million electrons is a pulse you can see on an oscilloscope. The amplifier's hiss, worth a
few thousand electrons, has become irrelevant — because the multiplication happened *before*
the electronics, in vacuum, where nothing else is going on.

Two things make PMTs still unbeatable in their niche:

- **Area.** A PMT's sensitive face can be several centimetres across. If your light is diffuse
  — emerging from a scattering sample in all directions, or dumped out of a fibre bundle — you
  can just *put a big detector there*. This matters more than people expect, and it's why PMTs
  persist in diffuse optics and fluorescence spectrometers despite everything else about them
  being old-fashioned.
- **Quiet.** In vacuum, essentially nothing happens without light. A cooled PMT might produce a
  few tens of spurious counts per second over that whole large area.

The limitation is a direct consequence of the mechanism. Ejecting an electron *out of a solid
into vacuum* costs more energy than merely nudging it around inside one. So photocathodes are
energy-hungry: good in the blue and green, poor in the red, essentially dead beyond ~900 nm.
Quantum efficiency is mediocre — 20–40% at best, single digits toward the red. Plus high
voltage, fragility, magnetic sensitivity, and permanent damage if you turn on the room lights
while it's powered.

### Plain photodiodes: nothing else happens

A photon is absorbed inside silicon and bumps an electron across the energy step, leaving a
vacancy. A built-in field at the junction sweeps the two apart before they recombine, and they
flow out as current. End of mechanism. No cascade, no vacuum, no high voltage.

Because the electron never has to leave the solid, the energy cost is low and the process is
extremely efficient: **quantum efficiency of 80–95%**, sometimes higher with good
anti-reflection coating. The response is also ruthlessly linear across many orders of
magnitude, which is why photodiodes are what you calibrate other things against.

Here's the pairing worth remembering: **a photodiode has far better quantum efficiency than a
PMT, and far worse sensitivity.** Those are not the same property. QE is "what fraction of
arriving photons produce an electron." Sensitivity is "how few photons can I detect at all."
The photodiode wins the first and loses the second badly, because it hands you a single naked
electron and walks away.

Which makes the amplifier the real design problem, and it comes with a law you can't escape.
The standard circuit converts current to voltage through a feedback resistor. A bigger resistor
gives more gain and less noise — but combined with the diode's unavoidable capacitance it also
makes the circuit slower. **Fast, quiet, and sensitive: pick two.** Every photodiode front end
in your lab is somebody's specific choice on that triangle, and it's usually a bigger
determinant of performance than the diode itself.

### Avalanche devices: cascade inside the solid

Take that photodiode and raise the voltage until the internal field is fierce. The freed
electron picks up enough energy between collisions to knock another loose, which does the same.
You get the PMT's cascade without the vacuum. This splits into two genuinely different devices
depending on how far you push it, and papers blur the distinction.

**Below breakdown — the APD, "linear mode."** Gain of roughly 10 to a few hundred, output still
proportional to the light. But the avalanche is *noisy*: whether any particular collision
happens to ionise is a coin flip, so the electron count per photon varies substantially. The
multiplication amplifies your signal and adds fuzz of its own. So an APD is only worth using
when read noise would otherwise dominate — above that point the fuzz costs more than the gain
buys.

**Above breakdown — the SPAD, "Geiger mode."** A single photon triggers a runaway avalanche
that saturates the device. You get an enormous, identical pulse every time. You have thrown
away all amplitude information — one photon and five simultaneous photons produce the same
click — but gained absolute certainty that *something arrived*, and timing precision of tens of
picoseconds.

The price is **dead time.** The avalanche must be quenched and the device recharged, taking
tens of nanoseconds, during which you are completely blind. This is the specification that will
actually constrain your experiments (see pile-up in Part 6).

### Where the frontier is

A **superconducting nanowire** detector is a hair-thin superconducting strip biased just below
the current at which superconductivity collapses. One photon's worth of energy tips it over
locally and you read a voltage spike. Efficiency up to ~98%, jitter of tens of picoseconds,
dark counts near zero — comfortably the best detector ever built, at any wavelength from
visible to mid-infrared. It needs to live at 1–3 K. If you push time-resolved work into the
1300–1700 nm window where tissue scatters least and silicon is blind, this is what you'll be
reaching for.

### Summary

| | Multiplication | Typical QE | Wins when |
|---|---|---|---|
| PMT | Vacuum dynode chain, quiet | 20–40%, poor in red | Light is diffuse, weak, visible, and you need a big area |
| Photodiode | None | 80–95% | Plenty of light; you need linearity and calibration |
| APD | Avalanche, noisy, proportional | 60–80% | Moderate light, small area, read noise is the enemy |
| SPAD | Avalanche, saturating, digital | 30–70% | Single photons with picosecond timing; dead time tolerable |
| SNSPD | Superconducting transition | up to 98% | Photons are precious and you have liquid helium |

---

## 5. Cameras

### The bucket idea

A camera sensor is millions of tiny photodiodes, each one exactly the unamplified device from
Part 4: excellent quantum efficiency, no gain. But instead of reading its current continuously
— and paying the amplifier's hiss the entire time — each pixel drops its electrons into a well
and lets them accumulate. You read once, at the end.

You pay the read-noise toll **once per frame instead of continuously.** Two consequences:

**Read noise matters less the longer you expose.** Doubling the exposure doubles the signal but
leaves the read noise unchanged. So a photon-starved measurement doesn't need a fancier camera
so much as a longer stare — up to a point.

**That point is dark current.** Electrons also appear from heat, and they land in the same
bucket, indistinguishably. Over short exposures read noise dominates; over long ones dark
current does. This is the actual reason scientific cameras are cooled, and why "should I cool
it" has no general answer — below a second or so, cooling buys very little.

The bucket also has a finite size, its *full well capacity*, typically tens of thousands of
electrons. Overfill it and you saturate — and charge starts spilling into neighbouring pixels,
which is called blooming and looks exactly as bad as it sounds.

### The architectural fork

You have a million buckets and each must become a number, which requires an amplifier and an
ADC. Do you build one for all million pixels, or a million of them? The industry answered both
ways, and the two answers became CCD and CMOS.

```
   CCD                                  CMOS
   ┌───┬───┬───┬───┐                    ┌───┬───┬───┬───┐
   ├───┼───┼───┼───┤                    ├───┼───┼───┼───┤ ─►
   ├───┼───┼───┼───┤                    ├───┼───┼───┼───┤ ─►   rows read
   └───┴───┴───┴───┘                    └───┴───┴───┴───┘ ─►   in parallel
           │ all charge marches here
   [═══ register ═══] ─► [ amp ]        every pixel has its own amp
   one shared ruler, slow               fast, but every amp differs
```

**The CCD** literally passes charge from bucket to bucket. Clock the voltages in sequence and
each packet hops one pixel over, then another, like a bucket brigade — that's what
"charge-coupled" means. Everything queues at one corner, where a single exquisitely-engineered
amplifier reads each packet in turn.

One amplifier means **one ruler**. Every pixel gets measured by the same instrument, so the
image is beautifully uniform. And because you can afford to design that one amplifier
obsessively, and read slowly, noise can go very low. The cost is that everything is serial: a
million pixels through one gate is slow, and clocking faster makes the noise worse, because
measuring a tiny charge quickly means less time to average out the wobble.

**The CMOS sensor** gives every pixel its own amplifier right beside it, and reads whole rows
in parallel. Hundreds of full frames per second. And here's the reversal that surprised the
field around 2010: modern scientific CMOS reached read noise near **one electron**, *better*
than CCDs — because each amplifier handles one pixel's charge across a millimetre of wiring
instead of the whole chip's across a centimetre.

The price is a million *slightly different* amplifiers, each with its own small offset and
gain, so your image carries a faint fixed texture. This deserves emphasis, because it's a
conceptual trap:

> **Fixed-pattern noise is not noise.** It's the same in every frame. Averaging a thousand
> frames does not reduce it at all — the random noise falls as the square root of the count
> while the pattern sits there unchanged, so averaging actually makes it *more* visible
> relative to everything else. You remove it by calibration (dark frames, flat fields), not by
> collecting more data.

### EMCCD: apply the cascade to a camera

If read noise is your limit and you can't lower it, raise the signal above it *before* readout.
An EMCCD extends the bucket brigade with a few hundred extra transfer stages held at a high
enough voltage that occasionally an electron knocks another loose in transit. A small chance,
repeated 500 times, compounds into gain of hundreds or thousands. One photoelectron arrives at
the amplifier as a thousand electrons, and a read noise of five is irrelevant.

But it's an avalanche, so it's the *noisy* kind of multiplication — the same random-coin-flip
problem as the APD. The randomness costs roughly a factor of √2 in signal-to-noise, equivalent
to throwing away half your quantum efficiency. **An EMCCD is a trade, not a free win.**

### Closing the loop: the crossover

Which means there's a break-even point, and it's the crossover from Part 1:

Read noise is about 1.5 electrons. The light's own randomness is the square root of the signal.
So the light's noise overtakes the read noise when √(signal) exceeds 1.5 — that is, at around
**two photoelectrons per pixel per frame.**

- Below that: read noise dominates, gain wins decisively. EMCCD territory.
- Above that: the light's own randomness dominates, gain is dead weight costing you √2, and a
  plain sCMOS with better quantum efficiency wins.

And here's the part that makes this actually useful: it's per pixel per *frame*. That's not a
property of your sample — it's a property of your sample *and* your binning *and* your
magnification *and* your frame rate. Bin 2×2 and you quadruple the signal per superpixel,
moving yourself rightward across the boundary. Halve the frame rate and you do it again. So
"which camera" is really "where on that plot does my experiment sit," and you have several
knobs for moving yourself somewhere more comfortable.

Recent CMOS sensors have pushed read noise to around a third of an electron, low enough that a
histogram of pixel values shows *discrete peaks* — zero photons, one photon, two photons,
visibly separated. You can count individual photons on a camera with no gain at all. That has
been steadily squeezing EMCCDs out of their last remaining niche.

### One trap that will bite a spectroscopist

To get high quantum efficiency in the blue, sensors are often back-illuminated: the chip is
flipped and thinned so light enters from the rear, bypassing the surface circuitry. Excellent —
except that beyond roughly 750 nm silicon starts becoming semi-transparent, and a thin slab
with two parallel faces is an interferometer. Light reflects between front and back and
interferes with itself.

The result is a fixed ripple pattern superimposed on your spectrum, sometimes tens of percent
deep, called **etaloning** or NIR fringing. On a broadband near-infrared spectrum it looks
disturbingly like real structure. Handled with deep-depletion sensors (thicker silicon) or
laser-annealed textured surfaces, and worth checking before you believe a feature in your NIR
data.

---

## 6. Reading a Datasheet

### Three different ways of saying "does it work"

**Quantum efficiency** is the honest one: of the photons that arrive, what fraction produce an
electron. Dimensionless, unambiguous.

**Responsivity** is amps out per watt in, and it hides a sleight of hand. Redder photons carry
less energy, so a fixed number of *watts* contains more redder photons. Responsivity therefore
climbs toward the red even when the detector is getting genuinely worse.

The useful anchor: **at 1240 nm, responsivity in A/W is numerically equal to quantum
efficiency.** So 1 A/W at 1240 nm means 100% QE — but 100% QE at 500 nm is only 0.40 A/W. Watch
what that does to a silicon photodiode:

| Wavelength | Quantum efficiency | Responsivity |
|---|---|---|
| 700 nm | 88% | 0.50 A/W |
| 800 nm | 85% | 0.55 A/W |
| 900 nm | 70% | 0.51 A/W |

Between 700 and 900 nm the detector loses a fifth of its efficiency while the responsivity
*rises and then holds steady*. Every silicon responsivity curve peaks around 900–950 nm, making
it look like the near-infrared is silicon's sweet spot. It isn't; that peak is photon-energy
bookkeeping. Always convert to QE before comparing anything.

**Photon detection efficiency** is what SPAD datasheets quote, and it's the most honest of the
three because it bundles three separate losses: does the photon get absorbed at all, does the
resulting carrier actually succeed in triggering an avalanche, and did it land on a sensitive
part of the pixel rather than on circuitry. That last one — **fill factor** — is brutal for
SPAD arrays. A device with 60% intrinsic QE can have 25% PDE because most of the pixel area is
quenching circuit and timing electronics. Microlenses recover some. If you're evaluating SPAD
arrays for lifetime imaging, fill factor is usually the number that decides it.

### Noise-equivalent power, and why it has that strange unit

NEP is the optical power that would give you a signal-to-noise ratio of one. Its units are
watts per root-hertz, which looks odd until you see why: random noise grows as the square root
of measurement bandwidth. Look for a shorter time and you get a noisier answer, in a
predictable way. So quoting a bare noise floor is meaningless unless you say how long you
looked. NEP factors that out, and you put it back yourself:

```
NEP × √(your bandwidth) = your actual noise floor
```

A detector at 1 pW/√Hz used over a 1 MHz bandwidth gives you a 1 nW floor.

Two traps. First, NEP generally gets *worse* for larger detectors, because more area collects
more background and more thermally generated carriers. So a big detector looks bad on NEP even
with identical technology — which is why the separate figure **D\*** exists, dividing area back
out so you can compare technologies rather than part numbers. D\* tells you how good the
physics is; NEP tells you what you'll actually experience with the part in your hand. Second,
NEP is quoted at the detector's best wavelength, often cooled, often at one specific bandwidth.
The footnotes matter more than the number.

### The pathologies that don't average away

Everything so far has been random noise, which you beat by collecting more. These don't work
that way.

**Afterpulsing.** After an avalanche, some charge carriers get stuck in material defects and
released microseconds later — triggering a spurious *second* click. So false counts arrive
preferentially just after real ones. For anything involving correlations or decay curves this
is poison, because it manufactures fake structure on exactly the timescales you're measuring.
Cooling often makes it *worse*, since trapped carriers take longer to escape and the false
counts smear out further. The fix is a longer dead time, which costs count rate.

**Pile-up.** If your photon rate is a substantial fraction of your laser repetition rate, then
whenever two photons arrive in one cycle you record only the first. You systematically
over-count early arrivals, and your measured fluorescence decay comes out **faster than
reality**. This is not noise — it's a bias in a consistent direction, so averaging longer makes
you more confident in the wrong answer. That's what the rule about keeping count rates around
1–5% of the repetition rate is protecting you from.

**Optical crosstalk.** An avalanche emits a handful of its own photons, which can trigger
neighbouring pixels in an array. One arriving photon, several clicks, in adjacent pixels. It
looks like real spatial structure.

### Timing: the instrument response function

Send an infinitely short pulse into your detector. You do not get a spike back.

```
 counts
   │      ╭╮
   │     ╱  ╲
   │    │    ╲──╮
   │   │         ╲────────────────────────  ← diffusion tail
   └───┴──────────────────────────────────── time
       ↑     └──┬──┘
   ideal:    timing jitter
   all photons
   at one instant
```

The **width** comes from genuine randomness in the conversion and multiplication process. In a
PMT, electrons take slightly different routes through the dynode chain, so identical photons
produce pulses at slightly different times ("transit time spread"). In a SPAD, the avalanche
takes a variable moment to build.

The **tail** has a different origin and is far more dangerous. Silicon absorbs red and
near-infrared light deep in the material, sometimes tens of micrometres down. Carriers
generated down there must *diffuse* up to the junction before the avalanche can start, and
diffusion is slow and highly variable. So a small fraction of photons get recorded nanoseconds
late.

Why that matters more than the width: **a long tail on your instrument response is
mathematically almost indistinguishable from a genuine long-lived fluorescence component in
your sample.** You will fit a second exponential with a lifetime of a few nanoseconds and it
will be your detector. This gets worse the redder your emission, which is precisely the
direction autofluorescence work pushes you.

The consolation is that the width is much less limiting than it looks. Because you can measure
your instrument response independently and mathematically remove it, you can reliably recover
lifetimes **five to ten times shorter** than the response width — a detector with a 100 ps
response can measure a 20 ps lifetime. Only true if the response is stable and you actually
measured it under identical conditions. Tails don't deconvolve nearly as gracefully as widths
do, which is why superconducting detectors — tens of picoseconds, essentially no tail — are
transformative rather than merely better.

### Numbers that are marketing

- **Bit depth is not dynamic range.** A camera advertised as 16-bit with a 30,000-electron well
  and 1.5-electron read noise has a genuine dynamic range of 20,000:1, a bit over 14 bits. The
  remaining bits contain nothing but noise. Worse, the quoted well depth and the quoted read
  noise frequently belong to *different operating modes* you cannot use simultaneously.
- **Peak QE at one wavelength** tells you almost nothing. Ask for the curve, and check it
  covers your emission band rather than stopping at 700 nm.
- **Frame rate** is usually quoted at a reduced region of interest, reduced bit depth, or both.
- **Anything in lux** is weighted for human vision and close to useless for scientific work.
- **Cooling temperature** is often a delta from ambient, not an absolute, and often assumes
  water cooling you don't have.

### The antidote: the photon transfer curve

One measurement lets you verify most of the above yourself, and it needs no special equipment.
Take a series of flat-field exposures at increasing brightness. For each, compute the mean and
the variance of the pixel values.

Because the light's own randomness means variance equals the electron count, plotting variance
against mean gives a straight line — and its **slope is the reciprocal of the camera's
conversion factor** in electrons per digital count. The **intercept** where the line hits zero
gives read noise squared. Where the line **bends over**, you've found the real full well.

So you can independently derive gain, read noise, dynamic range, and linearity from nothing but
a uniform light source and some arithmetic. It's the closest thing this field has to a lie
detector, and it takes an afternoon.

---

## 7. System-Level Thinking

This is where the subject inverts. Everything so far has been about choosing a detector. The
system-level view usually concludes that the detector wasn't the interesting variable.

### You cannot concentrate light

The product of **area × solid angle** is conserved through any passive optical system. You can
trade one for the other — a lens converts a wide slow beam into a narrow fast one — but the
product never shrinks. It's called **étendue**, and it's essentially thermodynamics: if you
could beat it, you could make an image hotter than the source it came from.

A scattering fluorescent sample is close to the worst case. It emits from an extended volume
into nearly all directions; its étendue is enormous. Your spectrometer's étendue is small and
fixed: slit area multiplied by the solid angle the collimator accepts.

```
        ╲   ╱  ╲  lost
         ╲ ╱    ╲
    ●─────────── accepted cone ───────────►  ║ ║  slit
         ╱ ╲    ╱                            ║ ║
        ╱   ╲  ╱  lost
     sample
```

The consequence is the one that trips everybody: **once your collection optic fills the
spectrometer's acceptance, a bigger or faster lens buys you nothing.** More light lands on the
slit and the slit throws away the same fraction. People spend real money discovering this.

What actually moves the needle:

- **Get physically closer to the sample.** This genuinely works, because it increases the
  fraction of the sample's emission you intercept at the source — the one number you actually
  control. Halving working distance roughly quadruples collected light.
- **Open the slit** — and accept the spectral resolution you lose. Throughput and resolution
  are directly traded; that product is fixed. This is a decision, not a limitation, and for
  broad featureless autofluorescence spectra it's usually the right decision. Sub-nanometre
  resolution on a 100-nanometre-wide emission band is photons thrown away for nothing.
- **Reformat the étendue** with a fibre bundle or image slicer — take a wide slow beam and
  rearrange it into a tall narrow slit. Standard practice in astronomy for exactly this reason,
  underused in biological spectroscopy.
- **Abandon the spectrometer** where you can. Filters plus a large-area detector have enormous
  étendue compared to any dispersive instrument.

Which sets up the arithmetic that should govern where you spend your effort. Quantum efficiency
is capped at 100%. If you're at 40%, the best conceivable detector improvement is a factor of
2.5, forever. Collection efficiency in a typical diffuse-sample setup is often around 1%,
leaving a factor of a hundred on the table. **The detector is almost never where the leverage
is.** It's why a decades-old PMT with 25% efficiency and a two-centimetre face routinely beats
a superb 90%-efficient camera on a diffuse sample: area and solid angle outweigh efficiency.

### When multiplexing helps and when it hurts

You have a spectrum to measure. Two ways: disperse it across an array so each wavelength gets
its own pixel, or encode all wavelengths into a series of combined measurements and decode
afterward (Fourier transform, Hadamard).

In the **read-noise-limited** regime, encoding wins big. Each measurement uses all the light,
you pay the readout toll a small number of times, and you get the classic *multiplex
advantage*.

In the **shot-noise-limited** regime it reverses, and this is the part people miss. Every
encoded measurement contains light from *all* wavelengths, so its photon randomness is set by
the *total* light. When you decode, that noise gets smeared across every reconstructed channel.
A weak spectral feature ends up sitting on noise inherited from the bright background it
happened to be measured alongside. A dispersive spectrograph never does this: each pixel
carries only its own wavelength's noise.

For broadband autofluorescence — bright continuum, weak features of interest — that's the worst
possible situation for encoding. **Dispersive with an array detector, essentially always.**

This also resolves what looks like arbitrary tradition. FTIR dominates the mid-infrared because
detectors there are noisy and thermal background is large, so you live in the read-noise regime
where encoding wins. Dispersive CCD instruments dominate visible Raman because you're
shot-noise limited, where encoding loses. Same physics, opposite conclusions, driven entirely
by which term is in the denominator.

Keep the vocabulary straight: an array spectrograph is *parallel* but not *multiplexed*.
Parallel is unambiguously good. Encoded multiplexing is conditionally good.

### The budget you've already spent

Here's the constraint that in practice dominates everything above. A fluorophore is not a
renewable resource. Each molecule emits a finite number of photons before it photobleaches —
perhaps 10⁵ for a good synthetic dye, often far less for endogenous emitters like NADH, FAD, or
elastin.

So **your total photon budget is fixed before you begin.** Not by your laser, not by your
patience — by the sample. A brighter laser gets you the same photons sooner. And you're
spending that fixed budget across four dimensions simultaneously:

- more spatial pixels → fewer photons each
- more spectral channels → fewer photons each
- more time bins for lifetime → fewer photons each
- higher signal-to-noise → fewer of everything else

It's zero-sum. Hyperspectral lifetime imaging of autofluorescence is asking one budget to cover
three dimensions at once, which is why it's hard in a way no equipment purchase resolves. The
design question is never "how do I get more photons" but "which dimension am I willing to spend
them on."

And this is where the earlier arithmetic gains a caveat. When photons are finite, every
inefficiency anywhere in the chain is *permanent* — you cannot re-emit a photon you failed to
detect. Collection efficiency and quantum efficiency both multiply into one number, and with a
bleaching sample that number sets a hard ceiling on the total information the specimen will ever
yield. So detector efficiency matters more here than in a non-bleaching experiment, even though
collection still usually offers the bigger factor.

### The detector is probably not your problem

Illuminate a scattering sample coherently and you get **speckle** — grainy intensity structure
from interference of many scattered paths. It looks like noise, behaves statistically like
noise, and no detector reduces it. It's a property of your light and your sample, and it's
often the largest apparent noise term in an image. You reduce it by averaging over modes:
wobble the illumination, use a broader spectrum, use a shorter coherence length.

In most real tissue experiments the ranked limits are: photon budget first, then scattering and
the resulting resolution loss, then background autofluorescence itself, then sample motion and
drift, and only then the detector. A slightly deflating conclusion for a long document about
detectors — but it's the right one, and knowing it saves you from optimising the wrong end of
the instrument.

The genuinely useful exception, and a callback to Part 2: in two-photon imaging, since the
quartic response already told you exactly where the signal originated, you don't need the
emitted light to form an image. So you can collect it with something huge and crude placed as
close to the sample as physically possible, catching scattered fluorescence that no imaging
path would ever recover. That's called **non-descanned detection**, and in thick tissue it can
be worth more than every other optimisation combined — because it's an étendue argument, not a
detector argument.

---

## Appendix A: The Noise Equation

For when you want the algebra rather than the story. With *N* incident photons per measurement,
quantum efficiency η, gain excess-noise factor *F*, dark rate *D*, integration time *t*, and
read noise σ_r in electrons rms:

```
                    η N
   SNR  =  ────────────────────────────────
           √[ F(η N + D t)  +  σ_r² ]
```

Everything practical in detector selection is a question of which term in that denominator is
winning.

| Regime | Condition | Behaviour | What to do |
|---|---|---|---|
| Read-noise limited | ηN ≪ σ_r²/F | SNR ∝ N | Gain is free money: PMT, APD, EMCCD |
| Shot-noise limited | ηN dominates | SNR = √(ηN/F) | Only η and F matter; gain now *hurts* |
| Dark/background limited | Dt dominates | SNR ∝ N/√t | Cool it, gate it, shorten t |

**Crossover flux:** ηN\* = σ_r²/F. This is the single most useful number for camera selection.

**Excess wave noise.** The Poisson result (variance = mean) is only the low-occupancy limit. In
general variance = N(1 + n̄), where n̄ is the mean photon occupancy per mode. In the visible
n̄ ≪ 1 and light is granular. In the far-IR and THz, n̄ ≫ 1 and the excess bunching term
dominates — which is why detection philosophy splits into "count photons" at one end of the
spectrum and "measure fields coherently" at the other.

**Quartic detectors.** Signal ∝ ⟨I²⟩ = ⟨I⟩²(1 + σ_I²/⟨I⟩²). At fixed average power: CW
coherent laser gives the baseline; thermal or fully-developed speckle gives ×2; a mode-locked
train of duty cycle *d* gives ×1/*d* (for 100 fs at 80 MHz, *d* ≈ 8×10⁻⁶, so ~10⁵).

---

## Appendix B: Rules of Thumb

**Foundations**
- Light arrives in countable lumps; a detector converts lumps to electrons.
- Detectors never see the optical wave, only how much light arrived during their response time.
- One electron is unmeasurable: multiply it, accumulate many, or use more light.
- The light's own randomness is √N and no detector fixes it. Getting below it is the win.

**Nonlinearity order**
- "Quadratic" describes the relationship to the field, not a curved output. Output vs
  brightness is linear.
- Two-photon signal ∝ brightness², which is why femtosecond pulses, why free sectioning, and
  why it doubles your relative noise.
- In two-photon microscopy the nonlinearity lives in the sample; the detector is an ordinary
  PMT.

**Coherent detection**
- Adding a strong reference gives noiseless optical gain, recovers phase, and rejects scrambled
  wavefronts for free.
- It cannot be used on fluorescence — spontaneous emission has no phase relationship to the
  excitation.
- Broader source spectrum → finer depth gating. Messy light is an asset here.

**Detectors**
- Photodiodes have better QE than PMTs and far worse sensitivity. QE ≠ sensitivity.
- Photodiode front ends: fast, quiet, sensitive — pick two.
- APD gain is noisy and only pays when read noise dominates.
- SPAD dead time caps count rate *and* biases lifetimes if you run bright.

**Cameras**
- Crossover is ~2 photoelectrons per pixel per *frame*: below it use gain, above it don't.
- You can move yourself across the crossover with binning and frame rate.
- Fixed-pattern noise doesn't average away. Calibrate, don't accumulate.
- Cooling only matters once dark current exceeds read noise — i.e. for long exposures.
- Check for NIR etaloning before believing structure beyond 750 nm.

**Datasheets**
- At 1240 nm, A/W = QE. Convert responsivity to QE before comparing anything.
- Silicon responsivity peaking near 950 nm is bookkeeping, not performance.
- NEP × √bandwidth = your real noise floor. D\* compares technologies, NEP compares parts.
- Bit depth is not dynamic range.
- Run a photon transfer curve. It takes an afternoon and verifies most of the datasheet.

**System design**
- Étendue is conserved: past the point of filling the acceptance, a bigger lens buys nothing.
- Get closer to the sample; open the slit; reformat with fibres; skip the spectrometer.
- QE gains are capped at ~2.5×; collection gains are often 100×. Optimise collection first.
- Encoded multiplexing helps when read-noise limited and *hurts* when shot-noise limited.
- Your photon budget is fixed by bleaching before the experiment starts, and space, spectrum,
  time, and SNR all draw from the same account.
- Speckle is not detector noise. Neither is drift, motion, or bleaching decay.
- In thick tissue, non-descanned detection often beats every other optimisation.
