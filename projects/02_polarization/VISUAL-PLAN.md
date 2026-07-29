# Episode 1 visual plan — make each scene *show* the idea

> Part of a four-episode series; the plan is `SERIES-PLAN.md` at the repo root.
> The coherence scenes (old S9/S10) have moved to Episode 4 in
> `projects/03_coherence/`. **Episode 1 is complete: all 12 scenes are built,
> verified and paced (~9 min 32 s).**

## Play order is not numerical order

`SCRIPT.md`, the `Makefile` and `scripts/build_series.sh` all run:

    S1 · S1b · S2 · S3 · S6 · S7 · S7b · S4 · S4b · S5 · S8 · S11

Scenes keep the numbers they were built with and are never renumbered, because
they are cross-referenced by number in four places. The order changed when S7b
and S4b landed, and the reason is content, not tidiness:

- **S7b must precede S4b.** S7b ends on the one thing a frozen ellipse cannot
  show, the sense of rotation; S4b's whole obstruction is that a linear
  polarizer cannot measure exactly that. In the old order the payoff ran before
  the setup.
- **S4b must precede S5 and S8.** S5 plots P and S8 normalizes by S0; both were
  previously using quantities the episode had not defined yet.
- Three narration lines were rewritten for the new seams, all at neutral word
  count so no verified scene needed re-rendering: S4's opener (its "that
  relationship" pointed past the newly inserted S7b), S8's opener (it
  introduced the Stokes parameters that S4b now derives, and said *three* where
  S4b says four), and one clause in S11's recap.

The storyline (SCRIPT.md) is locked. This plan replaces equation-dumps and
text-lists with real visuals. Status tracked here so the work can resume cleanly.

## Keep (already visual) — small enhancements only
- **S1 wave** ✅ — 3D wave blurring. *Enhanced:* ends on a detector panel reading
  a single steady `I = 1.00`.
- **S3 phasors** ✅ — *Enhanced:* two rotating phasor dials (Eₓ, E_y) drive the
  field vector; each drops a line onto the real axis so the projection *is* the
  component. `E=Eₓx̂+E_yŷ` dropped.
- **S5 drift** ✅ — **recut as a journey through tissue.** Everything hangs off one
  depth axis: marker walks the slab, the ellipse rides above it deforming
  *continuously* (no flashing) and leaving faded ghosts, `P(z)` plotted live
  below. Fixes "what is linked to what" — cause, effect and measure now share
  an axis. Drift walks the **Stokes direction**; see the physics note below.
- **S6 phase** ✅ — smooth morphing ellipse. keep.
- **S7 amplitude** ✅ — rotating line. keep.
- **S8 Poincaré** ✅ — *Enhanced:* one live point driven by (phase, amplitude, P):
  equator→pole (S6), around the equator (S7), then pulled inward (S5).

## New scenes (built this pass)
- **S7b ellipse** ✅ — built on an *impossibility*, not a definition. Three
  Lissajous thumbnails (1:2, 2:3, 3:4) are shown as the foil, then the ratios
  are forced to 1:1 and all three collapse into ellipses: same frequency means
  the zoo is unavailable. Then one large ellipse with its azimuth arc and minor
  axis, a legend that gains a row as each feature is drawn, and finally the
  curve splitting into two identical copies running opposite ways.
- **S4b Stokes** ✅ — the episode's payoff. Counts measurements until it hits
  the wall: a circular state and an unpolarized state give *identical* readings
  at every analyzer angle, drawn as two traces (solid blue, dashed white) lying
  exactly on top of each other for two full turns. A λ/4 badge then splits them
  and the fourth number arrives. Only then do the four readings become J and P.

## Reworks (fall flat → real visuals)
- **S4 energy** — ✅ DONE. Geometric `(a+b)²` square: a²(blue) · b²(green) · two
  a·b(amber) = the correlation as a measurable area; analyzer rotates → cross-term
  area grows.
