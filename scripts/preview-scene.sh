#!/usr/bin/env bash
# Quick low-quality preview of a Manim scene
# Usage: preview-scene.sh <file.py> <SceneName>

set -euo pipefail

FILE="${1:?Usage: preview-scene.sh <file.py> <SceneName>}"
SCENE="${2:?Usage: preview-scene.sh <file.py> <SceneName>}"

manim render -ql -p --background_color WHITE "${FILE}" "${SCENE}"
