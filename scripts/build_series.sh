#!/usr/bin/env bash
# Stitch the 10 polarization scenes (in order) into one media/polarization.mp4.
# Assumes the scenes have already been rendered at quality $Q (see `make pol-all`).
# Usage: scripts/build_series.sh [quality-subdir]   (default 480p15)
set -euo pipefail

cd "$(git rev-parse --show-toplevel)"

QDIR="${1:-480p15}"

# scene dir : Scene class, in play order
SCENES=(
  "s1_wave:S1Wave"
  "s2_transverse:S2Transverse"
  "s3_coherence:S3Coherence"
  "s4_phase:S4Phase"
  "s5_amplitude:S5Amplitude"
  "s6_depol:S6Depolarization"
  "s7_poincare:S7Poincare"
  "s8_faces:S8Faces"
  "s9_unified:S9Unified"
  "s10_frontier:S10Frontier"
)

list="$(mktemp)"
for entry in "${SCENES[@]}"; do
  dir="${entry%%:*}"
  cls="${entry##*:}"
  mp4="media/videos/${dir}/${QDIR}/${cls}.mp4"
  if [ ! -f "$mp4" ]; then
    echo "missing: $mp4 (render all scenes at this quality first)" >&2
    exit 1
  fi
  echo "file '$(pwd)/${mp4}'" >> "$list"
done

out="media/polarization.mp4"
# Re-encode (not -c copy): manim clips can differ subtly per scene; re-encoding
# guarantees a clean concatenation.
ffmpeg -y -f concat -safe 0 -i "$list" \
  -c:v libx264 -pix_fmt yuv420p -crf 18 "$out" >/dev/null 2>&1
rm -f "$list"
echo "wrote ${out} ($(du -h "$out" | cut -f1))"