- **S2 why-E** — DONE (driven electron; renders, not yet frame-reviewed/paced). **Driven electron:** E shoves a charge back and forth
  (big); magnetic `v×B` force = tiny perpendicular twitch → "matter feels E". Then
  B as E's locked 90° twin ("same info — plane wave"); a quick Faraday-rotation
  vignette (ellipse rotating through a medium) for the μ-tensor caveat. Minimal
  equations.
- **S9 three faces** — ✅ DONE. Fresnel–Arago hook kept; the text-box slices are
  replaced by three live panels driven by the master correlation's own knobs
  (each lights up in the equation as its panel plays): component→morphing
  ellipse; τ→two wavetrains sliding apart, fringes washing out; r₁,r₂→two slits
  separating, visibility falling off (van Cittert–Zernike).
- **S10 unified-W** — ✅ DONE. Two points ride the beam joined by a correlation
  link whose brightness tracks η (live, 0.10→1.00); the 2×2 W rides above the
  pair; sliding r₂→r₁ folds the link to a point and W becomes J.
- **S11 conclusion** — ✅ DONE. Eight thumbnails replay one beat each, then
  collapse inward as ⟨Eᵢ*Eⱼ⟩ writes in. Laid out 4×2, not on a ring: on a ring
  the diagonal cells sit close enough that each caption lands on its
  neighbour's icon.

## As a whole
The correlation ⟨Eᵢ*Eⱼ⟩ recurs as ONE object: an *area* (S4), a *cloud* (S5), a
*link* (S10) — paid off by the S11 montage.

## Physics audit (pass 2) — what was actually wrong
- **S4 `|E|²` had a cross term that does not exist.** For *orthogonal*
  components `⟨|E|²⟩ = Iₓ + I_y`, full stop. This inverted the lesson: the
  reason you need an analyzer is that the cross term is *absent* until you
  rotate the basis. S4 now derives it via the projection `û_θ`. **Fixed.**
- **`TwoBeamInterference` used visibility = cos²Δ.** The interference term
  carries the vector overlap `e₁·e₂ = cosΔ`, so visibility is `|cosΔ|`; cos² is
  Malus' law for analyzer transmission, a different quantity. They agree at
  0° and 90° — the only two angles S9 draws — which is exactly why it survived.
  **Fixed + regression-tested.**
- **S10 showed `J_ij = W_ij(r,r)`.** Off by a transpose under our own
  conventions (`J` conjugates its second index, `W` its first), so the true
  relation is `J_ij = W_ji(r,r)`. **Fixed + pinned by a test.**
- **`optics.py` cited Born & Wolf for the S3 sign.** Not a bug — the sign is
  correct for this project's `e^{+iωt}` convention — but B&W use `e^{-iωt}` and
  write the opposite sign, so the citation was misleading. The time convention
  is now stated, with a warning that the pair must be quoted together.
  **Documented.**
- **S10's η is asserted, not computed** — the Gaussian Schell-model form
  evaluated directly, unlike S5's P which is measured off the ensemble. Now
  said plainly in the source. **Documented.**

## House style (typography)
**Definitions** use `definition(term, lines)`: the term in bold, an italic
`def.` beside it, body centred underneath. One format for every term the
series defines.

**Off-centre captions belong to a column**, not to a hand-picked x. Pass
`column=(i, n)` (or `(i, n, span)`) and the line is centred on that column and
shrunk to fit it, so captions serving different panels can never reach into
each other however the wording changes later. For a *row* of captions use
`fit_columns`, which scales the whole set by one shared factor: fitting each to
its own column independently keeps them apart but leaves them visibly different
sizes, which reads as sloppy rather than deliberate.

One system, defined in `shared/theme.py` and reached through the `Typography`
helpers on `BaseScene` / `Base3DScene`. Do not hand-roll `Text()` in a scene:
go through `pin_title` / `conclusion` / `caption` / `annotation`, which is what
keeps size, face and colour identical from scene to scene.

