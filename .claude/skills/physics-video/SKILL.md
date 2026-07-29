---
name: physics-video
description: Use when building or revising a Manim explainer video about a physics topic in this repo - planning a scene series, writing or reworking scenes, fixing layout and typography, checking the physics, or pacing the finished video. Encodes this project's house style, workflow and known traps.
---

# Physics explainer videos

How videos get made in this repo. Read this before touching a scene file; the
conventions here are settled and re-deriving them wastes a session.

## Where the plan lives

`SERIES-PLAN.md` at the repo root holds the plan, the per-episode question
chains and what is built vs still to build. Read it before starting any new
episode, and read it rather than trusting a summary of it, including this one.

It is organised into **strands**, not episodes. Each strand owns one link in
the chain every optical measurement follows: light is prepared (I) → it meets
matter (II) → it is collected (III) → it becomes a claim (IV). Episodes are
numbered inside their strand (I·1, I·2, II·1, ...), so "episode 3" is not a
thing anyone should say. Directory numbers are creation order and nothing else,
and are never renumbered; play order is a property of the strand.

## The three documents

A series has three artefacts, and they must stay in sync:

| File | Holds | Changes when |
|---|---|---|
| `SCRIPT.md` | Scene list, on-screen description, word-for-word narration, target durations | The story or the wording changes |
| `VISUAL-PLAN.md` | What each scene *shows*, status, house style, physics-audit findings | The visuals change |
| `sN_*.py` | The scene itself | Always |

If you change a scene, update the other two in the same commit. A script that
describes a scene that no longer exists is worse than no script.

## Non-negotiables

**Build bottom-up from a physical question, never top-down from a formalism.**
The test for a scene's question:

> Would a researcher ask this while trying to understand *the world*, or only
> while trying to organize *the mathematics*?

"What is the most general linear map on a 2-vector?" fails - it is about the
formalism. "If matter only makes charges wiggle, why does the polarization
change at all?" passes - it is about the world. This distinction was the single
most useful correction in building the first episode, and it is easy to drift
back: a textbook table of contents is always the tempting outline.

**Each construct should be forced by an obstruction.** Episode 1's spine is
`can't watch E(t)` -> `can only measure averaged energy` -> `orthogonal
components have NO cross term` -> `so you must project` -> `what survives is a
correlation` -> `J, Stokes, the sphere`. Nothing is introduced; everything is
cornered into existence. Look for the impossibility result that does the work.

**Formalism arrives last, as bookkeeping for something already understood.**
The coherence matrix appears only after the measurement problem is understood.
Do the same with Jones/Mueller matrices and with tensors.

**Avoid worn hooks.** Polarized sunglasses are a one-sentence corollary of
Brewster, not a framing device.

**Show the idea, do not caption it.** The recurring failure in this repo is a
scene that states a fact in text next to a picture that does not demonstrate
it. If a line of narration asserts something, the animation should be the
evidence. Equation dumps and bulleted text lists are rework waiting to happen.

**Props must earn their place.** A detector panel, a rotating polarizer widget,
a geometric tiling - all were built here and all were cut, because they added
apparatus without adding an idea, or competed with the algebra they were meant
to support. Before adding a prop, ask what the viewer understands *because* of
it. If the answer is "it looks like physics", cut it.

**Less on-screen text than you think.** See `references/style.md` for the
budget. When in doubt, cut a caption and let the picture carry it.

**The physics must be right, and honestly labelled.** Real errors have shipped
here. See `references/physics.md` - it is a checklist, not a reading.

## Workflow

1. **Agree the story first.** Scene list with a one-line purpose each. The
   titles are questions; each scene answers the one it opens with.
2. **Write `SCRIPT.md`**: on-screen description plus word-for-word narration
   per scene. Narration length sets scene length, not the other way round.
3. **Build one scene at a time.** Render at `-ql`, extract frames, *look at
   them*. Never claim a scene works without having viewed a frame.
4. **Verify any physics claim numerically** before it goes on screen
   (`uv run python -c ...`). Cheap, and it has caught shipped errors.
5. **Run the verification gate on the scene** - `references/verify.md`. This
   is mandatory, not optional, and it is where composition gets checked.
6. **Pace last**, from the word counts. See `references/process.md`.
7. **`make series`**, then run the series-level checks in `verify.md`.

### Verification is a gate, not a formality

**A scene is not done when it renders. It is done when it has been verified.**
Every layout bug in this repo rendered perfectly. Run the full checklist in
`references/verify.md`; the short version is:

```bash
# 1. automated composition audit - zero output is the pass condition
MANIM_AUDIT=1 uv run manim render projects/<p>/<f>.py <C> -ql 2>&1 | grep '\[audit\]'
```

`shared/compose.py` inspects everything on screen at every hold and reports
off-frame elements, text overlaps and text that had to be shrunk to fit. Then
sample frames and check composition by eye against the checklist: overlap,
margins, alignment to the column grid, consistent sizes, balance, and whether
the animation actually *shows* the idea.

### Inspecting a render

Rendering is not verification; looking is.

```bash
uv run manim render projects/<proj>/<file>.py <Class> -ql
ffmpeg -v error -ss 12 -i media/videos/<file>/480p15/<Class>.mp4 -frames:v 1 f.png
# tile several frames into one image to save round-trips:
ffmpeg -v error -i a.png -i b.png -i c.png -i d.png \
  -filter_complex "[0][1]hstack[x];[2][3]hstack[y];[x][y]vstack,scale=1250:-1" -y grid.png
```

Sample frames *mid-animation*, not just the last one: several bugs here only
appeared at a sinusoid's zero crossing or during a fade.

## References

- `references/verify.md` - **the verification gate.** Composition checklist
  and the automated auditor. Run it on every scene.
- `references/style.md` - typography, layout, text budget, wording. Read
  before writing any on-screen text.
- `references/gotchas.md` - Manim traps that have each cost a debugging cycle
  in this repo. Read before writing scene code.
- `references/physics.md` - rigor checklist and the errors already found.
- `references/process.md` - pacing method, commit and doc conventions.

## Working with this user

- They review frame by frame and will catch a 0.5-unit misalignment. Check
  alignment yourself first.
- They want the reasoning, not just the change: say *why* something was wrong,
  especially when their instruction revealed a deeper bug.
- They ask "should we be more honest?" - audit properly when they do, verify
  numerically, and report what was fine as well as what was not.
- Corrections are specific and terse ("remove caption 3 and bottom"). Apply
  exactly what was asked; if a dictated line has a grammar error, fix it and
  say so.
- Do not narrow scope silently. If part of a request is blocked, do the rest
  and say what was left.
