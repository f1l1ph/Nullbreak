---
tags: [foundry, t1, surrogate, data, qc, mesh]
type: analysis
date: 2026-07-14
---

# T1 sweep-006: 25 nm coverage + corner completion (T1-09a audit)

**Dataset:** `data/t1_surrogate/sweep-006.jsonl` — 11 rows (4 flats, 7
corrugated), 9 `ok` + 2 `QC_FLAG` (both benign, pre-annotated). Launched
2026-07-13 ~18:0x UTC (setsid, PID 618104), `SWEEP-006 COMPLETE`
2026-07-13 23:01 UTC; ~5 h wall vs 5.5–5.9 h estimate. Gate report:
`data/t1_surrogate/sweep-006-scoring.json` (regenerate:
`python scripts/score_sweep006.py`).

## Headline results

1. **Best prediction iteration of the loop so far: median 3.03% / max
   9.76% (n=7 pre-registered point predictions).** Trajectory across
   iterations: sweep-004 17.8%/60% → sweep-005 11.7%/24.1% →
   **sweep-006 3.03%/9.76%**. The mechanistic hypotheses (measured
   ratios + mesh-shift transfer), not raw v2, are what got accurate —
   see §v3 below for what that implies.
2. **CHAMPION CONVERGED — new absolute record (internal-only, now
   mesh-converged):** (Au, 25 nm, λ/d=0.5, h/d=1.6, ny16):
   **η=10.382, E/A=−6.440e-5 J/m², u=−2576 J/m³ = 52.3× the S2 target
   row** (−1.233e-6 J/m², real Au flat @50 nm). Pre-registered
   mesh-shift-transfer point estimate 10.241 landed **1.36%** off;
   interval (8.28, 12.0] hit. Min local gap exactly 5.0 nm (feature
   floor); PEC-at-min-gap ratio ≈ 0.015 — two orders of headroom, no
   A5 concern. Residual ny16 softness ~6–9% (biased LOW —
   conservative for an enhancement floor).
3. **New best η measured: 16.870** (Si, 50 nm, λ/d=0.25, h/d=1.6,
   ny16) — beats the previous 16.13 (Au λ/d=0.25 corner) and confirms
   Si > Au at the corner yet again. The **separability hypothesis
   held: predicted 17.63 two independent ways (material ratio ×
   λ-ratio), measured 16.870 = 4.5% deviation < 5% pre-reg bar** — the
   corrugation response is multiplicative in (material, λ/d) at the
   corner to ~5%.
4. **The 25 nm gap ratio is material-universal.** Si @ (25 nm, λ/d=0.5,
   h/d=1.0): predicted 2.116 by transferring the Au-measured 0.899×
   ratio; measured **2.109 (0.32% off)**. Gap coupling does NOT need a
   material-coupled feature at hod ≤ 1.0.
5. **λ/d=0.25 mesh anxiety resolved:** ny16 at (Au, 50 nm, λ/d=0.25,
   h/d=1.0) = 2.688 vs ny8 2.634 — **shift only +2.0%** (pre-reg
   interval [0, +23.7%] hit; the +12% point estimate was too
   pessimistic — that row is the scoring max, 9.76%). ny8 is fine at
   hod 1.0 even at slope 12.6; the earlier "v2 underpredicts λ/d=0.25"
   no-trust zone is a MODEL miss, not a mesh artifact.
6. **SiO₂ corner completed:** ny16 = 10.815, mesh shift +30.4% vs the
   material-independent hypothesis +24.4% (pred 10.32, 4.6% off) —
   transfer roughly holds but the shift grows for the weakest coupler;
   SiO₂ stays LAST in the corner ranking (10.8 < Au-50nm 15.3 < Si
   15.6/16.9), as pre-registered.

## QC gates

| Gate | Result |
|------|--------|
| A1 status | 9 ok + 2 QC_FLAG, both pre-annotated `g8_expected_transition` (benign: flag indicts the mesh-soft ny8 partner) |
| A2 ξ decay | 11/11 pass (max xi_top_frac 1.2e-5) |
| A4 η band | 7/7 corrugated pass |
| A5 PEC-at-min-gap | 7/7 pass (champion ratio 0.015) |
| G8 ladders | Au 25 nm corner ny8→ny16 +25.4%; SiO₂ corner +30.4% — both expected soft→converged transitions |
| QI / F3 | PASS — static configuration, no Ford–Roman sampling-time bound applies; champion |E_cell|·τ ~ 3e-2 ħ at τ=d/c; no anomalies |

The two QC_FLAG rows carry the flag ONLY because their ny8 partners are
mesh-soft (standing rule from the sweep-005 audit); both pass ξ decay,
PFA-ratio and sign checks and are the best-available truth at their
geometries.

