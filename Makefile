# Convenience targets for rendering animations.
# Usage:
#   make render SCENE=projects/01_intro_vectors/scene.py CLASS=IntroVectors
#   make render SCENE=... CLASS=... Q=h            # high quality
#   make gif    SCENE=... CLASS=...
#   make preview SCENE=... CLASS=...               # render + open
#   make sync                                      # install/update deps
#   make series                                    # render all 10 + stitch to one mp4
#   make series Q=h                                # ...at 1080p

Q ?= l

# Manim's output resolution subdir per quality flag.
QDIR_l = 480p15
QDIR_m = 720p30
QDIR_h = 1080p60
QDIR_k = 2160p60

.PHONY: render preview gif sync clean test pol-all series

sync:
	uv sync

render:
	uv run manim render $(SCENE) $(CLASS) -q$(Q)

preview:
	uv run manim render $(SCENE) $(CLASS) -q$(Q) -p

gif:
	uv run manim render $(SCENE) $(CLASS) -q$(Q) --format=gif

clean:
	rm -rf media

test:
	uv run pytest -q

# Episode 1. Episode 4 (coherence) lives in projects/03_coherence and is not
# wired into `series` yet -- it is only two scenes so far.
# Render every Episode 1 scene at quality Q (default from top of Makefile).
# Listed in PLAY order, which is not numerical order: scenes are numbered by
# when they were built and are never renumbered, because they are
# cross-referenced by number in SCRIPT.md, VISUAL-PLAN.md and here.
pol-all:
	uv run manim render projects/02_polarization/s1_wave.py S1Wave -q$(Q)
	uv run manim render projects/02_polarization/s1b_definition.py S1bDefinition -q$(Q)
	uv run manim render projects/02_polarization/s2_why_electric.py S2WhyElectric -q$(Q)
	uv run manim render projects/02_polarization/s3_phasors.py S3Phasors -q$(Q)
	uv run manim render projects/02_polarization/s6_phase.py S6Phase -q$(Q)
	uv run manim render projects/02_polarization/s7_amplitude.py S7Amplitude -q$(Q)
	uv run manim render projects/02_polarization/s7b_ellipse.py S7bEllipse -q$(Q)
	uv run manim render projects/02_polarization/s4_energy.py S4Energy -q$(Q)
	uv run manim render projects/02_polarization/s4b_stokes.py S4bStokes -q$(Q)
	uv run manim render projects/02_polarization/s5_drift.py S5Drift -q$(Q)
	uv run manim render projects/02_polarization/s8_poincare.py S8Poincare -q$(Q)
	uv run manim render projects/02_polarization/s11_conclusion.py S11Conclusion -q$(Q)

# Render every scene at quality Q and stitch them into media/polarization.mp4.
series: pol-all
	scripts/build_series.sh $(QDIR_$(Q))
