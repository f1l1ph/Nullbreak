---
tags: [foundry, t1, surrogate, data, qc]
type: analysis
date: 2026-07-12
---

# T1 sweep-004: expansion grid + pre-registered extrapolation test (T1-01/02)

**Dataset:** `data/t1_surrogate/sweep-004.jsonl` — 11 rows, all `status: ok`:
1 new flat baseline (Au λ/d=0.25), 8 corrugated (h/d up to 1.6, λ/d down to
0.25, Au/Si/SiO₂ at 50 nm), 2 ny=16 mesh probes (G8). Committed with config
hashes, git SHA, protocol blocks, wall times. Scoring + gate report:
`data/t1_surrogate/sweep-004-scoring.json` (regenerate:
`python scripts/score_sweep004.py`).

## Purpose (the loop's key metric)
First measurement of the v2 η-ridge's EXTRAPOLATION error. v2's 2.2% LOO was
in-domain only (λ/d∈[0.5,4] × h/d∈[0.2,1]). Eight predictions were
pre-registered in `sweep-004-predictions.json` BEFORE any run, headline
η=9.41 at (Au, λ/d=0.5, h/d=1.6).

## QC gates
- **A1 status:** 11/11 ok — no BUG/QC_FLAG rows.
- **A2 ξ decay:** max xi_top_frac 6.5e-6 (tol 1e-3). Pass.
- **A3 mesh (G8): FAIL at the steep corner.** η(ny16)=14.231 vs
  η(ny8)=11.502 at (Au, 0.5, 1.6): **+23.7% ≥ 10% tol**. The flat ny16
  baseline moved only 0.51%, so the corrugated steep-slope solve
  (max slope πh/λ ≈ 10) is under-resolved at ny8 and the ny8 magnitude is
  biased LOW. Consequence: **all h/d=1.6 magnitudes carry ≳24% mesh
  uncertainty (direction: true enhancement is LARGER)**; h/d≤1.0 was
  ny16-validated in sweep-002 (0.04%); h/d=1.3 is unprobed — bracketed.
  Note: the in-sweep G8 gate silently skipped on the mid-sweep resume
  (its ny8/ny16 pairing is session-local), so the ny16 row logged `ok`;
  the recompute in `score_sweep004.py` exists for exactly this and caught it.
- **A4 physics band:** all η ∈ (0.5, 25) and > 1. Diagnostic: λ/d=0.25 rows
  EXCEED the PFA reference by 11.4%/14.1% (h/d=0.5/1.0) — beyond-PFA
  short-wavelength enhancement, continuing the 1–8% trend seen at λ/d≤1 in
  sweep-002/003 (PFA is only a bound in the long-wavelength regime; gate
  applies at λ/d≥2 only). Deep rows sit below PFA (0.49–0.98×).
- **A5 PEC honesty bound:** E/A < PEC(min local gap) every row; best row
  ratio 0.033 (30× headroom).

## Prediction scoring — v2 does NOT extrapolate to h/d=1.6
Per-row |η_pred−η_true|/η_true vs the ny8-protocol truth (n=8):

| row | η_pred | η_true | rel err |
|---|---|---|---|
| Au 0.25/0.5 | 1.449 | 1.351 | 7.3% |
| Au 0.25/1.0 | 3.091 | 2.634 | 17.4% |
| Au 0.5/1.3 | 4.693 | 4.681 | **0.25%** |
| Au 0.5/1.6 | 9.407 | 11.502 | 18.2% |
| Au 1.0/1.3 | 3.855 | 3.952 | **2.4%** |
| Au 1.0/1.6 | 7.313 | 8.964 | 18.4% |
| Si 0.5/1.6 | 6.379 | 12.445 | **48.7%** |
| SiO₂ 0.5/1.6 | 3.321 | 8.293 | **60.0%** |

