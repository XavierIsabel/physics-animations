#!/usr/bin/env bash
# Stitch Episode 2 (projects/04_matter) scenes, in play order, into media/matter.mp4.
# Assumes the scenes have already been rendered at quality $Q (see `make mat-all`).
# Usage: scripts/build_matter.sh [quality-subdir]   (default 480p15)
set -euo pipefail

cd "$(git rev-parse --show-toplevel)"

QDIR="${1:-480p15}"

# Episode 2 was written before it was built, so unlike Episode 1 its scene
# numbers ARE play order. They still must never be renumbered: they are
# cross-referenced from SCRIPT.md, VISUAL-PLAN.md, the Makefile and here.
SCENES=(
  "s1_slow:S1Slow"
  "s2_reflection:S2Reflection"
  "s3_anisotropy:S3Anisotropy"
  "s4_null:S4Null"
  "s5_sky:S5Sky"
  "s6_prefers:S6Prefers"
  "s7_brewster:S7Brewster"
  "s8_waveplate:S8Waveplate"
  "s9_polarizer:S9Polarizer"
  "s10_milk:S10Milk"
  "s11_damaged:S11Damaged"
  "s12_jones:S12Jones"
  "s13_mueller:S13Mueller"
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

out="media/matter.mp4"
ffmpeg -y -f concat -safe 0 -i "$list" \
  -c:v libx264 -pix_fmt yuv420p -crf 18 "$out" >/dev/null 2>&1
rm -f "$list"
echo "wrote ${out} ($(du -h "$out" | cut -f1))"
