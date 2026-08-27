---
date: 2026-08-27
task: Ir/vacuum tunneling-suppression verification vs N3b WKB (0.3 / 0.5 / 0.7 nm)
type: verification
tags: [t1, n3b, n8, floor, tunneling, iridium, f3]
status: done
compute: CPU-only, no Docker
inputs: N3b (2026-08-06-tunneling-floor.md), N8 (2026-08-06-floor-volumetric.md),
        m03-forensics (2026-08-26), Q-37 adhesion (2026-08-27)
script: scripts/t1_tunneling_verify.py
artifact: data/artifacts/tunneling_verify/t1_tunneling_verify.json
---

# Ir tunneling suppression at 0.3 / 0.5 / 0.7 nm — the >10 % gate FIRES, the floor does NOT move

## §0 Falsifier verdict — **NOT FIRED. No escalation.**

The corrected floor is **12.636 orders**, inside the escalation band
[12.5, 13.0]. The record value reproduces **bit-exactly**:
u\*(0.7 nm, t\* = 0.5202693 nm) = **1.4559003e7 J/m³**, identical to the
committed Q-37 artifact to 0 ulp (pin P1, tol 1e-6, dev 0.00e+00).

**F3: PASS.** Max F over 3 gaps × 12 rungs × 2 flat paths = 0.999999305 ≤ 1.
Every tunneling variant SUPPRESSES at every gap tested. No |E|-increasing
point anywhere, so the sub-0.25 nm crossover caveat never has to be invoked
for Ir in this window.

## §1 Verdict in one line

The >10 % gate **fires at 4 of 9 graded points** — but it fires because
**N3b's suppression table is Au-specific and does not transfer to Ir**, not
because the N8 floor mis-charged anything. The record path already charges
Ir's own worst-variant tunneling (`u_of(s, t, tun="worst", srm=True)`), so
"recompute with the corrected tunneling" **reproduces the record exactly**.
The central 12.64 orders does not move; nor does the buildable 15.24, which
this path does not touch.

The deviation is also fully explained: it is **the plate's bound (interband)
background**, not the barrier. Swapping the *junction* to N3b's own Au
junction inside the Ir stack is worth **+0.004 orders**; swapping the *plate*
is worth 21 % of F. See §5.

## §2 Verify-briefs corrections (on record)

1. **Brief said "§3–4"; the WKB suppression table is N3b §2.** Confirmed —
   §3 is sensitivities (W_eff image force, KK baseline, γ_t), §4 is the
   adhesion crossover. The dispatch already flagged this; recorded here as
   accepted.
