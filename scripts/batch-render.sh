#!/usr/bin/env bash
# Batch render all scene files in a directory
# Usage: batch-render.sh [scenes_dir] [quality]
# Quality: l (480p), m (720p), h (1080p), k (4K)

set -euo pipefail

SCENES_DIR="${1:-.}"
QUALITY="${2:-m}"

for f in "${SCENES_DIR}"/scene_*.py; do
    [ -f "$f" ] || continue
    echo "=== Rendering: $f ==="
    # Extract class names from the file (lines matching "class XYZ(")
    grep -oP '(?<=^class )\w+' "$f" | while read -r scene_class; do
        echo "  -> ${scene_class}"
        manim render -q"${QUALITY}" --background_color WHITE "$f" "${scene_class}" || {
            echo "  !! FAILED: ${scene_class}"
        }
    done
done

echo "=== Batch render complete ==="
