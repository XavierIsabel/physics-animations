# Convenience targets for rendering animations.
# Usage:
#   make render SCENE=projects/01_intro_vectors/scene.py CLASS=IntroVectors
#   make render SCENE=... CLASS=... Q=h            # high quality
#   make gif    SCENE=... CLASS=...
#   make preview SCENE=... CLASS=...               # render + open
#   make sync                                      # install/update deps

Q ?= l

.PHONY: render preview gif sync clean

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
