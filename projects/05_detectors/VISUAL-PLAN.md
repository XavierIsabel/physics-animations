# Episode III·1 visual plan — make each scene *show* the limit

> Strand III of *Reading Matter with Light*; the series plan is `SERIES-PLAN.md`
> at the repo root, the story and narration are in `SCRIPT.md` beside this file.
> **Status: COMPLETE. All 14 scenes built, audited, frame-checked and paced
> (13 min 59 s).**

## Status

| # | Scene | Visual | Status |
|--:|------:|--------|--------|
| 1 | S1 lumps | three glasses under UV; dim the lamp until the glow resolves into flashes | **done** (55.3 s) |
| 2 | S2 electron | one electron against an amplifier's hiss, drawn to the same scale | **done** (55.1 s) |
| 3 | S3 options | one diagram growing exactly three branches, one per glass | **done** (46.1 s) |
| 4 | S4 multiply | photocathode into vacuum, dynode cascade, the same hiss now dwarfed | **done** (57.0 s) |
| 5 | S5 cost | five identical photons, five different totals; wide pulse-height histogram | **done** (66.1 s) |
| 6 | S6 accumulate | buckets filling; the read toll paid once instead of continuously | **done** (50.9 s) |
| 7 | S7 dark | lid on, buckets still fill; read vs dark contributions crossing | **done** (46.0 s) |
| 8 | S8 photodiode | bare junction; QE bars; then one photon, and only the tube answers | **done** (63.9 s) |
| 9 | S9 floor | steady source, scattering counts, then three detectors and one √N | **done** (66.7 s) |
| 10 | S10 winning | log-log: flat detector floor vs rising √N, and the crossing | **done** (60.1 s) |
| 11 | S11 gain | the crossover numbered; gain helps left of it, costs √2 right of it | **done** (71.0 s) |
| 12 | S12 étendue | milk into all angles vs one slit; bigger lens changes nothing | **done** (74.1 s) |
| 13 | S13 budget | riboflavin counter falling; one pot, four straws | **done** (66.1 s) |
| 14 | S14 recap | montage collapsing onto the SNR equation, three terms lighting up | **done** (60.9 s) |

## The visual through-line

One image recurs and must look the same every time: **three glasses under a UV
lamp — tonic water, olive oil, milk.** Bright, faint, and buried in scatter. S1
builds them, S3 assigns one to each escape route, S12 and S13 come back to the
milk, S14 closes on the row. If a scene cannot be traced to that picture, it does
not belong in this episode.

I·1's recurring object was the correlation `<Eᵢ*Eⱼ>` drawn as an area; II·1's was
a charge being driven. This episode's is the row of glasses, and the reason it
works is that it encodes the episode's own argument: the three escapes are not
three products, they are three answers to *how much light you have*.

## The three glasses must stay physically honest

Verified before scripting (searches recorded below). These are the properties the
drawing asserts, so they have to be right:

| | Fluorophore | Excitation | Emission | Why it looks the way it does |
|---|---|---|---|---|
| Tonic water | quinine | 250 and **350 nm** | **450 nm**, blue | quantum yield **0.55**, and it is concentrated. Genuinely bright under a blacklight |
| Olive oil | chlorophylls, pheophytins | ~430 nm | **~675 nm**, deep red | not gold-green, which was the first assumption and was wrong. Tocopherols add a weak ~525 nm band |
| Milk | riboflavin | ~370 and ~450 nm | **~525 nm**, yellow-green | dilute, and milk scatters so hard that its own glow comes back diffuse rather than dim-but-clean |

**Milk is hard because it is diffuse, not merely because it is faint.** That is a
better fact than the one originally planned, and S12's étendue argument depends
on it: draw milk emitting from its whole volume into every direction, never as a
point source.

**Do not draw olive oil green.** It glows red.

## Colour, carried from Episodes I·1 and II·1

Photons and the measured quantity stay amber (`HIGHLIGHT`), as in both built
episodes. Impossibility results and the detector's own noise are red
(`NEGATIVE`), as II·1 used red for depolarization — and here the two coincide
usefully, because the detector's noise floor *is* the enemy. Amplifier hiss is
`MUTED`. **New for this episode:** electrons need a colour distinct from photons
or S2 and S4 will be unreadable; `ACCENT_2` (green) is free, since this episode
has no radiated wavelets.

