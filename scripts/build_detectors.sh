#!/usr/bin/env bash
# Stitch Episode III.1 (projects/05_detectors) scenes, in play order, into media/detectors.mp4.
# Assumes the scenes have already been rendered at quality $Q (see `make det-all`).
# Usage: scripts/build_detectors.sh [quality-subdir]   (default 480p15)
set -euo pipefail

cd "$(git rev-parse --show-toplevel)"

QDIR="${1:-480p15}"

# Episode III.1 was written before it was built, so its scene numbers ARE play
# order. They still must never be renumbered: they are cross-referenced from
# SCRIPT.md, VISUAL-PLAN.md, the Makefile and here.
SCENES=(
  "s1_lumps:S1Lumps"
  "s2_electron:S2Electron"
  "s3_options:S3Options"
  "s4_multiply:S4Multiply"
  "s5_cost:S5Cost"
  "s6_accumulate:S6Accumulate"
  "s7_dark:S7Dark"
  "s8_photodiode:S8Photodiode"
  "s9_floor:S9Floor"
  "s10_winning:S10Winning"
  "s11_gain:S11Gain"
  "s12_etendue:S12Etendue"
  "s13_budget:S13Budget"
  "s14_recap:S14Recap"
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

out="media/detectors.mp4"
ffmpeg -y -f concat -safe 0 -i "$list" \
  -c:v libx264 -pix_fmt yuv420p -crf 18 "$out" >/dev/null 2>&1
rm -f "$list"
echo "wrote ${out} ($(du -h "$out" | cut -f1))"
