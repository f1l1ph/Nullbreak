#!/usr/bin/env bash
# T1 iteration-5 dispatcher (T1-13): sequences the container hand-off
# after the feasibility batch decision lands.
#
#   1. Requires feasibility-decision.json (the batch's decide() output)
#      and a FREE container (no batch/sweep/CMA process alive).
#   2. Dispatches sweep-008 (the frozen v3.1 confirmation gate + the
#      champion's G8 ladder + the CMA verify-winner flat; ~3.1 h) and
#      waits for its literal "SWEEP-008 COMPLETE" marker.
#   3. If the decision is LAUNCH_L1a AND --with-cmaes was passed,
#      launches the L1a CMA-ES (60 evals, epr=2 search tier, ~2 days).
#      Without the flag it prints the launch command instead — the
#      2-day spend stays an explicit choice.
#
# Everything is resumable: re-running this script skips completed
# sweep-008 rows (run_id resume) and replays cached CMA evals.
set -euo pipefail
cd /home/filip/nullbreak

DEC=data/t1_surrogate/feasibility-decision.json
if [ ! -f "$DEC" ]; then
  echo "no feasibility decision yet — the batch is still running (or its"
  echo "wrapper died before decide(); check feasibility-batch.log)"
  exit 2
fi
FLAG=$(python3 -c "import json; print(json.load(open('$DEC'))['flag'])")
echo "feasibility decision: $FLAG"

if pgrep -f "run_feasibility_recommended|run_t1_sweep|t1_cmaes" >/dev/null 2>&1; then
  echo "container busy — a runner is still alive; re-run when it finishes"
  exit 2
fi

echo "== sweep-008 pre-flight (dry-run) =="
.venv/bin/python scripts/run_t1_sweep8.py --dry-run

echo "== dispatching sweep-008 =="
setsid nohup bash scripts/launch_sweep8.sh >/dev/null 2>&1 &
sleep 5
SW_PID=$(pgrep -f "python scripts/run_t1_sweep8" | head -1 || true)
if [ -z "$SW_PID" ]; then
  echo "sweep-008 failed to start — see data/t1_surrogate/sweep-008.log"
  exit 1
fi
echo "sweep-008 running (pid $SW_PID); waiting for SWEEP-008 COMPLETE"

until grep -q "SWEEP-008 COMPLETE" data/t1_surrogate/sweep-008.log 2>/dev/null; do
  if ! kill -0 "$SW_PID" 2>/dev/null; then
    echo "sweep-008 runner exited WITHOUT completing — inspect the log:"
    tail -5 data/t1_surrogate/sweep-008.log
    exit 1
  fi
  sleep 120
done
echo "SWEEP-008 COMPLETE"
tail -8 data/t1_surrogate/sweep-008.log

if [ "$FLAG" = "LAUNCH_L1a" ]; then
  if [ "${1:-}" = "--with-cmaes" ]; then
    echo "== launching L1a CMA-ES (seed 1, 60 evals, epr=2, ~2 days) =="
    mkdir -p data/t1_cmaes
    setsid nohup .venv/bin/python scripts/t1_cmaes.py --go \
      --out data/t1_cmaes/run-001 --seed 1 \
      >> data/t1_cmaes/run-001.log 2>&1 &
    sleep 5
    if ! pgrep -f "python scripts/t1_cmaes" >/dev/null; then
      echo "CMA-ES failed to start — see data/t1_cmaes/run-001.log"
      exit 1
    fi
    echo "CMA-ES running (it writes its own pidfile); monitor: tail -f data/t1_cmaes/run-001.log"
    echo "after it finishes: python scripts/t1_cmaes.py --go --verify-winner --out data/t1_cmaes/run-001"
  else
    echo "decision is LAUNCH_L1a — to start the ~2-day optimizer:"
    echo "  bash scripts/dispatch_iter5.sh --with-cmaes    (re-runs, skipping sweep-008)"
    echo "  or: python scripts/t1_cmaes.py --go --out data/t1_cmaes/run-001 --seed 1"
  fi
else
  echo "decision is $FLAG — no CMA launch; see the decision rule in"
  echo "data/t1_surrogate/feasibility-batch-prereg.json for next steps"
fi