The one place to be careful: S9 puts the light's randomness (amber) and the
detector (red) on screen together and the entire scene is the claim that the
amber one is not caused by the red one. They must never share a colour.

## Callbacks that must match what the earlier episodes actually showed

Verify these against the built scenes before using them, not against memory:

- **S1 quotes I·1's opening obstruction** — "you cannot watch E(t)". Check the
  wording in `02_polarization/SCRIPT.md` before paraphrasing it. The point is
  that S1's obstruction is the same *shape* about a different quantity, so the
  echo has to be recognisable.
- **S12 and S13 reuse milk from II·1's S10** (`04_matter/s10_milk.py`), where it
  was the ensemble of scattering geometries that destroyed polarization. Same
  visual language for the scatter.
- **S14's teaser points at interferometry**, not at two-photon. Per
  `SERIES-PLAN.md`, coherent detection is reserved for a future interferometry
  episode; the teaser sets up "it needs a second beam" and stops there.

## Physics already verified (numbers are safe to put on screen)

Checked numerically or against sources while planning.

- **Photon rate at 550 nm:** 1 mW → 2.77e15 /s, 1 nW → 2.77e9 /s, 1 fW → 2.77e3 /s.
- **Poisson scatter:** N=100 → σ=10 (10%); N=10⁴ → 1%; N=10⁶ → 0.1%. S9's printed
  counts are `poisson_counts(100, n, seed=42)` → **109, 112, 108, 87, 96, …**,
  sampled rather than invented, and the seed is pinned here so the frame check
  and the pacing pass see the same numbers.
- **PMT excess noise**, many stages: F = δ/(δ−1). δ=4 → F = **1.3333**, and
  `excess_noise_factor(4, 10)` agrees to 1e-5. A single stage already gives
  1.25: the *first* dynode dominates, which is why it is the one that gets
  designed carefully.
- **S5's five cascades** are `cascade(4, 10, n=5, seed=1234)` → 1.45e6, 0.59e6,
  2.28e6, 1.79e6, 0.67e6 against a mean of 4¹⁰ = 1.05e6. As multiples of the
  mean: **1.38, 0.56, 2.18, 1.70, 0.64**. A four-fold spread between the
  smallest and largest, from five *identical* input photons — the scene does not
  have to exaggerate anything.
- **The avalanche penalty is checked, not asserted:** `snr(N, η=0.8, F=2)` equals
  `snr(N, η=0.4, F=1)` to machine precision, which is the exact statement that
  EMCCD gain costs you half your quantum efficiency (`tests/test_detect.py`).
- **Camera crossover:** ηN\* = σ_r²/F. With σ_r = 1.5 e⁻ and F = 1 this is
  **2.25 e⁻/pixel/frame**; say "about two" and put σ_r on screen beside it.
- **EMCCD:** stochastic multiplication gives F = 2 in variance, i.e. an SNR
  penalty of √2, which is exactly equivalent to halving quantum efficiency.
  Appendix A's convention has F multiplying *variance*, and `shared/detect.py`
  must follow it or S11's number will be wrong by a square.
- **Collection:** solid angle ∝ 1/d², so halving working distance gives ×4.
- **Riboflavin photodegradation in milk:** driven by visible light 415–455 nm;
  52.6–67.5% of total riboflavin lost within 3 days of light-exposed refrigerated
  storage, 95–98% by 21 days. The off-flavour ("sunlight flavour") is methionine
  oxidised to methional, with riboflavin acting as the *photosensitizer*. So the
  honest S13 line is that light destroys the riboflavin and that this is why milk
  is not sold in clear bottles — both true — and **not** that the flavour damage
  is the riboflavin itself.

## Numbers that are still open

Do not put these on screen until checked:

- The "collection efficiency is about 1%" figure. It is plausible for a diffuse
  sample into a spectrometer but it is not universal, and the script currently
  avoids quoting it — S12 makes the étendue argument geometrically instead. Keep
  it that way unless a specific configuration is stated.
- Silicon QE at specific wavelengths. S8 quotes a range (80–95%) rather than a
  point, deliberately.

## What was cut, and why

Kept here as well as in `SCRIPT.md`, because this file is where the reasoning
survives:

