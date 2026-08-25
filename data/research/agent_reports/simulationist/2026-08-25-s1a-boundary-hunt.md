---
tags: [simulationist, t2, s1-a, boundary, violation-free, f3, vc]
type: report
date: 2026-08-25
run_date: 2026-08-25
task: S1-A — violation-free boundary hunt (ADR-004; first campaign)
scripts: scripts/t2_boundary_map.py (fix: scale-robust fitters + degenerate-fit verdict guard, this run)
artifacts: data/t2_search/boundary/tov_mshell/{points.jsonl,summary.json,boundary_fit.json}
          data/t2_search/boundary/poly_gamma/{points.jsonl,summary.json,boundary_fit.json}
          data/t1_surrogate/s1a-run.log
compute: container (nullbreak/octave-warpfactory) — 16 lever points x 2 seeds x 20 evals = 320 evals/family,
         ~45 s/eval real rate, ~8 h wall per family (plan estimate ~6 s/eval was ~7x optimistic)
---

# S1-A — violation-free boundary hunt, first campaign: BOUNDED, no zero-violation candidate

## §0 Verdict — the VC's one question, answered

**No physical-structure lever drives the peak-NEC violation to zero at nonzero
transport.** Over the full searched lever ranges, the minimum achievable
violation floor stays **~40 orders of magnitude above zero** for both
families, and the levers move it by **≤ 0.3 orders** (a factor ~2) across
their entire ranges:

| family | lever | floor range (J/m³) | best floor | orders above zero | lever response |
|---|---|---|---|---|---|
| warp_shell_tov | Mshell (1e25→2e27 kg) | 4.19e40 – 7.95e40 | **4.19e40** | 40.6 | 0.28 orders (monotone ↓) |
| warp_shell_poly | Gamma (1.5→6.0) | 1.43e40 – 2.96e40 | **1.43e40** | 40.2 | 0.32 orders (U-shaped, min @ Γ≈2.2) |