## Pre-registered L1 gap-form discrimination: inconclusive, quad-leaning

- hod 0.5: measured 1.259 — lin form 1.238 (1.7% off) vs quad 1.291
  (2.5% off) → **lin marginally favored** at low depth.
- hod 1.3: measured 3.833 — lin 4.077 (6.4%) vs quad 3.821 (**0.31%**)
  → **quad clearly favored** at mid depth.

Caveat before declaring quad the winner: the hod 1.3 row is ny8 at
slope 8.2 (`mesh_watch` — the ny shift there is unmeasured). Mesh
softness biases η LOW, i.e. toward the lower (quad) prediction, so
part of quad's win may be mesh. The discriminating measurement would
be a ny16 pair at (25 nm, hod 1.3). Verdict recorded as
**quad-leaning, mesh-confounded** — do not hard-code either form yet.

## v3 retrain: gate FAILED again — but the diagnosis CHANGED

Pool: 45 corrugated rows (sweeps 2–6, finest-ny per geometry; ny8-only
h/d≥1.6 excluded). All pre-registered v3 unblock criteria were met
(5 trusted 25 nm rows, 3 converged Au corner geometries, SiO₂+Si corner
rows, 1 λ/d=0.25 ny16 row). Result:

- Best form `v2+h3+ph3`: **LOO median 3.84% / max 78.6%** vs gate
  ≤2.22% / ≤16% → **NO SHIP, v2 kept byte-identical** (third fail:
  2.70%/13.7% → 4.05%/32.9% → 3.84%/78.6% as the domain grew).
- **The diagnosis is now FORM, not data counts.** Every worst LOO row
  is a corner row that is the *sole example on its face* (the only
  SiO₂ corner, the only λ/d=0.25 corner, the only 25 nm corner) — LOO
  there is extrapolation no matter how many rows exist elsewhere. And
  log₁₀η vs h/d is super-cubic approaching the corner (slope 0.56 →
  0.92 → 1.72 per unit hod at Au/50nm/λd0.5): a global 12–15-term
  polynomial ridge cannot span η ∈ [1.02, 16.87].
- **The production predictor is already better than any global refit.**
  What actually scored 3.03%/9.76% on this sweep is the hybrid
  `t1_propose.py` uses: v2 in-domain + measured overrides +
  mechanistic transfer ratios (gap ratio, mesh shift, separability).
  Formalizing THAT as v3 — with its own pre-registered ship gate — is
  the recommended next model step; the alternative (replicate every
  corner face until LOO interpolates) costs ~6–10 more SCUFF rows.
- `eta_ridge.json`: v2 coefficients byte-identical; `no_trust` zones
  updated to measured truth (gap ratio 0.899 material-universal;
  λ/d=0.25 miss is model not mesh); `v3_attempt_2026-07-14` block
  records the full selection table + diagnosis.
- Honesty note: all retrain numbers are LOO CV, not an untouched
  holdout. The sweep-006 3.03%/9.76% *is* genuinely pre-registered
  (predictions JSON committed before launch).

## Scored predictions (n=7)

| Row | pred | true | err |
|-----|------|------|-----|
| Si-25nm-lod0.5-hod1.0 | 2.116 | 2.109 | 0.32% |
| Au-25nm-lod0.5-hod0.5 | 1.265 | 1.259 | 0.44% |
| Au-25nm-lod0.5-hod1.3 | 3.949 | 3.833 | 3.03% |
| Au-25nm-lod0.5-hod1.6-ny16 | 10.241 | 10.382 | 1.36% |
| Au-50nm-lod0.25-hod1.0-ny16 | 2.950 | 2.688 | 9.76% |
| SiO2-50nm-lod0.5-hod1.6-ny16 | 10.320 | 10.815 | 4.58% |
| Si-50nm-lod0.25-hod1.6-ny16 | 17.630 | 16.870 | 4.50% |

## Incidents

None. Clean launch (pidfile guard held; no duplicate dispatches), 11/11
rows, wall time under estimate, flats preloaded from sweep-005 worked.
First incident-free sweep since 003.

## Standing caveats

- All figures are internal SCUFF-EM results, no independent validation;
  the 52.3× S2 margin is an internal-only claim (S2 requires beating a
  *published* figure — see docs/s2-benchmark.md for why the on-paper
  case is already strong but unpublishable without external validation).
- ny16 corner values carry ~6–9% residual mesh softness (biased LOW).
- The champion sits ON the min-feature floor (local gap exactly 5 nm) —
  there is no deeper h/d at 25 nm within constraints; further gains
  must come from λ/d, material, gap, or a new geometry family
  (sphere–plate bring-up is T1-07c, running).
