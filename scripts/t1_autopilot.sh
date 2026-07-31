#!/usr/bin/env bash
# T1 autopilot (sprint mandate 2026-07-18: keep the geometry search
# running 24/7). STRICTLY idempotent stage-advancer:
#   - never kills or restarts a live runner (the 2026-07-12 dispatcher
#     lesson: an autopilot that doesn't know a runner is alive creates
#     duplicates — this one exits if ANY runner process exists);
#   - advances exactly one stage per invocation, detached;
#   - crash-loop guard: a stage that failed 3+ times stops being retried
#     until data/t1_surrogate/autopilot.clear is touched (human ack).
# Stage order: feasibility batch -> sweep-008 -> L1a CMA-ES ->
#              winner G8 verify -> multilayer batch -> idle.
# The CMA auto-launch is authorized by Filip's 2026-07-18 sprint mandate.
set -u
cd /home/filip/nullbreak
LOG_PREFIX="[autopilot $(date -u +%FT%TZ)]"
DATA=data/t1_surrogate

exec 9>"$DATA/autopilot.lock"
flock -n 9 || { echo "$LOG_PREFIX another autopilot instance holds the lock"; exit 0; }

say() { echo "$LOG_PREFIX $*"; }

# 0. never touch a live pipeline. ANCHORED pattern: match only an actual
# python interpreter running a runner script — an unanchored pgrep also
# matches monitor/sampler bash loops whose SCRIPT TEXT contains these
# names (2026-07-18 bug: a watcher deadlocked stage advancement).
if pgrep -f "^[^ ]*python[0-9.]* scripts/(run_feasibility_recommended|run_feasibility_batch|run_t1_sweep[0-9]*|t1_cmaes|run_multilayer_batch|run_neq_probe)" >/dev/null 2>&1; then
  say "runner alive — nothing to do"
  exit 0
fi
if docker ps -q 2>/dev/null | grep -q .; then
  say "a container is running without a tracked runner — NOT intervening; investigate manually"
  exit 0
fi

fail_count() { grep -c "$1" "$2" 2>/dev/null || echo 0; }
blocked() {  # blocked <marker> <log> — 3+ failures and no human ack
  local n; n=$(fail_count "$1" "$2")
  [ "$n" -ge 3 ] && [ ! -f "$DATA/autopilot.clear" ]
}
launch() {  # launch <tag> <cmd...>
  local tag=$1; shift
  say "advancing: $tag"
  setsid nohup "$@" >> "$DATA/autopilot-launch.log" 2>&1 &
  sleep 3
  say "$tag dispatched"
}

DEC=$DATA/feasibility-decision.json
BATCH_LOG=$DATA/feasibility-batch.log

# 1. feasibility batch not finished
if [ ! -f "$DEC" ] && ! grep -q "FEASIBILITY BATCH (RECOMMENDED) COMPLETE" "$BATCH_LOG" 2>/dev/null; then
  if blocked "ROW FAILED" "$BATCH_LOG"; then
    say "ALERT: batch has 3+ failed rows — needs a human; touch $DATA/autopilot.clear to re-arm"
    exit 1
  fi
  launch "feasibility batch (resume)" .venv/bin/python scripts/run_feasibility_recommended.py
  exit 0
fi

# 2. sweep-008 (the v3.1 gate) after the decision exists
if [ -f "$DEC" ] && ! grep -q "SWEEP-008 COMPLETE" "$DATA/sweep-008.log" 2>/dev/null; then
  if blocked "BUG" "$DATA/sweep-008.log"; then
    say "ALERT: sweep-008 repeated failures — needs a human"
    exit 1
  fi
  launch "sweep-008" bash scripts/launch_sweep8.sh
  exit 0
fi

# 3. L1a CMA-ES when the decision says so (sprint mandate: auto)
FLAG=$(python3 -c "import json;print(json.load(open('$DEC'))['flag'])" 2>/dev/null || echo NONE)
CMA=data/t1_cmaes/run-001
if [ "$FLAG" = "LAUNCH_L1a" ] && [ ! -f "$CMA/summary.json" ]; then
  mkdir -p "$CMA"
  launch "L1a CMA-ES (resume-safe)" .venv/bin/python scripts/t1_cmaes.py --go --out "$CMA" --seed 1
  exit 0
fi

# 4. winner G8 verify -- gated on champion stability (T1-23, 2026-07-31).
# summary.json can exist from CMA-ES's own internal es.stop() convergence
# exit, not just max_evals exhaustion (run_search's loop condition is
# `not es.stop() and len(records) < max_evals`) -- so its mere presence
# does not mean the champion has actually stopped improving. Without this
# gate an early-stopped run could auto-dispatch verify-winner (a
# multi-hour Docker spend) on a premature champion that a few more evals
# would have superseded. check-champion-stable.py exit 0=stable (safe to
# verify), 1=still improving, 2=no data -- both non-zero cases hold.
if [ -f "$CMA/summary.json" ] && [ ! -f "$CMA/winner_g8.json" ]; then
  if .venv/bin/python scripts/check-champion-stable.py --dir "$CMA"; then
    launch "winner G8 verify" .venv/bin/python scripts/t1_cmaes.py --go --verify-winner --out "$CMA"
  else
    say "champion not stable yet (or no data) -- holding winner G8 verify"
  fi
  exit 0
fi

# 5. multilayer batch (sprint track 1)
if ! grep -q "MULTILAYER BATCH COMPLETE" "$DATA/multilayer-batch.log" 2>/dev/null; then
  if blocked "ROW FAILED" "$DATA/multilayer-batch.log"; then
    say "ALERT: multilayer batch repeated failures — needs a human"
    exit 1
  fi
  launch "multilayer batch" bash -c ".venv/bin/python scripts/run_multilayer_batch.py --go >> $DATA/multilayer-batch.log 2>&1"
  exit 0
fi

say "idle: all queued stages complete — waiting for new queue entries"
exit 0
