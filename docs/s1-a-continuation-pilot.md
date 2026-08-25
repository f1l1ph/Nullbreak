---
tags: [ignition, t2, s1-a, boundary, design, prereg, f3]
type: design + pre-registration
status: PRE-REGISTERED (launch is a separate container-gated dispatch)
date: 2026-08-25
basis: data/research/agent_reports/simulationist/2026-08-25-s1a-boundary-hunt.md
       scripts/t2_boundary_map.py (existing protocol, unchanged)
       docs/s1-vdb-design.md (falsifier-ladder conventions, §5)
       decisions/2026-07-18-adr-004-stage1-program.md (S1-A charter)
---

# S1-A Continuation Pilot — TOV Mass Extension to the Compactness Wall

**One sentence:** walk `Mshell_p` (warp_shell_poly) ABOVE its registered
search bound — 3.6e27 → 8e27 kg, 5 points × 20 evals × 2 seeds — to
terminate the one S1-A lever curve that campaign 1 cut off at a search-box
edge rather than at physics, with the Buchdahl/causal-TOV compactness limit
as the pre-computed physical endpoint.

This is a DESIGN + PRE-REGISTRATION document. Nothing was launched; no code
was changed; no Docker/Octave was invoked (the schedule was validated with
the harness's zero-Docker `--dry-run`, output in §7). CPU-only per the task
spec. The pilot itself needs the octave-warpfactory container and is
dispatched separately under the one-container rule.

---

## 0. Brief reconciliation (verify-briefs rule — read before grading)

The dispatch brief recommended "Gamma_p or Mshell_t" as the lever and said
to avoid "lambda_an = global scale, degenerate". Checked against the frozen
record, two corrections were required and are the basis of this design:

1. **Gamma_p and Mshell_t are not open — they are the two levers campaign 1
   already walked** (simulationist 2026-08-25-s1a-boundary-hunt.md: both
   BOUNDED, ≤0.32-order response, floors 1.43e40 / 4.19e40 J/m³). The brief
   predates that report's completion. What IS open — flagged by the report
   itself ("the biggest drop is at the top of the range — the floor is
   flattening, not heading to zero") and confirmed here from the raw
   artifacts (§1) — is the mass axis ABOVE the registered bounds. This
   pilot honors the brief's Mshell recommendation in substance, over the
   range that is actually unmeasured.
2. **lambda_an is not a global scale** — it is the Bowers–Liang pressure
   anisotropy P_t = P_r(1+λ) (warp_shell_aniso). The brief likely conflated
   it with the exact λ length-rescaling of docs/s1-vdb-design.md §1.3
   (which IS the degenerate global-scale direction: densities ∝ 1/λ²
   identically — walking it can only "reach zero" by delocalizing the
   structure, and is excluded here for exactly that reason). Avoiding
   lambda_an is nonetheless correct on the measured record: on the NEC
   floor it is a dead knob (Task AC: λ=0 at the winner's geometry moves NEC
   −0.54%; Task W: NEC/WEC min slightly WORSE at λ=5). Excluded on
   evidence, not on the brief's stated reason.

## 1. Lever choice — why Mshell_p (warp_shell_poly), with evidence

### 1.1 Campaign 1 terminated the mass curve at a search box, not at physics

Re-read of campaign 1's raw `points.jsonl` best-params (this session,
CPU-only):

| run | lever point | best floor (J/m³) | bound-pinned searched params |
|---|---|---|---|
| poly_gamma | Γ=1.83 (seed 1) | 1.54e40 | **Mshell_p = 3.6e27 = upper bound** |
| poly_gamma | Γ=2.23 (seed 1, campaign best) | 1.43e40 | Mshell_p = 3.17e27 (~bound), **Rthick_p = 6.94 ≈ 7.0 bound** |
| tov_mshell | Mshell_t = 2e27 = top of ladder | 4.19e40 | **Rthick_t = 5.99 ≈ 6.0 bound**, floor still falling steeply |

Both families want MORE mass and MORE shell thickness than the registered
bounds allow, and the TOV response (the only documented monotone-decreasing
lever) had its largest per-step drop at the last ladder rung. The bounded
verdict on the mass axis therefore currently rests on a search-box edge.
S1-A's charter is to map the boundary of the violation-free region; a curve
cut off by a box is not a mapped boundary.

### 1.2 Why the poly family and not warp_shell_tov

- `warp_shell_poly` strictly contains the const-density physics (Γ=8 recovers
  the D3 point to 4.1%; families.py anchor) and reached a **2.9× lower floor**
  than warp_shell_tov in campaign 1 (1.43e40 vs 4.19e40).
- Walking mass with Γ free tests whether the two confirmed levers (TOV mass ↓,
  EOS softening ↓) **stack** at high compactness — the one joint question
  campaign 1's one-lever-per-family design could not answer.
- High-compactness precedent exists in this family's machinery: the Γ×rsf
  ridge map ran to rsf = 0.88 (Task AB), and causality caps stiffness ~Γ=8
  at rsf 0.8 (families.py) — the searched Γ ≤ 6 stays inside that.

### 1.3 Alternatives considered and set aside

| lever | verdict | reason |
|---|---|---|
| Gamma_p re-walk | closed | U-shape fully resolved in campaign 1 (interior min Γ≈2.2; Γ<1.5 FD-cliff, Γ>6 causality) — no open range |
| Mshell_t (tov family) extension | superseded | same physics axis, weaker family (no EOS freedom), 2.9× higher floor |
| lambda_an | dead knob | §0 item 2 |
| smoothS_c (lentz), smoothF_* | artifact levers | floor response is FD-spike-dominated (R3/lentz precedent: violation magnitude does not converge); a smoothing "boundary" would be a grid statement |
| w_a (gen_alcubierre flat-top) | runner-up, deferred | real interior optimum (−2.87e40 → −1.73e40 at w≈2, Ns=21 landscape) but a ~0.2-order-class knob on a family already 40.9 orders up; queue it only if the mass wall comes back flat AND another lever is still wanted |
| global length rescale λ | excluded by construction | exact 1/λ² density identity — decay-to-zero by delocalization, not a physical-structure lever (the degenerate direction the brief warned about) |

## 2. Pilot design (frozen — deviations void the prereg)

Protocol, harness, objective, and analysis are **unchanged** from campaign 1:
`scripts/t2_boundary_map.py` per-lever-point local CMA-ES on the remaining
family params, `nec_floor_score` (peak-NEC floor, zero-transport → PENALTY),
JSONL resume, scale-robust floor fitter with the degenerate-fit
INCONCLUSIVE guard. **No code changes; family bounds are NOT edited** — the
registered bounds remain the search space of record, and the harness's
documented out-of-bounds schedule support ("extrapolation points", warned at
dry-run) is the extension instrument.

| knob | value | note |
|---|---|---|
| family | `warp_shell_poly` | legacy template, reference {Ns 25, domain 30, v 0.1} — identical to campaign 1 for comparability |
| lever | `Mshell_p` | schedule via `--values` (geometric, ratio ×1.221) |
| schedule | **3.6e27, 4.397e27, 5.371e27, 6.55e27, 8e27 kg** | point 1 = registered upper bound (re-anchor, §4 G1); points 2–5 extrapolation |
| searched params | Gamma_p, R1_p, Rthick_p | CMA-ES within registered bounds |
| seeds | 1, 2 | campaign 1 showed a 2× seed-basin split (poly seed 2 stuck at Mshell≈2.3e27); floors quoted best-of-seeds, campaign convention |
| budget / popsize / sigma0 | 20 / 4 / 0.3 | identical to campaign 1 |
| total | 200 evals | ~45 s/eval measured real rate → **~2.5–3 h wall** (TOV solve may run longer at high compactness; ceiling est. 4 h) |

Launch command (container-gated dispatch; NOT run by this task):

```
source .venv/bin/activate
python scripts/t2_boundary_map.py --family warp_shell_poly --lever Mshell_p \
    --values 3.6e27,4.397e27,5.371e27,6.55e27,8e27 --seeds 1,2 \
    --budget 20 --popsize 4 --out data/t2_search/boundary/poly_mshell_ext --go
python scripts/t2_boundary_map.py --analyze --out data/t2_search/boundary/poly_mshell_ext
```

Resumable by run_id; `--go` self-refuses while any T1 pidfile names a live
process (one-container rule, built into the harness).

## 3. The pre-computed physical wall [calc — arithmetic, no solver]

Exterior compactness rsf = 2GM/(R₂c²); Buchdahl (any static fluid sphere)
caps rsf ≤ 8/9, i.e. **M_Buchdahl ≈ 5.99e26 · R₂[m] kg**:

| constraint | number |
|---|---|
| campaign-1 best (M=3.17e27, R₂=9.94 m) | rsf = 0.47 — comfortable |
| geometry cap R₂ = R1_p + Rthick_p ≤ 15 m; face-clean realistically R₂ ≲ 12–13 m | M_Buchdahl(13 m) ≈ 7.8e27 kg |
| causal polytrope at Γ ≤ 6 realistically caps near rsf ~0.8 (families.py; Task AB ran 0.88 const-density) | M(rsf=0.8, R₂=13) ≈ 7.0e27 kg |

So the ladder's top point (8e27) sits deliberately AT or JUST PAST the
predicted wall: somewhere in points 3–5 the TOV solve should start failing
(eval error → PENALTY → point status `all_failed`/degraded). **That failure
onset is a measurement, not a harness bug** — it is the physical termination
of the strongest S1-A lever, which is precisely what "map the boundary"
means. Distinguish in the analysis: TOV/compactness errors (physics wall)
vs any other exception class (investigate before interpreting).

## 4. Pre-registered expectations and QC gates

Expectations (graded after the run; misses are findings, not embarrassments):

- **P1 (primary):** the floor continues to fall sub-linearly with mass and
  the TOTAL additional gain over the extension is **≤ 0.5 orders**
  (best floor ≥ 5e39 J/m³ ≈ 39.7 orders above zero). Campaign-1 deceleration
  pattern (0.28 orders over 2 decades of mass) extrapolates to ~0.1–0.3
  orders over this ×2.2 mass range.
- **P2:** the lever curve terminates before or at 8e27 kg — either flattening
  (Γ/geometry can no longer keep the shell sub-critical) or in TOV-solve
  failure per §3.
- **P3:** the fitted verdict is BOUNDED or INCONCLUSIVE (degenerate-fit
  guard); CONSISTENT_WITH_ZERO is not expected and triggers §5.
- **P4:** Γ at the winners stays in the softening basin (≈1.7–2.7,
  campaign-1 U-minimum region) — i.e. the two levers stack rather than
  trade off. A Γ migration toward a bound at high mass is itself a finding
  (compactness–EOS coupling; report it).

QC gates:

- **G1 re-anchor:** point 1 (3.6e27, best of seeds) floor within
  [1.0e40, 2.0e40] — bracketing campaign 1's 1.43e40 best (whose winner sat
  at Mshell=3.17e27 with a shallow local mass response). Outside the band ⇒
  harness/regression problem: stop, diagnose before interpreting points 2–5.