- **Structure.** Every scene opens with a Title Case title pinned top and lands
  on a sentence case takeaway pinned bottom. Captions sit wherever the drawing
  needs them.
- **Face.** All prose is sans (`Text`). A serif face appears *only* inside
  mathematics (`MathTex`) so equations read as a different kind of object.
  Prefer Unicode (δ, η, °, →) over dropping into LaTeX mid-sentence.
- **Case.** Titles are Title Case; everything else is sentence case.
- **Titles are questions**, each scene answering the one it opens with, so the
  series reads as a spine rather than a list. Half questions and half
  statements looked accidental. The one exception is deliberate: S9 swaps to a
  statement mid-scene (*Interference Is a Correlation Too*) because that title
  change *is* the answer landing.
- **No dashes** anywhere in on-screen text: use a colon, a comma, or two
  sentences. Next to equations a dash reads as a minus sign.
- **Scale.** `TITLE_SIZE` 36 · `CONCLUSION_SIZE` 32 · `BODY_SIZE` 28 ·
  `LABEL_SIZE` 22 · `MATH_SIZE` 34 · `MATH_LABEL_SIZE` 30 ·
  `MATH_DISPLAY_SIZE` 72 (the one hero equation a scene lands on).
- **Width guard.** The helpers shrink any line wider than `SAFE_WIDTH` (12.8).
  It is a backstop, not a licence: a line that trips it is usually too wordy.
  Silent clipping at the frame edge is invisible until someone watches that
  exact second, which is why this is enforced in code rather than by eye.

## Scene composition: the three-band layout
A scene should use the whole frame, in three bands:

- **top** — title, plus the beat's caption as a subtitle. Full width, centred.
- **middle** — the content. Where a scene has a supporting visual *and* a
  block of maths, these are two columns: visual left, maths right of centre,
  so the content spans the frame instead of clustering.
- **bottom** — the takeaway. Full width, centred.

S4 was reworked into this after the content all crowded the top half, the
lower third sat empty, and the plane floated at its own vertical centre
disconnected from the maths it was recalling. Note the deliberate asymmetry:
the top and bottom bands are screen-centred because they span the frame, while
the maths sits right of centre to balance the plane on the left. A caption that
labels a *column* must sit on that column; a caption that is a *subtitle* stays
screen-centred.

Check the middle band actually fills the width: content clustered in the left
two thirds with an empty right third is the failure mode to look for.

## Legibility fixes (same pass)
- **S8 Poincaré labels overlapped.** Root cause: H and +45 sit *exactly* on the
  positive S1/S2 axis ends, where the axis labels were — they collide at any
  camera angle. S1/S2 labels moved to the negative ends (S3 keeps the positive
  end, since the circular state plotted sits at −S3), and every state label now
  carries an explicit 3D offset instead of `add_state`'s one-size nudge.
- **S11 still replayed the `(a+b)²` square** after S4 stopped using it — a
  montage beat the viewer never saw. Now a `û_θ` analyzer icon matching S4.
- **S1's frequency caption was struck through by the z-axis.** Fixed with
  explicit `z_length`; note that shrinking `z_range` alone does *not* work,
  since manim maps any range onto the same screen length.
- **S7 was blank on a large fraction of frames.** Its vector passes through
  zero twice a cycle and the traced path dissipates, so there was often no line
  on screen while the readout still quoted an angle. Now draws the locus
  persistently (the trick S6 already used).

## Is depolarization continuous? (S5)
Both, at different levels — and the scene shows the split. The **ensemble
average** `P(z)` is smooth: propagation obeys a linear transfer equation, so
nothing about it can make P jump. A **single realization** is not: each
scattering event kicks the state discontinuously. Genuine discontinuities in P
come from interfaces and optical elements — a Fresnel boundary, a waveplate, a
polarizer (which snaps P to 1) — i.e. from *space*, not from propagation. And
P need not be monotonic: Mie scattering's "polarization memory" lets circular
outlive linear, and some media repolarize light.

