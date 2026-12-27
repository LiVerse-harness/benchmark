#!/usr/bin/env bash
# FrontierHarness Arena Lite 25x4 single-model row via Runta.
# Blocked until Runta workspace capacity opens (queued HIGH DEMAND 2026-12-27)
# and team size is corrected 1 -> 3 in onboarding. Fail-closed like S1.
set -euo pipefail
: "${LIVERSE_INSTALL_CMD:?pinned install cmd required (install/install.sh)}"
: "${LIVERSE_CLI_CMD:?LiVerse CLI template {task} {workspace} {model} required}"
: "${LIVERSE_PROVIDER_KEY:?vault provider key required, never committed}"
: "${RUNTA_WORKSPACE_READY:?set only when Runta capacity opens}"
MODEL="${LIVERSE_BENCH_MODEL:-claude-sonnet}"  # exactly ONE fixed Arena model
echo "Arena Lite row: agent=liverse model=${MODEL} dataset=frontierharness-arena-lite attempts=4"
echo "Run inside Runta evaluation; then submit public dashboard link via Arena issue/PR."
echo "Publish result win or lose in trajectory/ before submitting."