- **G2 seeds:** a >2× seed split at any point is recorded (multimodality
  note), floors quoted best-of-seeds — campaign-1 convention, no re-run.
- **G3 failure ledger:** per-point n_failed with error-class breakdown
  (§3 distinction) in the analysis report.
- **G4:** zero-transport evals are PENALTY-excluded from floors (harness
  built-in; confirm n_evals vs usable in the report).

## 5. Falsifier thresholds and escalation (pre-registered)

- **F-A1 — existence-proof trigger (the brief's "12 orders" clause, made
  well-posed):** "within 12 orders of zero" is dimensionally ill-posed (any
  nonzero floor is infinitely many orders from zero). Resolved per the
  verify-briefs rule to the frozen roadmap §9 falsifier anchor — the N8
  supply floor 1.456e7 J/m³: **trigger = any lever point's best floor ≤
  1.456e7 × 10¹² ≈ 1.5e19 J/m³** (i.e. demand within 12 orders of measured
  supply). Current floors would need a 21-order drop to fire. If it fires:
  do NOT celebrate; run the F3 verify ladder first (resolution Ns 25→33→41,
  domain 1.5×, sub-cell offset, Nt=5 static↔live per the s1-vdb-design §5
  pattern), THEN escalate to Filip with the ladder results attached.