## Physics note (S5) — why the drift had to change
Drifting only the ellipse's *orientation* can never depolarize: rotating an
ellipse never changes its handedness, so the orientation-averaged J keeps its
circular component and P is pinned at 2ab/(a²+b²) — 0.72 for the axes used —
no matter how long it runs. Real depolarization scrambles shape and handedness
too, so the drift walks the state's **Stokes direction** over the Poincaré
sphere. P is computed from the accumulated J, so the readout is the honest
number rather than a scripted countdown.

## Status: complete
All 12 scenes render, pass the composition auditor with zero output, and sit
within ~1 s of their SCRIPT.md targets. `make series` → `media/polarization.mp4`,
**9 min 25 s**.

`SERIES-PLAN.md` guessed these last two scenes would take the episode to ~13
minutes; they take it to ~9:25. The guess was optimistic rather than the scenes
being thin. Both are paced from their own word counts, and padding to hit a
runtime would break the rule that length is set by the subject being finished.
More length needs another *question*, not longer holds.

## S11 montage: now ten icons, in play order
Two thumbnails added, and a real bug fixed while doing it. **The icon list was
still in the old play order**, running S4 and S5 ahead of S6 and S7, so after
the reorder the recap was walking a path the episode no longer takes, while its
narration opened by promising to retrace it. Order is now wave, phasors, phase,
amplitude, ellipse, project, four energies, depolarization, sphere, J.

- **S7b's icon** is a figure-eight morphing into an ellipse, blended pointwise
  between the two curves. Sweeping the frequency ratio instead would be more
  literal but at a non-integer ratio the curve does not close, and a scribble
  this small reads as a rendering fault rather than as physics.
- **S4b's icon** is a dashed flat line with a sinusoid that starts exactly on
  top of it and then swings out: the obstruction and its resolution, one
  tracker, no caption needed.
- **Captions are two lines each now.** Five columns are 2.09 units against the
  old four columns' 2.75, and at one line the shared fit factor was 0.77, under
  the auditor's 0.80 threshold. Two lines put it at 0.91, set by
  "Depolarization" alone: one unbreakable word, and the house term, so it keeps
  the slight shrink. The captions also drop further below their icons, since a
  two-line block at the old offset reached into the bottom of its own icon.

S11 grew from 51.8 s to 58.2 s, and its narration grew with it (100 to 118
words) rather than the extra beats being padded around.

## What was wrong in the new scenes (and why the fixes are right)
Kept for the same reason as the audit section above: each of these rendered
perfectly and was caught only by looking.

- **S7b's two panels collided with the legend.** They were placed on columns 0
  and 1 of *two*, which put the right-hand panel straight through the legend
  text. The composition auditor could not see it: it compares text against
  text, and a panel is a `Rectangle`. Moved to columns 0 and 1 of four.
- **S7b labelled its azimuth arc in place**, and the dashed major axis ran
  through the label at exactly the angle being measured. The measured values
  moved into the legend; the drawing keeps only the arc.
- **S7b's two sense arrows pointed the same way.** The fix for "put both arrows
  on the same part of the curve" was to negate t, which lands on the same two
  points in the same *order*. The identity is `point(t, −δ) = point(−t, +δ)`, so
  the range has to be **reversed**, not negated. Now they sit on one arc
  pointing oppositely, which is the beat's entire claim.
- **Text was morphed rather than cross-faded.** `Transform` between two
  different strings interpolates glyph outlines and spends a second as garble.
  Captions now swap with an offset fade.
- **S4b's second trace was invisible for the whole beat.** The unpolarized
  curve was drawn under the solid one and, coinciding exactly, could not be
  seen at all: the scene's central claim had no evidence on screen. It is now
  dashed with an explicit `z_index`, so "two states, identical readings" is
  something the viewer can actually see.
- **S4b's λ/4 badge straddled its panel border** and touched the state label.
  Its position was derived from the panel centre; it now takes its own centre
  from a laid-out vertical budget.