2. **Grading ruling (dispatch left it to me, took the recommended default).**
   Graded primarily against **(b)** — N3b's WKB *model* re-evaluated with Ir's
   parameter — implemented as N3b's own code path (`E_srm_tun`, Au SRM plate
   optics, N3b's γ_t = 5.32e13) run at Ir's work function W = 5.27 eV. Reason:
   that is precisely the physics claim under test (N3b §3: "same knee
   location — tunneling parameters are baseline-independent"), and it makes
   the gate non-circular: any residual deviation is attributable *only* to
   the plate/junction optics that N3b asserted were irrelevant. **(a)** —
   N3b §2's literal Au numbers (W = 5.10 eV) — is reported alongside as
   context. The two differ by ≤ 3 percentage points in F, so the choice of
   grading does not change which points fire.
3. **γ_t is matched, not free.** N3b used γ_t = 5.32e13 (Au's Drude γ). Ir's
   bracket contains that value exactly as the `au_anchor` rung, so the
   headline comparison rows are apples-to-apples in γ_t; the `film`/`bulk`
   rungs are Ir's own bracket and are reported separately (§3).
4. **Convention pin.** The dispatch's F ("SRM charged in both numerator and
   denominator") is *not* the convention of m03-forensics §3.2, whose
   published "supp" divides by an un-shifted E_vac and so charges SRM to the
   tunneling column only. Both are reported; the difference is 1.8 % at
   0.7 nm. Pin P3 reproduces forensics **in its own convention** so the
   cross-pin is exact.

## §3 The suppression factors — F(s) = |E_tun| / |E_SRM-only|

### 3.1 Primary path (flat Ir SRM half-spaces + QCM junction; N3b §2 construction with the Ir plate)

| s (nm) | E_SRM (J/m²) | τ_wkb | τ_mid | cond/WKB | dens/WKB | cond/mid | dens/mid | **WORST** |
|---|---|---|---|---|---|---|---|---|
| 0.70 | 2.7273e-2 | 7.078e-8 | 2.660e-4 | 1.0000 | 1.0000 | 0.9442 | 0.9968 | **0.9442** |
| 0.50 | 5.3877e-2 | 7.813e-6 | 2.795e-3 | 0.9979 | 0.9997 | 0.6936 | 0.9843 | **0.6936** |
| 0.30 | 1.4981e-1 | 8.623e-4 | 2.937e-2 | 0.8469 | 0.9918 | 0.4310 | 0.9237 | **0.4310** |

F columns at γ_t = au_anchor (N3b's own value). Worst rung is
**cond_mid/au_anchor at all three gaps** — no variant crossover, consistent
with Q-37 §4. Full 12-rung γ_t spread (the Ir-specific bracket):

| s (nm) | cond/mid film → bulk → au | cond/WKB film → bulk → au |
|---|---|---|
| 0.70 | 0.9899 → 0.9600 → 0.9442 | 1.0000 → 1.0000 → 1.0000 |
| 0.50 | 0.9128 → 0.7504 → 0.6936 | 0.9997 → 0.9985 → 0.9979 |
| 0.30 | 0.6070 → 0.4477 → 0.4310 | 0.9671 → 0.8845 → 0.8469 |

### 3.2 The other two paths (same physics, different observable)

| s (nm) | P_srm (flat, true SRM r's) | P_shift (flat, SRM as rigid shift) | P_shift in forensics convention | **P_stack (record path, at t\*)** |
|---|---|---|---|---|
| 0.70 | 0.9442 | 0.9567 | 0.9395 (pub. 0.940 ✓) | **0.9373** |
| 0.50 | 0.6936 | 0.7531 | 0.7353 (pub. 0.735 ✓) | **0.6781** |
| 0.30 | 0.4310 | 0.4733 | 0.4569 (pub. 0.457 ✓) | **0.3939** |

P_stack at 0.7 / 0.5 nm reproduces the Q-37 artifact bit-exactly
(0.9373306312707093 / 0.6781098914106556, dev 0.00e+00). The 0.3 nm stack
row (t\* = 0.3697 nm = 1.67 ML, t\*/s = 1.23, u = 7.098e7 J/m³ = 11.948
orders) is **new and MODEL-DIAGNOSTIC ONLY** — see §6.

**All three paths agree on direction, ordering and magnitude to ≤ 4 %**, and
all are monotone: the tunneling charge deepens as the gap closes, −6.3 % →
−32.2 % → −60.6 % on the record path over 0.7 → 0.5 → 0.3 nm. The 0.7/0.5
numbers match Q-37 §4's committed −6.3 % / −32.2 % exactly.

## §4 Grading vs N3b's WKB prediction — the gate

| s (nm) | variant | F_Ir | (b) N3b model @ Ir W | dev (b) | (a) N3b §2 literal Au | dev (a) | gate (b) |
|---|---|---|---|---|---|---|---|
| 0.70 | cond/WKB | 1.0000 | 0.9998 | +0.0 % | 0.9998 | +0.0 % | ok |
| 0.70 | dens/WKB | 1.0000 | 0.9999 | +0.0 % | 0.9999 | +0.0 % | ok |
| 0.70 | cond/mid | 0.9442 | 0.7780 | **+21.4 %** | 0.7552 | +25.0 % | **FIRED** |
| 0.50 | cond/WKB | 0.9979 | 0.9861 | +1.2 % | 0.9836 | +1.5 % | ok |
| 0.50 | dens/WKB | 0.9997 | 0.9964 | +0.3 % | 0.9959 | +0.4 % | ok |
| 0.50 | cond/mid | 0.6936 | 0.2235 | **+210.3 %** | 0.2112 | +228.4 % | **FIRED** |
| 0.30 | cond/WKB | 0.8469 | 0.4517 | **+87.5 %** | 0.4247 \* | +99.4 % | **FIRED** |
| 0.30 | dens/WKB | 0.9918 | 0.9479 | +4.6 % | 0.9450 \* | +5.0 % | ok |
| 0.30 | cond/mid | 0.4310 | 0.6424 | **−32.9 %** | 0.6526 \* | −34.0 % | **FIRED** |

(\* = the N3b Au reference row carries N3b's own §4 adhesion-crossover flag.)

**Gate: FIRED at 4 of 9 points** — every cond/mid point, plus cond/WKB at
0.3 nm. Both gradings agree on which points fire; (a) and (b) differ by
1.0–3.0 percentage points of F, i.e. the W = 5.10 → 5.27 eV barrier transport
(κ_t 1.1569e10 → 1.1760e10 m⁻¹, +1.65 %) accounts for **almost none** of the
deviation.

**Direction:** at every firing point except 0.3/cond-mid, Ir suppresses
**LESS** than N3b's Au model predicts, i.e. the Au table would have *over*-charged
the tunneling penalty. The one sign flip (0.3 nm cond/mid) is against an
N3b row that N3b itself flags as crossover-contaminated (Au's F there has
already turned back up: 0.2112 at 0.5 → 0.6526 at 0.3), so it is not a clean
counterexample; Ir's own curve is monotone through that point.

This is not a new direction — it *quantifies* the transferability correction
already on record (m03-forensics §3.2: "N3b's 0.38–0.73 nm bracket is
Au-specific"; N8's own `knee()` docstring says the same). What is new is the
size, the per-variant table, and the mechanism (§5).

## §5 Why the gate fires: the plate, not the barrier

Holding the junction and the barrier fixed (γ_t = 5.32e13, W = 5.27 eV,
conductance variant) and varying **only the plate's bound-electron
background** ε_b(iξ→0):

| s (nm) | mode | Drude-Au (ε_b = 1) | KK-Au (ε_b = 8.16) | **Ir (ε_b = 76.0)** |
|---|---|---|---|---|
| 0.70 | WKB | 0.9998 | 1.0000 | 1.0000 |
| 0.50 | WKB | 0.9861 | 0.9967 | 0.9979 |
| 0.30 | WKB | 0.4517 | 0.8076 | **0.8469** |
| 0.70 | midgap | 0.7780 | 0.9279 | **0.9442** |
| 0.50 | midgap | 0.2235 | 0.6513 | **0.6936** |
| 0.30 | midgap | 0.6424 † | 0.4826 | 0.4310 |

† crossover-contaminated (N3b §2/§4). **All five clean cells are monotone in
ε_b(0).**

Mechanism: the junction medium acts through
r_TM = (κ₃/ε₃ − z_p)/(κ₃/ε₃ + z_p). A plate that is already strongly
polarizable in the low-/mid-ξ band the junction plasma can short has a large
surface admittance z_p, so the junction's perturbation to r_TM is small. Ir's
interband background is ε_b(0) = 76.0 against Drude-Au's 1.0 — a factor 76 in
exactly the band the QCM junction operates in. **Iridium is hard to short.**

**This falsifies N3b §3's baseline-independence sentence on N3b's own code.**
N3b §3 states "Same knee location (tunneling parameters are
baseline-independent)". Re-running N3b's cond/WKB curve on its two Au
baselines over s ∈ [0.6, 0.25] nm:

- **Drude-Au: s\* = 0.40 nm** (reproduces N3b §2's 0.38 to one grid step).
- **KK-Au: no knee at all** down to 0.25 nm — |E| still growing monotonically
  (3.62e-2 → 1.29e-1 J/m²).

The two Au baselines do not share a knee, so the claim fails before iridium
is even introduced. Correction for the record: **N3b's knee bracket
(s\* = 0.38–0.73 nm) is specific to the Drude-Au baseline**, not to the
tunneling model. Everything N3b built on top of it for *Au* stands (its §2
table reproduces to 4 d.p., pin P4); only the transferability sentence in §3
is withdrawn. This also explains m03-forensics' "Ir never turns over" as a
*general* ε_b effect rather than an iridium quirk.

## §6 Does the floor move? — No.

The record path already charges Ir's own worst-variant tunneling, so there is
no correction to apply. Stated exactly, as the dispatch asked:

- **u\*(0.7 nm, t\* = 0.5202693 nm) = 1.4559003e7 J/m³ = 12.636 orders below
  700 kg/m³ — bit-identical to the committed record.** Nothing to revise.
- **Counterfactual** (a real TMM run, not a ratio extrapolation): replace the
  Ir junction with N3b's own Au junction (wp = 1.37e16, γ_t = 5.32e13,
  W = 5.10 eV) inside the Ir stack → u = 1.4425e7 J/m³ = **12.640 orders,
  +0.004**. So the *junction*-side difference between N3b and N8 is worth
  4 millioorders; the entire 21 % F deviation is plate-side, and the plate in
  the floor cell is (correctly) Ir.
- **Sub-0.7 rows are conditional ceilings, not headroom** (Q-37/Q-34
  precedent): 0.5 nm → 12.348 orders, 0.3 nm → 11.948 orders. The 0.3 nm row
  is **model-diagnostic only** on three independent counts — 0.3 nm = **1.10
  Ir atomic diameters** (below the 2-diameter continuum line; 0.5 nm = 1.84,
  0.7 nm = 2.58 are already flagged), t\* = 1.67 ML (far below any measured
  percolation threshold, Q-31), and τ_mid = 2.9e-2 is leaving the QCM's
  τ ≪ 1 regime. **Do not quote 11.95 as a number.**

## §7 F3 and crossover scope

- **F3 gate PASS.** Max F over all gaps × all 12 rungs × both flat paths =
  0.999999305 ≤ 1. Zero |E|-increasing points. Pin P5 enforces this and
  refuses to print numbers on failure.
- **Crossover status at 0.3 nm — Ir is NOT in it.** Ir's worst-rung F is
  strictly monotone decreasing over 1.0 → 0.7 → 0.5 → 0.4 → 0.3 → 0.25 nm
  (pin P7). The Au 0.3 nm cells *are* crossover-flagged, which is why the
  N3b comparison at that gap changes sign; Ir's does not. The
  m03-forensics model-scope caveat (free-carrier junction saturating at a
  constant ×0.40 haircut) applies **below 0.2 nm** and does not reach 0.3 nm
  — but 0.3 nm is excluded anyway by granularity (§6), which binds first.
- Static T = 0 equilibrium Casimir throughout. No sampling time, no QI claim,
  no extraction (F1), no thrust (F2), no timeline (F4).

## §8 Pin battery (all PASS, `--check`, ~43 s)

| pin | what |
|---|---|
| P1 | N8 record: u(0.7, 0.5202693) = 1.4559003e7 J/m³ and 12.635630 orders, dev 0.00e+00 |
| P2 | Q-37 artifact: F_stack(0.7) = 0.9373306312707093, F_stack(0.5) = 0.6781098914106556, u(0.5) = 2.8231266e7 — all dev 0.00e+00; worst rung cond_mid/au_anchor at both |
| P3 | m03-forensics §3.2 Ir table (0.7/0.5/0.3/0.2 nm) — E_vac, E_worst and supp all reproduced in forensics' own convention, worst dev 8.4e-4 |
| P4 | N3b §2 Au table reproduces from N3b's own code (9 cells, worst dev 6.8e-5) |
| P5 | F3 direction: max F ≤ 1 over 3 gaps × 9 rungs × 2 paths |
| P6 | τ → 0 reduction is variant-independent and bit-exact (dev 0.00e+00) |
| P7 | F monotone decreasing 1.0 → 0.25 nm (no crossover up-turn) |

## §9 Consequences

1. **12.636 orders stands, unchanged and now independently re-derived** from a
   second script against the committed artifact at 1e-6 tolerance.
2. **N3b §3's baseline-independence sentence is withdrawn** (§5). N3b §2's Au
   table and its Au conclusions are unaffected. Any future use of N3b's
   suppression numbers for a *non-Au* material must re-run the junction
   against that material's own ε — a factor-of-3 error in F is available at
   0.5 nm if the Au table is copied.
3. **Nothing to fund, nothing to escalate.** The lever the gate exposes runs
   the wrong way for the mission: Ir suppresses *less* than Au, which is
   already banked in the record.
4. Follow-up worth one line in the queue, not a task: the ε_b(0) → F monotone
   trend in §5 is a cheap **material-screening heuristic** — high-interband
   metals resist gap-shorting — but it cannot buy orders (all F ≤ 1 by
   construction; the best case is F → 1, worth at most +0.03 orders vs the
   record's 0.9373).

## Reproduce

    python scripts/t1_tunneling_verify.py --check      # ~43 s, 25 pins
    python scripts/t1_tunneling_verify.py --all --json # ~2.6 min
    pytest foundry/tests/ -q -m "not slow"             # 109 passed