- **The photodiode amplifier triangle** (fast, quiet, sensitive: pick two). A
  real law, and a fourth idea in a scene whose one idea is that QE is not
  sensitivity. Cut under the one-idea-per-scene rule, against a fact that was
  genuinely fun. If S8 ever feels thin, this is what to add back.
- **CCD versus CMOS**, fixed-pattern noise, EMCCD internals. S11 needs the
  *trade*, not two product histories. Fixed-pattern noise is a Strand IV idea: it
  is an artefact that looks like signal, which is a different subject.
- **Superconducting nanowires.** One more device in a family list, attached to no
  obstruction in the spine. A detector episode that ends on a device list has
  lost its argument.
- **Datasheet literacy** (responsivity vs QE, NEP, D\*, bit depth, the photon
  transfer curve) and **the timing pathologies** (afterpulsing, pile-up,
  crosstalk, the IRF diffusion tail). Both are Strand IV.
- **Coherent detection and two-photon absorption.** Recorded in `SERIES-PLAN.md`.

## What building S9 taught (apply to the rest)

The riskiest scene is built and it works, but three things had to be fixed after
the first render, and all three are general:

- **An empty box with a changing label is not a detector swap.** The first
  version changed only the word under a blank rounded rectangle, which asserts
  the swap instead of showing it. Each detector now has distinguishable innards
  (dynode chain, pixel array, diode symbol) that cross-fade with the name.
- **If the narration says "open the window", something must open.** The counting
  window began as a concept mentioned in the script and drawn nowhere. It is now
  a shutter whose blades meet when shut, and photons are *not drawn* past a shut
  shutter, so the gap behind it visibly empties. This is the cheapest possible
  way to keep a picture ahead of its narration, and the same test should be run
  on every remaining scene: read the narration, list every verb, and check the
  screen does each one.
- **The auditor does not catch drawing-on-text.** It only compares text against
  text, so a fully-open shutter blade sat across the words "on average" and
  passed. Frame sampling caught it. Non-text geometry that moves needs its
  extreme positions checked by eye, not just its rest position.

## Traps specific to this episode

- **Randomness must be seeded.** Every stochastic visual (S5's cascade, S9's
  counts, S1's flash positions) has to be deterministic across renders or the
  frame-check and the pacing pass will disagree with each other. `shared/detect.py`
  carries a module-level `SEED`, following `shared/optics.py`.
- **"Drawn to the same scale" is the whole argument in S2 and S4.** If the hiss
  is redrawn at a convenient size in S4, the scene asserts its conclusion instead
  of demonstrating it. Reuse the identical mobject.
- **S9's histogram must be built from real samples.** A hand-drawn bell curve
  would make the scene a caption of the idea rather than evidence for it, which
  is the failure mode this repo keeps re-learning.
- **Log-log axes** in S10 and S11: label the decades, and check the √N line
  really has slope ½ on screen rather than an eyeballed diagonal.

## What building the rest taught

Recorded because these are general, and because the last one is a hole in the
tooling rather than a mistake in a scene:

- **The auditor compares text against text only.** Every remaining composition
  fault was a drawing sitting on a caption: S1's lamp body and its open shutter
  blades, S2's hiss trace spiking into the caption band, S12's acceptance wedge.
  All rendered perfectly and all passed the audit. Frame sampling is not
  optional, and moving geometry has to be checked at its EXTREMES, not at rest.
- **`always_redraw` plus `become` leaves a stale submobject when the line count
  changes.** S11's readout appeared to overlap itself because it switched
  between two and three lines. Keeping the line count constant fixed it. Prefer
  a fixed-shape readout over a conditional one.
- **Scanning `self.mobjects` to clean up is fragile.** S5 tried to clear a panel
  by removing every `Rectangle` left of x = -0.8 and left all the text labels
  behind, which then sat on the next beat. Collect what you build into a
  VGroup and fade that.
- **A readout must be pinned to the physics, not to the drawing.** S12's
  collected-light figure is computed from `collected_fraction` on the
  sample-side geometry alone, so it *cannot* respond when the lens grows. That
  is the scene's claim, and wiring the number to the picture would have let it
  drift into agreeing with whatever was drawn.
- **The exact solid angle is not the paraxial one.** Halving the working
  distance gives 3.87x at f/4 and 3.98x at f/10. The aperture was reduced so the
  on-screen figure agrees with the narration's "quadruples" rather than
  quietly contradicting it.