- **S4b's axis label collided with the interim verdict.** Caught by the
  auditor, not by eye.
- **S4b's beat 4 left the right half of the frame empty for six seconds.** The
  four readings now start screen-centred and slide aside as J arrives.

## Physics found while building these
- **The quarter-wave plate had the wrong time convention.** `diag(1, +i)` is
  the `e^{-iωt}` form; this project uses `e^{+iωt}`, which gives `diag(1, -i)`.
  It flipped the sign of S3. It survived the first check because the wrong
  plate is *identical* to the right one on H, V, +45 and -45 — every state with
  S3 = 0, which is exactly what one reaches for first. Same failure shape as
  the old `cos²Δ` visibility bug. Both plates are now compared explicitly in
  `tests/test_stokes.py`. **Fixed + pinned.**
- **The azimuth of a circle is undefined**, so `polarization_ellipse` returns an
  arbitrary tilt at Ax = Ay, δ = 90°. Not a bug; the ellipse test skips that
  case explicitly rather than pretending to check it.
- **Nothing on screen in either new scene is typed in.** Every number, trace
  and arc is computed through `shared.optics` from the state being drawn, so
  the picture and the numbers beside it cannot drift apart.

---

# Build brief: the forward-reference card (BUILT in S1)

**Status: built and verified in S1.** The helper is `shared/promise.py`, the
geometry is pinned by `tests/test_promise.py`, and it is applied in
`s1_wave.py` on the promise clause. S2 is still **not** built: the narration
question below has not been answered.

The design section below is unchanged, because it is the spec for every future
card, not a record of this one. What the build settled is recorded in
"As built" at the end.

## The problem

Ep 1 makes promises it does not keep in-episode. Today there is exactly **one**
in the narration: S1's *"Not every state does, and a later episode shows where
it stops."* The viewer has no signal that this has a home, and a promise with no
address does not reassure: it reads as hand-waving.

S11's closing teaser already solves the *end-of-episode* case, and solves it
well, by quoting a beat the viewer has already watched so it reads as "more of
that". A mid-episode tease cannot do that, because it points forward at
something not yet seen. It therefore needs a genuinely new image, which is
exactly why it has to be small, framed and brief.

## The design, and the reasoning behind each rule

What pulls a viewer out of an explanation is **context switching**, not
duration. Every rule below follows from that.

1. **Overlay, never cut away.** The card slides into a corner while the main
   animation keeps running underneath. Stop the scene and it reads as an ad
   break; let it run and it reads as a margin note. This is the biggest lever
   and the one not to compromise on.
2. **Identical every time**: same corner, same size, same border treatment. A
   recurring device costs attention *once, ever*: after the first the viewer
   recognises the shape and may choose to look or not. This is why it must be
   ONE helper in `shared/`, not hand-rolled per scene. An instance 10% larger or
   in a different corner gets re-parsed as new information and the saving is
   lost.
3. **Give it an address.** "Later" does not reassure; "Episode 3" does. The
   reassurance comes from the debt having a destination, not from admitting it
   exists. Picture, about three words, and the episode.
4. **Land it on the sentence boundary** where the promise is spoken. That is the
   natural breath in the narration; placed mid-argument the card competes,
   placed on the clause it costs nothing.
5. **Frame it as marginal**: a visible border in `MUTED`, distinct from the
   diagram's palette. The frame is what says "aside" without a word doing that
   work.
6. **Cap at two or three per episode.** Four and the device becomes noise, and
   the reassurance inverts into "this series keeps deferring things".
7. **~2.5 to 3 s.** Enough to read three words, short enough not to compete.

## Where it applies

- **S1, at "Not every state does"** points at I·2's closing beat (which is
  itself only planned; see `SERIES-PLAN.md`). This is the one clear case.
