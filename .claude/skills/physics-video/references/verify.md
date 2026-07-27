# Verification

**A scene is not done when it renders. It is done when it has been verified.**
Rendering only proves the code ran. Every layout bug in this repo rendered
perfectly.

Run this gate on every scene before calling it finished, and again on the whole
series before shipping.

## 1. Automated composition audit (always run this first)

```bash
MANIM_AUDIT=1 uv run manim render projects/<proj>/<file>.py <Class> -ql 2>&1 | grep '\[audit\]'
```

`shared/compose.py` hooks `self.wait()` and inspects everything on screen at
every hold, because a hold is exactly what the viewer stops and reads. It
reports:

- **off-frame** - anything reaching past the frame edge (silent clipping)
- **text overlap** - two text mobjects whose boxes intersect
- **shrunk to fit** - text the typography helpers had to scale below 80%,
  meaning the line is too long; shorten it or add a line break

**Zero output is the pass condition.** Run it on every 2-D scene. It costs one
render and it has caught bugs that survived several rounds of eyeballing.

3-D scenes (`Base3DScene`) are *not* audited: world coordinates and
fixed-in-frame screen coordinates are not comparable, so overlap there would be
noise. Verify those by frame sampling (step 2).

> Verify the verifier too. The first version of this auditor used
> `get_center()` with `.width` and reported a false off-frame error on a
> NumberPlane, whose `.width` (6.19) disagrees with its actual left/right span
> (2.48). When a tool reports something surprising, confirm the tool before
> "fixing" the scene.

## 2. Frame sampling (composition by eye)

The auditor catches mechanical faults. Composition still needs looking at.

```bash
V=media/videos/<file>/480p15/<Class>.mp4
for t in 5 15 25 35; do ffmpeg -v error -ss $t -i $V -frames:v 1 -y f_$t.png; done
ffmpeg -v error -i f_5.png -i f_15.png -i f_25.png -i f_35.png \
  -filter_complex "[0][1]hstack[a];[2][3]hstack[b];[a][b]vstack,scale=1250:-1" -y grid.png
```

Sample **at least one frame per beat**, plus deliberately awkward moments:

- **mid-animation**, not just the final state
- **at a sinusoid's zero crossing** - arrows and dashed guides collapse there,
  and several bugs only appear at that instant
- **during a fade or transform** - overlaps often occur only in transition
- **the first and last frame** of the scene

### Composition checklist per sampled frame

Read the frame as a viewer would, then check:

**Overlap and collision**
- [ ] No text touching other text
- [ ] No text struck through by an axis, gridline, arrow or curve
- [ ] No label sitting on the object it labels, or on a neighbouring one
- [ ] Nothing hidden behind a filled shape (z-order)

**Frame and margins**
- [ ] Nothing clipped at any edge
- [ ] Title clear of the top content; takeaway clear of the bottom content
- [ ] Wide equations clear of side panels

**Alignment and grid**
- [ ] Off-centre captions sit on their column centre, not a hand-picked x
- [ ] Elements that belong together share a centre (a maths block and its
      caption; an icon and its label)
- [ ] Anything meant to be centred is *actually* at x = 0, not merely centred
      on whichever sibling happens to be widest

**Consistency**
- [ ] Captions in the same row are the same size (`fit_columns`)
- [ ] Type roles correct: title 36, takeaway 32, caption 28, annotation 22
- [ ] Colour means the same thing as in every other scene (E blue, B pink, ...)
- [ ] Prose is sans; only mathematics is serif

**Balance**
- [ ] No large dead region while everything crowds one side
- [ ] The eye lands on the thing the narration is talking about
- [ ] Nothing on screen that the narration never mentions

**Does it show the idea?**
- [ ] The animation is the evidence for the claim, not a decoration beside it
- [ ] Every prop earns its place
- [ ] A viewer who muted the audio would still get the point

## 3. Physics verification

Every quantitative claim gets checked numerically *before* it ships. See
`physics.md`. Never assert a formula from memory.

```bash
uv run python -c "import numpy as np; from shared import optics; ..."
```

## 4. Text and language

- [ ] Title is a Title Case question; takeaway is sentence case
- [ ] No dashes anywhere on screen
- [ ] No terminal period on single-line text
- [ ] Correct English, including in lines dictated by the user
- [ ] Wording matches house preferences ("project" not "mix", "depolarization"
      not "drift")

## 5. Timing

- [ ] Scene duration within ~1 s of its `SCRIPT.md` target
- [ ] Motion rates look natural - a wave should not crawl. If a pacing change
      stretched a `run_time`, confirm the *rate* is still right, not just the
      duration
- [ ] No hold so long the picture is dead, none so short the text cannot be read

## 6. Series level

- [ ] `uv run pytest -q` green
- [ ] `make series` succeeds and the total matches the script
- [ ] `SCRIPT.md` and `VISUAL-PLAN.md` describe what the scenes now actually do
- [ ] A callback in a later scene matches what the earlier scene really showed
      (the recap montage once replayed a beat that had been cut)

## Reporting

State what was checked and what was found, including what was fine. If
something is still wrong and you are not fixing it, say so plainly rather than
letting it pass silently.
