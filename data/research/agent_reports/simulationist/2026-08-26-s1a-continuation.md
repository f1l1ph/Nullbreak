---
tags: [ignition, t2, s1-a, boundary, campaign, mshell, compactness]
type: campaign report (pre-registered pilot)
status: DONE
date: 2026-08-26
prereg: docs/s1-a-continuation-pilot.md (frozen 2026-08-25, Q-26)
queue: Q-27
data: data/t2_search/boundary/poly_mshell_ext/ (evals.jsonl per run,
      points.jsonl, summary.json, fa4_domain40.json)
runtime: ~8.1 h wall (sum of point walls 29,247 s), one Octave container,
         one-container rule held (no T1 Docker at any time)
---

# S1-A Continuation Pilot — the Mass Axis Terminates at the Compactness Wall

**One sentence:** walking `Mshell_p` past its registered 3.6e27 kg search
bound makes the NEC-violation floor monotonically WORSE (1.36e40 →
1.87e41 J/m³ by 6.55e27 kg) and the structure solver fails outright at
8e27 kg — the strongest S1-A lever is now terminated by physics, not by
the search box, and the S1-A mass-axis map is complete.

## 1. Result table (floors = best-of-seeds, campaign convention)

| Mshell_p (kg) | best floor (J/m³) | seed split | n_failed /40 | winner Γ | winner Rthick |
|---|---|---|---|---|---|
| 3.6e27 (= registered bound) | **1.3638e40** | 1.37× | 1 | 2.26 | 6.99 (≈bound) |
| 4.397e27 | 2.1835e40 | 1.04× | 1 | 2.61 | 7.00 (≈bound) |
| 5.371e27 | 2.8114e40 | 4.07× (G2 note) | 5 | 3.04 | 6.99 (≈bound) |
| 6.55e27 | 1.8738e41 | 23.9× (G2 note) | 18 | 3.43 | 5.58 |
| 8e27 | — `all_failed` | both seeds | 8/8 | — | — |

Minimum over the whole extension = point 1, i.e. **the registered bound
itself**. Extension gain = **zero orders** (every extrapolation point is
worse). Global S1-A floor stands at 1.36e40 J/m³ ≈ 33.0 orders above the
N8 supply floor (1.456e7 J/m³).

## 2. Fitter verdict (F-A3)

`--analyze` (4 usable points): **INCONCLUSIVE** — exponential-asymptote
CI [−2.9e50, 2.9e50] cannot localize an asymptote because the lever does
not decay toward zero at all (it rises). Power-to-zero is ΔAICc +6.8
worse. Per prereg F-A3 and the campaign-1 lesson, the raw magnitudes are
the primary result: **the mass-axis verdict of record is BOUNDED —
floor rising, lever terminated at a physics wall.** CONSISTENT_WITH_ZERO
did not occur.

## 3. Failure ledger (G3) — error classes

33 failed evals of 208 attempted:

- **15 × TOV/compactness class (the measurement):** Octave
  `error: findK: no bracket rho1=... G=...` from
  `metricGet_PolyWarpShell>solveStruct` — the polytrope structure solver
  cannot bracket a stiffness constant for the requested shell mass.
  Concentrated at 6.55e27 (9) and 8e27 (4, both seeds' entire attempts
  before harness gave up) with first onset at 5.371e27. This is the §3
  predicted physical termination, not a harness bug.
- **17 × per-eval container timeout:** high-compactness TOV solves
  running past the eval ceiling (prereg §2 anticipated this). Ambiguous
  class (wall-adjacent stiffness vs slow convergence); scored PENALTY,
  none carried a floor. Dominant at 6.55e27 seed 2 (6), which also
  explains the wall-time blowout (9,328 s for that run; total 8.1 h vs
  the 2.5–3 h estimate / 4 h ceiling — runtime estimate MISSED, note for
  future scheduling).
- **2 × harness class (`TypeError: bad operand type for abs(): 'NoneType'`):**
  a payload returned with a null `nec_min`; scored PENALTY, no floor
  affected. Non-blocking; flagged for the harness owner (guard
  `nec_floor_score` against null).

## 4. Wall location vs pre-computation

Prereg §3 [calc] predicted M_Buchdahl(R₂=13 m) ≈ 7.8e27 kg and causal-Γ
M(rsf 0.8) ≈ 7.0e27 kg, with failure onset in points 3–5. Measured:
first `findK` failures at 5.371e27, majority failure at 6.55e27, total
failure at 8e27. **Consistent** — the measured wall sits between the
causal-polytrope and Buchdahl estimates.

## 5. Prereg grading

- **P1 (≤0.5-order extension gain, floor ≥5e39): PASS** — gain is 0.00
  orders; best floor 1.36e40 ≥ 5e39.
- **P2 (curve terminates by 8e27): PASS** — both mechanisms occurred
  (floor rises AND TOV failure).
- **P3 (BOUNDED/INCONCLUSIVE): PASS** — fitter INCONCLUSIVE, record
  verdict BOUNDED (§2).
- **P4 (Γ stays in 1.7–2.7 basin): MISS → FINDING** — winner Γ migrates
  monotonically 2.26 → 2.61 → 3.04 → 3.43 with mass. The TOV-mass and
  EOS-softening levers **do not stack: they trade off**. More shell mass
  forces a stiffer EOS to stay sub-critical, and the floor rises anyway —
  compactness–EOS coupling, the pre-registered "migration is itself a
  finding" branch.
- **G1 re-anchor: PASS** — 1.3638e40 ∈ [1.0e40, 2.0e40] (campaign-1 best
  1.43e40; −4.7%, shallow local mass response as expected).
- **G2: recorded** — >2× seed splits at 5.371e27 (4.07×) and 6.55e27
  (23.9×): the near-wall landscape is strongly multimodal; floors quoted
  best-of-seeds per convention, no re-runs.
- **G4: confirmed** — zero-transport PENALTY exclusion active; n_evals
  vs usable per point in points.jsonl.

## 6. Falsifier / escalation status

- **F-A1 (floor ≤ 1.5e19 J/m³): NOT TRIGGERED** — minimum floor 1.36e40,
  ~21 orders above the trigger. No escalation.
- **F-A2 (`verify_required`): NOT TRIGGERED** — false on all 10 runs.
- **F-A3: INCONCLUSIVE handled per prereg (§2 above).**
- **F-A4 (domain-40 ≤10% on best extension winner): PASS** — 4.397e27
  seed-1 winner re-evaluated once at domain 40 m / Ns 33 (dx = 1.25 m
  exactly matched): floor 2.1750e40 vs 2.1835e40 = **−0.39%**.
  Artifact `fa4_domain40.json`. Not boundary-inflated.

## 7. Standing statement (F3/F4)

Static, semiclassical, v=0.1, one grid family. Every configuration in
range violates NEC/WEC; every macroscopic candidate remains QI-forbidden
by ~70 orders (docs/qi-analysis.md). This campaign moved the WHERE of the
S1-A boundary from a search-box edge to a physics edge and found the
floor does not descend along the mass axis. No propulsion, FTL, or
portal-by-date claim follows. Publishable bound per ADR-004.

## 8. What remains open in S1-A

The mass axis is closed both directions (interior optimum at/below the
registered bound; wall above). Winners at points 1–3 still pin
`Rthick_p` at its 7.0 bound — the thickness axis remains box-terminated,
but the runner-up queue entry (w_a flat-top, prereg §1.3) and any
Rthick extension are ~0.2-order-class knobs on a ~40-order gap; pursue
only if S1-B/C3 leave an Octave window idle. Recommended next: proceed
to S1-B (VdB demand curve) per the S1 program order.
