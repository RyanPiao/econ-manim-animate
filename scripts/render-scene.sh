#!/usr/bin/env bash
# Render a Manim scene with common defaults
# Usage: render-scene.sh <file.py> <SceneName> [quality]
# Quality: l (480p), m (720p), h (1080p), k (4K)

set -euo pipefail

FILE="${1:?Usage: render-scene.sh <file.py> <SceneName> [quality]}"
SCENE="${2:?Usage: render-scene.sh <file.py> <SceneName> [quality]}"
QUALITY="${3:-m}"

manim render -q"${QUALITY}" --background_color WHITE "${FILE}" "${SCENE}"
