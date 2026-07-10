#!/usr/bin/env bash
# T2 metric search (ADR-001 / blueprint 30): CMA-ES over Alcubierre-family
# shape params at fixed transport spec, evaluated by Warp Factory in Docker.
#
# Usage: scripts/run_t2_search.sh <run-name> [max_evals] [seed]
# Output: data/t2_search/<run-name>/{evals.jsonl,summary.json}
# Cost: ~15 s/eval on the reference grid (Ns=25) -> 40 evals ~ 10 min.

set -euo pipefail
cd "$(dirname "$0")/.."

RUN_NAME="${1:?usage: run_t2_search.sh <run-name> [max_evals] [seed]}"
MAX_EVALS="${2:-40}"
SEED="${3:-1}"

exec .venv/bin/python -m ignition.search \
  --max-evals "$MAX_EVALS" \
  --seed "$SEED" \
  --out "data/t2_search/$RUN_NAME"
