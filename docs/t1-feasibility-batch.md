---
tags: [foundry, t1, freeform, data, qc, audit]
type: analysis
date: 2026-07-18
---

# T1 feasibility batch (F1–F5) audit — the shape lever is real

**Dataset:** `data/t1_surrogate/feasibility-batch.jsonl` — 5 rows, all
`ok`, run 2026-07-18 12:37–20:17Z under option (b) (epr=2 search tier;
Filip's pick, docs/t1-cost-review-advisory.md) via
`scripts/run_feasibility_recommended.py`. Decision committed 689ec4d:
**LAUNCH_L1a** (`feasibility-decision.json`); the L1a CMA-ES is running
(run-001, seed 1, 60 evals, ~2 days). Prereg: η_pfa frozen 2026-07-17
in `feasibility-batch-prereg.json` BEFORE any measurement.

## Results

| row | profile | η | η_pfa (frozen) | c = η/η_pfa | wall | corr panels |
|---|---|---|---|---|---|---|
| F1 | sinusoid h/d=1 | 2.2178 | 2.3094 | 0.960 | 1225 s | 96 |
| F2 | trapezoid f=0.5 | 3.1388 | 3.5910 | 0.874 | 2810 s | 288 |
| F3 | trapezoid f=0.3 | 2.2698 | 2.0503 | **1.107** | 2887 s | 306 |
| F4 | trapezoid f=0.7 | **3.9186** | 5.1318 | 0.764 | 7443 s | 522 |
| F5 | sawtooth rise=0.75 | 1.5470 | 1.5425 | 1.003 | 597 s | 114 |

All at (Au, 50 nm, λ/d=1, ny8, w2); flat baseline hash-matched from
sweep-002. G1/G3 green on every row (ξ top-node fractions ~1e-6).

1. **G-sin: the generator regression could not be greener.** F1's η =
   2.217823816618929 — the sweep-002 anchor to 0.008% (byte-identical
   geometry + deterministic solver). The mesher's legacy path is exact.
2. **Decision: max(F2,F4) = 3.9186 ≥ 1.20×F1 = 2.6614 → LAUNCH_L1a,
   a +76.7% shape lever** — nearly 4× the pre-registered +20% bar.
   The margin matters: F4 would have to lose 32% at finer mesh to
   fall under the bar, and measured mesh shifts in this family move η
   UP with resolution (mesh-soft rows under-resolve the enhancement),
   so the lever is more likely understated than overstated.
3. **Duty direction is monotone and ridge-heavy wins:** η(f=0.3) 2.27 <
   η(0.5) 3.14 < η(0.7) 3.92 — the PFA ordering, qualitatively.
4. **The PFA fraction c is strongly shape-dependent** — the single most
   important surrogate lesson of the batch: c spans 0.76–1.11 at ONE
   coordinate (falling roughly monotonically with η_pfa: 1.107 → 0.960
   → 0.874 → 0.764 as ridge area concentrates; sawtooth sits at 1.003
   exactly). The v3.1-candidate rule "η ≈ c·η_pfa with c ≈ const" is
   DEAD as stated; a c(η_pfa) regression may survive as the CMA
   warm-start heuristic (init only — never an eval gate, per design).
5. **F3 exceeds its own PFA integral (c = 1.107)** — first profile
   measured above PFA; groove-heavy diffraction enhancement, inside the
   1.3× suspect band, physically sensible (PFA is not a bound at λ/d=1).
6. **Sawtooth: asymmetry per se does nothing** (η 1.55 < sinusoid's
   2.22, dead on PFA). G9 mirror consistency remains UNMEASURED — the
   F5m mirror row was outside option (b)'s scope; it stays the cheap
   solver-check to slot into any future batch (~600 s at these costs).

## The deferred epr-ladder (honesty section)

F2-epr4 (the corner-mesh resolution ladder) died with exit 137 —
kernel OOM, exactly the pre-registered risk (1.25 nm corner elements
double-to-quadruple the periodic-GF interpolation tables vs the
measured 2.3–2.5 GB epr2 tier; 7.7 GB RAM+swap was not enough). The
documented contingency was executed by the wrapper: **the epr2
decision stands PROVISIONALLY; the corner-mesh error is unmeasured.**
Coverage plan: the CMA winner gets G8-verified at ny16 AND epr4
(t1_cmaes --verify-winner), which bounds the mesh error exactly where
it matters — on the configuration we intend to claim. A standalone
F2-epr4 retry needs a RAM strategy first (more swap, or accepting a
long thrash window).

Also unmeasured at this tier: any trapezoid ny-ladder (all rows are
ny8). Slope π·h/λ = 3.14 puts them in the trusted-slope band, and the
winner-verify covers ny16; noted, not alarming.

## Incident ledger (all fixed, all committed)

1. **OOM #1 (F4, 14:33Z):** box had no swap; scuff killed at 2.44 GB.
   Root cause: RAM scales with the FINEST mesh element (periodic-GF
   interpolation tables), not panel count — the T1-12 budget model
   missed this. Mike added 4 GB swap. peak-RSS instrumentation added.
2. **Sliver grind (F4, 17:35Z):** duty-0.7 left a 0.73 nm residual
   straight between fillet tangents; the degenerate panels stalled
   scuff's panel integration (0/8 ξ points in 3 h, FIPPI warnings).
   Fixed: sliver-merge pass in profile_mesh (F2/F3/F5 meshes
   byte-unchanged); orphan-container kill via --cidfile added after
   the timed-out docker client left scuff running against deleted
   files for 3 h.
3. **F4 still ~3× slower than F2 post-fix:** now understood as real
   cost, two parts — (a) gmsh meshes the spline finer than the
   sample-count estimate (actual 522 corr panels vs 240 estimated;
   F2/F3 overshoot only ~20%, F4's short duty-0.7 flats trigger
   aggressive refinement), and (b) 70% of the period sits at the 5 nm
   minimum gap → more close-approach panel work (191 FIPPI warnings,
   benign). The N² wall model is GOOD on actual panels (F4: predicted
   7.8 ks vs 7.4 ks measured); the panel ESTIMATOR is the weak link —
   calibration from recorded actuals queued (post-CMA; the running
   CMA's worst case, F4-like 618 total, still fits the 640 cap).
4. **Watcher self-match (20:30Z):** the batch monitor's own command
   line contained the runner names it pgrep'd for — it never saw the
   wrapper exit, and the autopilot's identical pattern would have
   deadlocked stage advancement after the CMA. Fixed: anchored
   process patterns; CMA monitor rebuilt on pidfile checks.
5. Telemetry gap: peak_rss_gb/scuff_warnings are in run_one_profile's
   return but Mike's wrapper rows don't carry them (predates the
   instrumentation). Sweep-008/ML/CMA rows carry them natively.

## Forward notes (for L1b design + iteration 6, NOT actions now)

- The shape lever needs period room: C2 (f·λ ≥ 10 nm, r ≥ 5 nm) makes
  trapezoids impossible at λ=10 nm and heavily rounded at λ=25 nm —
  the shape and gap axes FIGHT at λ/d=1. The natural combined probe is
  λ/d=2 at 25 nm gap (λ=50 nm: full duty freedom at the champion-family
  gap). Queue candidate after the CMA reports.
- E/A context: F4's −4.83e-6 J/m² (3.9× S2) is at the 50 nm shape
  coordinate; the champion (Au-10nm, −7.35e-5, 59.6× S2) is a gap-axis
  result. The prize is whatever fraction of ×1.77 survives transport
  toward small gaps — that IS the λ/d=2 question above.

QI/F3: static Casimir configurations throughout; no Ford–Roman
sampling-time bound applies; nothing here is transportable negative
energy. Internal-only until independently validated.
