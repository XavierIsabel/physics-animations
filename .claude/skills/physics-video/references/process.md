# Process

## Pacing

Narration length sets scene length, never the reverse.

1. Write the narration in `SCRIPT.md` first.
2. Count words per scene; at **135 wpm** that is the spoken duration.
3. Target = spoken duration **+ ~10% air**. A line must never still be being
   spoken when the picture has moved on.
4. Adjust the scene, render, measure, correct. Two passes is normal.

```bash
ffprobe -v error -show_entries format=duration -of csv=p=0 media/videos/<d>/480p15/<C>.mp4
```

**Uniform scaling does not work.** Scenes that are mostly holds and scenes that
are almost pure motion respond completely differently: a single factor
overshot the recap scenes by 15 s while barely moving the phase and amplitude
scenes. Set motion and hold factors **per scene**, from each scene's own budget
of `self.wait()` and `run_time` totals.

When a scene has almost no holds to stretch, do **not** simply slow the motion:

- give it a genuine extra beat (an emphasis, a closing hold), and
- if you must lengthen a motion, scale its target with its duration so the
  *rate* is unchanged (see `gotchas.md`).

## Documents stay in sync

Changing a scene means changing `SCRIPT.md` and `VISUAL-PLAN.md` in the same
commit. Keep in `VISUAL-PLAN.md`:

- what each scene shows and its status
- the house style summary
- **a record of what was wrong and why** - the physics-audit findings and the
  legibility fixes. This is the most valuable part of the file: it stops the
  same mistake being reintroduced, and it explains non-obvious choices (why
  axis labels sit on the negative ends, why the drift model changed).

## Commits

One logical change per commit. The message says **what was wrong and why the
fix is right**, not just what changed - these messages have already served as
the record of several subtle bugs. Mention when a user instruction revealed a
deeper problem than the instruction itself.

## Rendering

```bash
make render SCENE=projects/<p>/<f>.py CLASS=<C>   # single scene, -ql
make series                                       # all scenes + stitch
make series Q=h                                   # 1080p
uv run pytest -q                                  # shared/ maths
```

`media/` is gitignored. Adding a scene means editing **three** places: the
scene file, `Makefile` (`pol-all`), and `scripts/build_series.sh` (`SCENES`,
which fixes play order).

Inserting a scene mid-series: use a suffixed name (`s1b_definition.py`) rather
than renumbering. Scenes are cross-referenced by number in both docs, the
Makefile and the build script, and shifting ten files to insert one is churn
for no gain.

## Definition of done

Not "it renders". A scene is done when:

1. `MANIM_AUDIT=1` reports nothing
2. sampled frames pass the composition checklist in `verify.md`
3. every physics claim on screen has been checked numerically
4. duration is within ~1 s of its script target
5. `SCRIPT.md` and `VISUAL-PLAN.md` match what it now shows
6. `uv run pytest -q` is green
