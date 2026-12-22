# What can light tell you about matter?

![A light wave builds up from single quanta, then splits into its electric and magnetic fields](docs/media/light-wave.gif)

Reading Matter with Light is a series of animated explainers about light and what it reveals about matter.
Each episode starts from a physical question and builds the answer one step at a time.
Polarization, how matter changes it, and how a detector turns light into a number.

Built with [Manim Community](https://www.manim.community/), the open-source version of the animation library made by 3Blue1Brown.

## A look inside

| | |
|---|---|
| ![The Poincaré sphere with a polarization state moving on it](docs/media/poincare-sphere.gif) | ![Light reflecting off glass at Brewster's angle](docs/media/brewster-angle.gif) |
| **The Poincaré sphere.** Every polarization state is one point. Depolarized light sinks toward the centre. | **Brewster's angle.** At one angle the reflected light carries only one polarization. The scene shows why. |
| ![Two ellipses that look identical but rotate in opposite directions](docs/media/ellipse.png) | ![Photon counts from a source, with a histogram whose spread is the square root of the mean](docs/media/shot-noise.png) |
| **The polarization ellipse.** Size, tilt and shape are visible. The sense of rotation is not, and that forces a fourth measurement. | **Shot noise.** Photons arrive at random. The count scatters by √N, whatever the detector. |

## Who it is for

Students and engineers who have met waves and some linear algebra.
No optics course is needed.
The series aims at understanding, so equations appear late, once the idea is already clear.

## The episodes

The series follows one chain.
Light is prepared, it meets matter, it is collected, and it becomes a number.

| Episode | Question | Folder | Status |
|---|---|---|---|
| I.1 The State | What can we know about light? | `projects/02_polarization` | Done, 12 scenes, 9 min 32 s |
| I.2 Coherence | When does a wave remember itself? | `projects/03_coherence` | 2 scenes built, the rest planned |
| II.1 The Mechanism | What does matter actually do to light? | `projects/04_matter` | Done, 14 scenes, 13 min 46 s |
| II.2 Handedness | When does matter tell left from right? | none yet | Planned |
| III.1 Counting Photons | How little light can you see? | `projects/05_detectors` | Done, 14 scenes, 13 min 59 s |

Folder numbers follow the order the episodes were built, not the order they play.
The full plan is in [SERIES-PLAN.md](SERIES-PLAN.md).
Each finished episode has a `SCRIPT.md` with the narration and a `VISUAL-PLAN.md` with the design of every scene.
The repo holds the animations only. There is no recorded voiceover.

`projects/01_intro_vectors` is a small example scene that shows how a project uses the shared library.

## Render one scene

You need Python 3.13, [uv](https://docs.astral.sh/uv/), `ffmpeg` and a LaTeX install (for the equations).

```bash
uv sync
uv run manim render projects/02_polarization/s8_poincare.py S8Poincare -ql
```

The video lands in `media/videos/`.
Use `-qh` for 1080p.
To render a whole episode and join its scenes into one file, run `make series`, `make matter` or `make detectors`.

## How the shared theme works

Every scene imports from the `shared` package, so all episodes look the same.

- `shared/theme.py` holds the colours, font sizes and layout constants. Change a value there and every scene follows on the next render.
- `shared/scenes.py` has the base scene classes, with the background, titles and captions already set.
- `shared/mobjects.py` and `shared/em.py` hold reusable drawings, such as the travelling wave, the Poincaré sphere and the two-beam fringes.
- `shared/optics.py` and `shared/detect.py` hold the physics. `shared/compose.py` checks each layout for overlaps.

The physics layer has unit tests.

```bash
uv run pytest -q
```

## Background notes

[understanding-light-detectors.md](understanding-light-detectors.md) is a long written explainer on light detectors.
Episode III.1 was built from it.

## How it was made

Made in 2026 with AI coding agents (Claude Code).

## License

The code is under the MIT license. See [LICENSE](LICENSE).