**Median 17.8%, max 60.0%.** Split per pre-registration: in-domain-adjacent
(h/d 0.5–1.0, n=2, but at the never-measured λ/d=0.25): median 12.3%; deep
extrapolation (h/d≥1.3, n=6): median 18.3%. Structure: one step out in h/d
(1.3, Au) is excellent (0.25%/2.4%); the h/d=1.6 corner fails, progressively
worse for weaker conductors (Au ≈18%, Si 49%, SiO₂ 60% — all
UNDERpredictions), and vs the mesh-truer ny16 value the Au miss widens to
33.9%. v2 also inverts the material ranking at h/d=1.6 (predicted
Au>Si>SiO₂; measured Si>Au>SiO₂). **Verdict: v2 is trustworthy ~one grid
step beyond its box, not two, and its material coupling is wrong in the
deep-groove regime — h/d≥1.6 is a no-trust zone until v3.**

## New best measured (protocol-level)
`Au-50nm-lod0.5-hod1.6-w2`: **η = 11.50** (ny8 protocol; ny16 gives 14.23,
not yet converged — quote 11.5 as a floor), **E/A = −1.418e-5 J/m²**,
**u = −283.5 J/m³** (mean over the 50 nm nominal gap; min local gap 10 nm).
Previous best: η = 2.48 (sweep-002) → **4.6× improvement**. Vs the S2 target
row (real-Au flat @50 nm, −1.233e-6 J/m²): **11.5×** — internal
SCUFF-EM-only; independent validation still required before any S2 claim.
Bonus physics: Si's enhancement (12.45) EXCEEDS Au's (11.50) at the same
geometry — unexplained; needs a Si ny16 probe before it's called real.

## QI gate (F3)
Static Casimir configuration: a time-independent stress-energy has **no
Ford–Roman sampling-time violation** — QIs bound pulsed negative energy;
static boundary Casimir energy is the textbook QI-compliant case. Standing
foundry CI check (`check_qi_violation`) on the best row with the most
aggressive physical sampling (τ = d/c gap light-crossing, V = d³):
|E|·V·τ = 5.91e-36 J·s = **0.056 ħ → PASS**. Structurally, gate A5 already
implies this: E/A ≤ PEC(min gap) gives the scale-invariant
|E|·V·τ/ħ ≤ π²/720 ≈ 0.014 per gap-cube at ANY gap. No |E|×τ anomaly → no
F3 bug.

## Incidents (honest ledger)
1. **Sweep runner killed by our own automation (real, ~40 min lost).** At
   07:34 the dispatcher recycled the T1-01 session to hand over T1-02; the
   background runner died with its session and the attached `docker run`
   proxied the signal. The row-8 container finished its solve cleanly
   (exit 0) but the result was orphaned. Relaunched 07:57 under `setsid`
   (session-independent) and resumed by run_id. Lesson: background sweeps
   must never be children of a Claude session.
2. **One-container rule violated by a parallel session.** A second Claude
   session began T1-07 sphere–plate Docker work at ~07:31, overlapping row
   8's first attempt (2 SCUFF solves on 2 cores). T1-07 is queue-PENDING;
   rule restated in SHARED_MEMORY.
3. **Premature DONE:** the dispatcher marked T1-01 DONE with 4 rows still
   running (idle-detection can't see background jobs); T1-02 was gated
   manually on the log's `SWEEP-004 COMPLETE` marker instead. A partial
   scoring JSON generated at 6 rows was overwritten by the final run.
4. **Monitor self-match (mine):** my crash watchdog's `pgrep -f` pattern
   matched its own command line, so the runner-death alert never fired;
   an external wake caught it. Fixed with a `[r]`-bracket pattern.
5. **Exit-code gap (mine, fixed):** `score_sweep004.py` didn't propagate
   the A3 mesh failure into its exit code; fixed this session (now exit 1).

## Costs
11 solves, 3.10 h compute. ny8 corrugated 9–17 min (steeper = slower);
the ny16 steep probe alone 56.7 min; flat ny16 12.4 min. Cost gate passed
(first-3 corrugated mean 12.0 min < 25). Plus ~40 min incident overhead.

## Next (feeds T1-03/T1-05)
- v3 retrain must treat h/d=1.6 ny8 magnitudes as mesh-soft (≳24% low) —
  fit on them only with that caveat, or wait for converged reruns.
- sweep-005 candidates: ny=32 convergence ladder at the steep corner,
  Si ny16 probe (is Si>Au real?), h/d=1.3 mesh probe, λ/d=0.25 × h/d=1.6.
