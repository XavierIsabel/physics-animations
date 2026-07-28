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

.PHONY: render preview gif sync clean test pol-all series mat-all matter det-all detectors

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

# Episode 2 (projects/04_matter). Scenes are numbered in play order here, since
# the episode was built after its script rather than incrementally.
mat-all:
	uv run manim render projects/04_matter/s1_slow.py S1Slow -q$(Q)
	uv run manim render projects/04_matter/s2_reflection.py S2Reflection -q$(Q)
	uv run manim render projects/04_matter/s3_anisotropy.py S3Anisotropy -q$(Q)
	uv run manim render projects/04_matter/s4_null.py S4Null -q$(Q)
	uv run manim render projects/04_matter/s5_sky.py S5Sky -q$(Q)
	uv run manim render projects/04_matter/s6_prefers.py S6Prefers -q$(Q)
	uv run manim render projects/04_matter/s7_brewster.py S7Brewster -q$(Q)
	uv run manim render projects/04_matter/s8_waveplate.py S8Waveplate -q$(Q)
	uv run manim render projects/04_matter/s9_polarizer.py S9Polarizer -q$(Q)
	uv run manim render projects/04_matter/s10_milk.py S10Milk -q$(Q)
	uv run manim render projects/04_matter/s11_damaged.py S11Damaged -q$(Q)
	uv run manim render projects/04_matter/s12_jones.py S12Jones -q$(Q)
	uv run manim render projects/04_matter/s13_mueller.py S13Mueller -q$(Q)
	uv run manim render projects/04_matter/s14_recap.py S14Recap -q$(Q)

# Render every Episode 2 scene at quality Q and stitch to media/matter.mp4.
matter: mat-all
	scripts/build_matter.sh $(QDIR_$(Q))

# Render every scene at quality Q and stitch them into media/polarization.mp4.
series: pol-all
	scripts/build_series.sh $(QDIR_$(Q))

# Episode III.1, "Counting Photons" (projects/05_detectors). Scene numbers are
# play order here: the episode was written before it was built. They still must
# never be renumbered -- they are cross-referenced from SCRIPT.md,
# VISUAL-PLAN.md, scripts/build_detectors.sh and here.
det-all:
	uv run manim render projects/05_detectors/s1_lumps.py S1Lumps -q$(Q)
	uv run manim render projects/05_detectors/s2_electron.py S2Electron -q$(Q)
	uv run manim render projects/05_detectors/s3_options.py S3Options -q$(Q)
	uv run manim render projects/05_detectors/s4_multiply.py S4Multiply -q$(Q)
	uv run manim render projects/05_detectors/s5_cost.py S5Cost -q$(Q)
	uv run manim render projects/05_detectors/s6_accumulate.py S6Accumulate -q$(Q)
	uv run manim render projects/05_detectors/s7_dark.py S7Dark -q$(Q)
	uv run manim render projects/05_detectors/s8_photodiode.py S8Photodiode -q$(Q)
	uv run manim render projects/05_detectors/s9_floor.py S9Floor -q$(Q)
	uv run manim render projects/05_detectors/s10_winning.py S10Winning -q$(Q)
	uv run manim render projects/05_detectors/s11_gain.py S11Gain -q$(Q)
	uv run manim render projects/05_detectors/s12_etendue.py S12Etendue -q$(Q)
	uv run manim render projects/05_detectors/s13_budget.py S13Budget -q$(Q)
	uv run manim render projects/05_detectors/s14_recap.py S14Recap -q$(Q)

# Render every Episode III.1 scene at quality Q and stitch to media/detectors.mp4.
detectors: det-all
	scripts/build_detectors.sh $(QDIR_$(Q))
