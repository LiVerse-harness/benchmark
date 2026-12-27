#!/usr/bin/env bash
# Terminal-Bench 4.1.0 S1: smallest real LiVerse job, 1 task x 1 trial.
# Fail-closed: refuses without pinned install + CLI + vault key.
# Record exact inference/sandbox quote (QUOTES.md) before firing.
set -euo pipefail
: "${LIVERSE_INSTALL_CMD:?pinned install cmd required (install/install.sh)}"
: "${LIVERSE_CLI_CMD:?LiVerse CLI template {task} {workspace} {model} required}"
: "${LIVERSE_PROVIDER_KEY:?vault provider key required, never committed}"
MODEL="${LIVERSE_BENCH_MODEL:-claude-sonnet}"
harbor run -d terminal-bench/terminal-bench@4.1.0 \
  -e "${HARBOR_ENV:-modal}" \
  -a liverse_bench.harbor_agent:LiVerseAgent \
  -m "${MODEL}" -k 1 -n 1 \
  --ae LIVERSE_INSTALL_CMD --ae LIVERSE_CLI_CMD --ae LIVERSE_PROVIDER_KEY \
  --upload
# Inspect first (harbor view jobs); publish with: harbor upload jobs/<name> --public