- **S2 is a candidate but is NOT a free change.** Its debt (we track E because
  that is what instruments reach, not because B is uninformative; II·2's Faraday
  pays it off) is **deliberately not on screen**, and the script note says so. A
  card there needs narration to introduce it, which changes S2's word count,
  which changes its target. That is a story decision plus a re-pace, not a
  visual one. **Get a decision before building it.**

## Build steps

1. `promise_card(thumbnail, label, destination)` in `shared/`: framed, fixed
   corner, slide in / hold / slide out, and it must never pause the scene.
   **Done** (`shared/promise.py`).
2. Apply in S1 on the promise clause. **Done.**
3. S2 only if the narration question above has been answered. **Not done**, and
   it should not be until that decision is made.

## Two traps this episode has already sprung

Both cost real time in the session that wrote this brief; do not rediscover
them.

- **`MANIM_AUDIT=1` is vacuous on S1.** It subclasses `Base3DScene`, which does
  not mix in `Compose`, so the auditor never runs and zero output means nothing.
  Check with `Compose in Base3DScene.__mro__`. 3-D scenes are verified by frame
  sampling, as `references/verify.md` says.
- **Re-render is not re-stitch.** `media/polarization.mp4` is built by
  `scripts/build_series.sh` from already-rendered scenes. Re-rendering a scene
  does NOT update it, and the stale file will play the old scene while the new
  one sits correct on disk. Compare mtimes: stitch newer than every scene, scene
  newer than its `.py`. Related: a render that ERRORS leaves the previous `.mp4`
  in place, so `ffprobe` will happily report a duration for a render that
  crashed. Grep the render output for `Error|Traceback` as well.

## Pacing note

S1 is at 100 words / 48.9 s target / 48.87 s rendered. It has been mis-paced
three times, each time because words changed without the animation being
re-checked, and once because the *target itself* was wrong. Any narration change
here must be re-counted, and the scene re-rendered and re-stitched, not assumed.

## As built

What the build settled, over and above the design rules. Everything here is a
property of the *device*, so a second card must match it rather than re-decide.

- **Corner: bottom right**, card bottom edge at y = -2.85, right edge 0.32 in
  from the frame edge. The three-band layout leaves only the two bottom corners
  reliably quiet; right rather than left because the house layout puts a
  scene's supporting visual on the left, and because a card pointing onward
  reads better in the direction of reading. `BASE_Y` is set so the card clears
  the top of a pinned takeaway, which `tests/test_promise.py` checks against
  the real `conclusion()` helper and the longest takeaway in the series.
- **Size 2.95 x 2.10**, about 5% of the frame's area. Neither number was
  chosen: the **width** is set by the label, since three words at the
  annotation size (22) run to ~2.6 units and the alternative to fitting them is
  setting the card's only real line in type smaller than anything else in the
  series; the **height** is set by the picture, because at the first size tried
  the thumbnail read as a scatter of marks rather than as an experiment, which
  defeats the point of showing a new image at all.
- **2.8 s** (0.40 in, 2.00 held, 0.40 out), inside the 2.5 to 3 s window.
- **S1's card**: a beamsplitter with one detector lit, "Never two clicks",
  "I·2 · Coherence". The label is the *obstruction* rather than a fact, which
  is the series' method, and it poses a question instead of answering one. The
  destination drops the word "Episode" because the narration that triggers the
  card has just said it; the card's job is only to say which.
- **The narration did not change**, so S1 is still 100 words and still 48.87 s.

### A third trap, found building this

- **Splitting a beat into more `play()` calls makes it LONGER.** manim rounds
  every `play()` up to a whole frame, so replacing S1's single 5.0 s travel with
  five shorter plays added 0.13 s (2 frames at 15 fps) to a scene whose pacing
  note records three previous mis-pacings. Every part of the card, and the lead
  before it, is now a whole number of frames at 15 fps, which is also a whole
  number at 60 fps. `tests/test_promise.py` pins this. **Any future card must
  be inserted the same way**, taking its 2.8 s out of a beat that already
  existed rather than adding to one, and the scene's duration re-measured
  afterwards rather than assumed.
