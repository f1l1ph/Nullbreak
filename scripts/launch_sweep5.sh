#!/usr/bin/env bash
set -euo pipefail
cd /home/filip/nullbreak
export PYTHONUNBUFFERED=1
exec .venv/bin/python scripts/run_t1_sweep5.py >> data/t1_surrogate/sweep-005.log 2>&1