- **F-A2 — F3 hard trigger (harness built-in):** any `verify_required`
  point (non-negative NEC minimum at nonzero transport) is a probable
  bug/artifact until the full verify ladder passes. Never reported as a
  result before that; escalate with the ladder, as above.
- **F-A3 — fit verdict:** `--analyze` CONSISTENT_WITH_ZERO (which the
  degenerate-fit guard reserves for a genuine candidate) ⇒ treat as F-A1.
  BOUNDED or INCONCLUSIVE ⇒ record; the measured minimum floor is the
  primary result either way (campaign-1 lesson: the fit is secondary to the
  raw magnitudes).
- **F-A4 — domain check on the winner:** the single best extension point's
  winning config re-evaluated once at domain 40 m (matched dx as closely as
  Ns allows): peak-NEC floor must move ≤ 10% (box-45 lesson; Task X
  precedent says the poly peak is not boundary-inflated — verify, don't
  assume, at the new high-compactness geometries). Fail ⇒ mark the point
  domain-soft, exclude from the verdict.

## 6. What this pilot does and does not say (F3/F4 standing statement)

Static, semiclassical, v=0.1 transport spec on one grid family. Every
configuration in range violates NEC/WEC and every macroscopic candidate
remains QI-forbidden by ~70 orders (docs/qi-analysis.md) — this pilot can
only move the WHERE of the violation floor, and its pre-registered
expectation is that the strongest known lever terminates at the compactness
wall with the floor still ~40 orders above zero. A BOUNDED outcome completes
the S1-A mass-axis map (search-box edge → physics edge) and is a publishable
bound per ADR-004. No propulsion claim, no FTL claim, no portal-by-date
claim follows from any outcome.

## 7. Dry-run validation (this session, zero Docker)

```
$ python scripts/t2_boundary_map.py --family warp_shell_poly --lever Mshell_p \
    --values 3.6e27,4.397e27,5.371e27,6.55e27,8e27 --seeds 1,2 \
    --budget 20 --popsize 4 --out data/t2_search/boundary/poly_mshell_ext --dry-run
family=warp_shell_poly lever=Mshell_p registered_bounds=(1e+26, 3.6e+27)
schedule (5 points): [3.6e+27, 4.397e+27, 5.371e+27, 6.55e+27, 8e+27]
seeds=[1, 2] budget=20 popsize=4 sigma0=0.3
reference (transport spec): {'Ns': 25, 'domain': 30.0, 'v': 0.1}
remaining searched params (3): ['Gamma_p', 'R1_p', 'Rthick_p']
WARNING: 4 schedule point(s) OUTSIDE the registered bounds (1e+26, 3.6e+27) —
these are extrapolation points: [4.397e+27, 5.371e+27, 6.55e+27, 8e+27]
total evals if launched live: 200 (5 lever values x 2 seeds x 20 budget)
dry-run: zero Docker/Octave invoked
```

The out-of-bounds warning is expected and intentional (§2).
