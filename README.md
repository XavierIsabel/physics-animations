# manimations

A single home for many [Manim](https://www.manim.community/) animation
projects, with a **shared** library of scenes, mobjects, and a common visual
theme so everything looks consistent.

## Layout

```
manimations/
├── shared/                  # importable package used by every project
│   ├── theme.py             # colors, fonts, layout constants (re-skin here)
│   ├── mobjects.py          # reusable custom mobjects (LabeledDot, Card, ...)
│   └── scenes.py            # base Scene classes (BaseScene, title helpers)
├── projects/
│   ├── 01_intro_vectors/    # one folder per animation
│   │   └── scene.py
│   ├── 02_polarization/     # "Reading Matter with Light" ep I.1
│   ├── 03_coherence/        # ep I.2 (two scenes so far)
│   ├── 04_matter/           # ep II.1
│   └── 05_detectors/        # ep III.1
├── media/                   # rendered output (gitignored)
├── manim.cfg                # repo-wide render defaults
├── Makefile                 # render/preview/gif shortcuts
└── pyproject.toml           # deps + makes `shared` importable
```

## Making a physics explainer video

Conventions, workflow and traps live in the `physics-video` skill at
`.claude/skills/physics-video/`. Start with `SKILL.md`, then:

- `references/verify.md` - the verification gate (composition checklist +
  the automated auditor). A scene is not done when it renders.
- `references/style.md` - typography, layout and text budget
- `references/gotchas.md` - Manim traps, each of which cost a debugging cycle
- `references/physics.md` - rigor checklist and errors already found
- `references/process.md` - pacing, docs and commit conventions

Composition audit for any 2-D scene (zero output means it passes):

```bash
MANIM_AUDIT=1 uv run manim render projects/<proj>/<file>.py <Class> -ql 2>&1 | grep '\[audit\]'
```

## Setup

```bash
uv sync            # creates .venv and installs manim + the shared package
```

Rendering also needs `ffmpeg` and a LaTeX toolchain (`latex`, `dvisvgm`) for
`Tex`/`MathTex` — both already present on this machine.

## Rendering

From the repo root:

```bash
# Fast preview (low quality), then open the result:
uv run manim render projects/01_intro_vectors/scene.py IntroVectors -pql

# Or via the Makefile:
make preview SCENE=projects/01_intro_vectors/scene.py CLASS=IntroVectors
make render  SCENE=projects/01_intro_vectors/scene.py CLASS=IntroVectors Q=h
make gif     SCENE=projects/01_intro_vectors/scene.py CLASS=IntroVectors
```

Quality flags: `-ql` (480p) · `-qm` (720p) · `-qh` (1080p) · `-qk` (4K).

## Starting a new animation

1. Make a folder: `projects/NN_my_topic/` and add `scene.py`.
2. Import the shared building blocks:

   ```python
   from shared.scenes import BaseScene
   from shared import theme
   from shared.mobjects import LabeledDot, Card

   class MyScene(BaseScene):        # dark background applied automatically
       def construct(self):
           self.title_card("My Topic", "a one-line subtitle")
           dot = LabeledDot("hello", color=theme.accent(1))
           self.play(*[...])
   ```

3. Render it. Because `shared` is installed into the venv, the import works
   no matter which directory you invoke `manim` from.

## Re-skinning everything at once

Change a value in `shared/theme.py` (e.g. `BG`, the accent ramp, or `FONT`)
and every project that uses the shared helpers updates on the next render.
