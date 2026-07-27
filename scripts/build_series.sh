#!/usr/bin/env bash
# Stitch the polarization scenes (in order) into one media/polarization.mp4.
# Assumes the scenes have already been rendered at quality $Q (see `make pol-all`).
# Usage: scripts/build_series.sh [quality-subdir]   (default 480p15)
set -euo pipefail

cd "$(git rev-parse --show-toplevel)"

QDIR="${1:-480p15}"

# scene dir : Scene class, in play order
SCENES=(
  "s1_wave:S1Wave"
  "s1b_definition:S1bDefinition"
  "s2_why_electric:S2WhyElectric"
  "s3_phasors:S3Phasors"
  "s4_energy:S4Energy"
  "s5_drift:S5Drift"
  "s6_phase:S6Phase"
  "s7_amplitude:S7Amplitude"
  "s8_poincare:S8Poincare"
  "s9_faces:S9Faces"
  "s10_unified:S10Unified"
  "s11_conclusion:S11Conclusion"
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
