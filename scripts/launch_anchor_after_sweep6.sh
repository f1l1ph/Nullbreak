#!/usr/bin/env bash
# Gate: launch T1-07 sphere-plate PEC anchor only after sweep-006 completes.
# Serializes SCUFF containers (sweep-006 and the anchor each run one).
cd /home/filip/nullbreak || exit 1
LOG=data/t1_surrogate/sweep-006.log
ALOG=data/t1_surrogate/sphereplate-anchor.log
SWEEP_PID=$(cat data/t1_surrogate/sweep-006.pid 2>/dev/null)

while true; do
    if grep -q "SWEEP-006 COMPLETE" "$LOG" 2>/dev/null; then
        echo "[gate] sweep-006 complete at $(date -Is); launching --pec-anchor" >> "$ALOG"
        exec setsid .venv/bin/python scripts/run_t1_sphereplate.py --pec-anchor >> "$ALOG" 2>&1
    fi
    if [ -n "$SWEEP_PID" ] && ! kill -0 "$SWEEP_PID" 2>/dev/null; then
        echo "[gate] ABORT $(date -Is): sweep-006 pid $SWEEP_PID exited without COMPLETE marker; anchor NOT launched" >> "$ALOG"
        exit 1
    fi
    sleep 60
done