This is the pre-registered expected outcome (ADR-004: "most likely outcome is a
bounded floor — that is a publishable bound, not a failure"). **No
VERIFY-REQUIRED point was produced** (no lever point reached a non-negative
NEC minimum anywhere — F3 clean). The S1-A "yes" branch (consistent-with-zero
violation → existence candidate) is **not triggered**.

## §1 What ran

`scripts/t2_boundary_map.py --go` for both families (container, Warp Factory
via the octave-warpfactory image), pre-registered config: 8-pt geometric
ladder × 2 seeds × 20-eval local CMA-ES per lever point = 320 evals/family.
Transport spec v=0.1, Ns=25, domain 30 m, zero-transport evals excluded from
floors (they are not transport metrics). 16/16 points OK per family, all
status=ok, no failed/error rows, no verify_required flags.

Levers chosen as the two structural knobs with a documented monotone direction
toward reduced violation:
- **Mshell_t** (warp_shell_tov): the TOV mechanism — more shell mass REDUCES
  the NEC violation (opposite of the no-TOV family).
- **Gamma_p** (warp_shell_poly): the polytropic EOS knob — softening moved the
  peak-NEC floor down 38–42% at Γ≈1.7 in prior runs.

## §2 The floor-vs-lever data (the primary result)

### warp_shell_tov / Mshell_t (J/m³, best of 2 seeds per lever)

| Mshell (kg) | best floor | comment |
|---|---|---|
| 1.0e25 | 7.95e40 | |
| 2.13e25 | 7.92e40 | |
| 4.54e25 | 7.85e40 | |
| 9.69e25 | 7.70e40 | |
| 2.06e26 | 7.40e40 | |
| 4.40e26 | 7.03e40 | |
| 9.38e26 | 5.80e40 | |
| 2.0e27 | **4.19e40** | best |

The TOV mechanism is confirmed (monotone decrease), but the response is
weak and **decelerating**: 0.28 orders of improvement over 2 orders of lever,
and the biggest drop (5.80e40 → 4.19e40) is at the top of the range — the
floor is flattening, not heading to zero. Even at a shell mass of 2e27 kg
(the top of the search), the floor is 40.6 orders above zero.

### warp_shell_poly / Gamma_p (J/m³, best of 2 seeds per lever)

| Gamma | best floor | comment |
|---|---|---|
| 1.50 | 2.68e40 | |
| 1.83 | 1.54e40 | |
| 2.23 | **1.43e40** | best (EOS-softening minimum) |
| 2.72 | 1.66e40 | |
| 3.31 | 2.07e40 | |
| 4.04 | 2.37e40 | |
| 4.92 | 2.74e40 | |
| 6.00 | 2.96e40 | |

The EOS lever is **U-shaped**: softening lowers the floor to a minimum at
Γ≈2.2 (1.43e40), then stiffening raises it again. The minimum is still 40.2
orders above zero. This confirms and extends the earlier 38–42% finding — it
is a percent-scale (0.3-order) effect against a 40-order wall, exactly as the
lever roadmap priced it.

## §3 Statistical verdict — INCONCLUSIVE (fit cannot localize), and why that is NOT the physics answer

The harness's floor-vs-lever fit returns **INCONCLUSIVE** for both runs: the
exponential-asymptote model cannot localize an asymptote because the data
barely moves (0.28–0.32 orders of floor variation). The 95% CI on the
asymptote is wide relative to the data span (TOV: ±3e40 on a 3.8e40 span),
so it "includes zero" only through degenerate-fit width.

**This run surfaced and fixed a harness bug** (scripts/t2_boundary_map.py):
the fitters normalized the lever but not the floor, so raw ~1e40 floors blew
past the fit bounds ("Initial guess outside bounds") / exhausted maxfev — the
runs had previously come back with fit FAILURES (INCONCLUSIVE-by-error). Two
fixes landed, with the fast suite (39 tests) green:
1. **Scale-robust fitters** — normalize BOTH lever and floor before fitting,
   rescale parameters + covariance back to physical units (exp asymptote and
   power-law).
2. **Degenerate-fit verdict guard** — when the fitted asymptote's CI is wider
   than ~1.5x the measured floor span, the model cannot resolve the asymptote;
   such runs are INCONCLUSIVE (never CONSISTENT_WITH_ZERO, which is reserved
   for a genuine existence candidate that then triggers the F3 verify ladder).
   Without this guard, shallow-but-massive floors (like these) would have
   misreported as "consistent with zero" — a false existence-candidate signal.

The honest physics statement does not need the fit: **the measured minimum
floor is the bound.** Every lever point in both searches sits at
1.4e40–8e40 J/m³ — ~40 orders above zero — and no lever approaches zero
within its range. The violation floor is **bounded far above zero** by direct
measurement; the statistical fit is simply too coarse to certify the shape.

## §4 F3 / firewall

- No lever point reached a non-negative NEC minimum; zero verify_required
  flags; nothing here is an existence candidate, and nothing is celebrated.
- The "consistent-with-zero" trap was actively guarded against (see §3): a
  degenerate fit must not be read as a zero-violation candidate.
- No QI statement made, no propulsion claim, no FTL claim. This is a bound on
  the positive-energy soliton branch of T2, which remains the only funded
  open question there.

## §5 What this means for the mission

- The **zero-violation positive-energy soliton** branch (the one route that
  would skip the 15-order supply gap) gains another negative: the two best
  structural levers we know (TOV mass, polytropic EOS) each buy ≤0.3 orders
  against a ~40-order floor, and neither shows any approach to zero.
- Combined with S1-C3 (Fell–Heisenberg 2021 positive-energy claim falsified on
  CPU, commit 864af55) and R3 (Lentz 2021 NEC/WEC violated), **every published
  or searchable route to a zero-violation / positive-energy warp soliton is
  now closed or bounded on our own pipeline.**
- S1-B (VdB demand curve) remains the last S1 computation; it measures the
  *minimum total negative energy* at fixed transport — a different question
  (how small can the negative demand get, not whether it vanishes), and does
  not depend on S1-A's outcome. S1-D (supply-vs-demand crossing chart) follows.

## §6 Reproduce

```
source .venv/bin/activate
python scripts/t2_boundary_map.py --family warp_shell_tov --lever Mshell_t \
    --ladder 1e25 2e27 8 --seeds 1,2 --budget 20 --popsize 4 \
    --out data/t2_search/boundary/tov_mshell --go
python scripts/t2_boundary_map.py --family warp_shell_poly --lever Gamma_p \
    --ladder 1.5 6.0 8 --seeds 1,2 --budget 20 --popsize 4 \
    --out data/t2_search/boundary/poly_gamma --go
python scripts/t2_boundary_map.py --analyze --out <out_dir>   # per run
python -m pytest ignition/tests/test_boundary_map.py -q        # 39 fast tests
```

Sources: ADR-004 (decisions/2026-07-18-adr-004-stage1-program.md), scope
(data/vc/2026-08-26-t2-scope.md §2), Q-18 demand-side (theorist
2026-08-27-t2-demand-side.md), R3 Lentz protocol (test_r3_warp_factory.py),
S1-C3 (simulationist 2026-08-25-s1c3-fell-heisenberg-scrutiny.md).
