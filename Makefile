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

# Render every polarization scene at quality Q (default from top of Makefile).
pol-all:
	uv run manim render projects/02_polarization/s1_wave.py S1Wave -q$(Q)
	uv run manim render projects/02_polarization/s2_transverse.py S2Transverse -q$(Q)
	uv run manim render projects/02_polarization/s3_coherence.py S3Coherence -q$(Q)
	uv run manim render projects/02_polarization/s4_phase.py S4Phase -q$(Q)
	uv run manim render projects/02_polarization/s5_amplitude.py S5Amplitude -q$(Q)
	uv run manim render projects/02_polarization/s6_depol.py S6Depolarization -q$(Q)
	uv run manim render projects/02_polarization/s7_poincare.py S7Poincare -q$(Q)
	uv run manim render projects/02_polarization/s8_faces.py S8Faces -q$(Q)
	uv run manim render projects/02_polarization/s9_unified.py S9Unified -q$(Q)
	uv run manim render projects/02_polarization/s10_frontier.py S10Frontier -q$(Q)

# Render all 10 scenes at quality Q and stitch them into media/polarization.mp4.
series: pol-all
	scripts/build_series.sh $(QDIR_$(Q))
