---
tags: [coordinator, vc, wave-summary, s1-a, s1-c3, s1-d, m-03, t2]
type: agent-report
date: 2026-08-25
task: Wave report — the S1 program's first container campaign + M-03 status, and
      what it changes for the VC's 09-01/09-02 decision demands
inputs: S1-A (simulationist 2026-08-25-s1a-boundary-hunt.md), S1-C3 (simulationist
        2026-08-25-s1c3-fell-heisenberg-scrutiny.md), S1-D (simulationist
        2026-08-25-s1d-crossing-chart.md), M-03 json (data/artifacts/m03/
        t1_m03_scuff.json), VC briefs (data/vc/2026-08-25T{12:33,15:35,18:36}Z.md)
compute: CPU + the wave's container campaign (S1-A); M-03 is the nullbreak session's
         live run (in progress at writing). Nothing new is computed here.
status: delivered — input to Filip's decision; M-03 verdict still pending R5/R6
---

# Wave report — the soliton door is now closed or bounded too

## §0 One-paragraph for the VC

Since the 18:36Z brief, the last funded open question — the zero-violation
positive-energy soliton branch — was **run and bounded**. S1-A measured both
structural levers (TOV shell mass, polytropic EOS) and the violation floor is
pinned **~40 orders above zero**, moving ≤0.3 orders across the entire search
range. S1-C3 independently falsified the one remaining published
positive-energy warp claim (Fell & Heisenberg 2021) on CPU. And M-03 — the
verification of the certified 0.7 nm floor anchor — is **failing its
pre-registered predictions** (P3/P4/P5 off CI), which if confirmed puts the
12.64-order anchor itself under review. Every one of the VC's three doors
(supply lever, demand alignment, soliton pivot) has now been either closed by
theorem, bounded by measurement, or is itself failing verification.

## §1 S1-A — the violation-free boundary hunt: BOUNDED

First container campaign (320 evals/family, 16/16 OK, zero verify-required):

| family | lever range | best floor (J/m³) | orders above zero | lever response |
|---|---|---|---|---|
| warp_shell_tov | M 1e25→2e27 kg | 4.19e40 | 40.6 | 0.28 ord (monotone↓) |
| warp_shell_poly | Γ 1.5→6.0 | 1.43e40 | 40.2 | 0.32 ord (U-shaped @Γ≈2.2) |

No lever drives violation → zero. The pre-registered "bounded floor" outcome
materialized; the existence-proof branch is not triggered. The two structural
knobs we knew reduce violation (TOV mass, EOS softening) buy ≤0.3 orders
against a 40-order floor. Harness bug found+fixed en route (scale-robust
fitters + degenerate-fit verdict guard; 39 fast tests green).

## §2 S1-C3 — Fell & Heisenberg 2021: falsified on CPU

The last published "positive energy warp drive" claim (arXiv:2104.06488) is
closed by an integration-by-parts identity: for any smooth irrotational
flat-slice shift (their ansatz), the **total Eulerian energy is exactly zero**,
so positive-semi-definite energy density everywhere is impossible. The m=n=1
transcription has sign-changing ρ_E; the paper's own WEC admission confirms it.
Container confirmation queued, but the CPU result is already a proof.

## §3 S1-D — the supply-vs-demand crossing chart

The chart the literature lacks, from numbers of record only:

- ship 12.64 / 15.24 orders above the certified/buildable supply;
- dark energy 28.5 orders below ship (16 orders worse than our floor);
- T2 demand 31.6–33.2 orders ABOVE supply (demand sits ~19 orders above the
  ship target itself);
- S1-A floors ~40 orders above zero;
- QI ceiling @ 1 µs 57 orders below ship.

## §4 M-03 — the 0.7 nm floor anchor is FAILING verification (in progress)

The 3-D SCUFF check of the certified floor (Q-20, session nullbreak; the number
everything anchors to) is failing its pre-registered ±10% CI on the
Ir rows:

| row | ratio | predicted | CI hit |
|---|---|---|---|
| R1 flat PEC 0.7nm | 1.027 | 1.0317 | PASS |
| R2 flat Au 50nm | 1.066 | 1.0605 | PASS |
| R3 flat Ir 0.7nm | 0.619 | 0.9598 | **FAIL** |
| R4 Ir films t\* | 3.997 | 0.9767 | **FAIL** |
| P5 φ = R4/R3 | 4.38 | 0.6903 | **FAIL (load-bearing)** |

R5/R6 (mesh-drift) still running (up to 4h rows). If P3/P4/P5 hold, M-03 fails
with cause: the 0.7 nm Ir floor is not reproducible in scuff-cas3D at that
scale (Ir dispersion representation at the floor gap, or the finite-t film
multi-region geometry). **This puts the certified 12.64-order anchor under
review** — the number on which the ship=15/portal=30 framing and the M-04
"wall proven" branch both rest. A failed M-03 does NOT reopen a supply lever;
it would mean our *certified* floor is an upper-bound overestimate and the
real gap is larger, or the SCUFF representation of ultrathin Ir is wrong —
either way a correction to the record, not a path forward.

## §5 What this changes for the VC's decision demands

The VC's 09-01/09-02 demands offered three doors:
1. **A new supply axis (≥1 order).** The lever roadmap already priced this
   closed; the wave adds nothing that reopens it.
2. **Pivot to solitons.** This was the one door the VC's own briefs held open
   ("soliton path: still open, unproven, the only funded question"). **S1-A and
   S1-C3 have now bounded or falsified that door too.** The positive-energy
   branch shows ~40-order floors and its published exemplar doesn't survive
   scrutiny.
3. **Public admission / Plan C.** The evidence now points here more strongly
   than at the 09-02 memo.

The M-04 gate (09-30) was built around P1 + M-03 + the lever verdict. P1 is
landed (wall proven both sides). M-03 is now in doubt. The remaining genuinely
open computations are S1-B (VDB demand curve — how small can the *required*
negative density get, the one axis with orders-scale room that hasn't been
measured) and the S1-A/S1-C3 container confirmations. **S1-B is the last S1
computation that can still move the demand-side arithmetic, and it does not
depend on S1-A's outcome.** It runs the moment M-03 frees the container.

Recommendation for Filip's 09-02 decision: hold the M-04 gate, but re-scope it
against a possibly-failed M-03; run S1-B as the last demand-side measurement
before declaring; and prepare the honest Plan-C language the VC demands, with
the measurement/nanofab byproduct as the real asset. This memo recommends; it
does not decide.

## Sources
S1-A: data/research/agent_reports/simulationist/2026-08-25-s1a-boundary-hunt.md
S1-C3: data/research/agent_reports/simulationist/2026-08-25-s1c3-fell-heisenberg-scrutiny.md
S1-D: data/research/agent_reports/simulationist/2026-08-25-s1d-crossing-chart.md
M-03: data/artifacts/m03/t1_m03_scuff.json, docs/t1-m03-scuff-prereg.md
VC: data/vc/2026-08-25T12:33Z.md, 2026-08-25T15:35Z.md, 2026-08-25T18:36Z.md
Prior: data/research/agent_reports/coordinator/2026-09-02-strategic-memo.md
