---
date: 2026-08-29
work_date: 2026-08-28
task: Q-37 P2 — extended sub-nm gap axis (0.7/0.6/0.5/0.4/0.3 nm) + running
      volumetric exponent p_u(s) audit
type: analysis
tags: [t1, n8, n3b, floor, granularity, tunneling, exponent, f3]
status: done
compute: CPU-only, no Docker, ~50 min wall
inputs: Q-37 (2026-08-27), tunneling-verify (2026-08-27), m03-forensics
        (2026-08-26), N3b (2026-08-06), N8 (2026-08-06)
script: scripts/t1_adhesion_ceiling.py (--check --subnm --json)
artifact: data/artifacts/q37/subnm_floor.json
---

# P2 — the sub-nm axis filled in: the adhesion-ceiling bound HOLDS, and p_u(s) has an interior minimum at 0.47 nm that is 100 % tunneling drag

## §0 Verdict first

1. **The Q-37 conclusion survives the extension, unchanged.** With 0.6 and
   0.4 nm filled in and the exponent audited on a 15-point grid, the 0.7 nm
   floor is still **granularity-limited, not adhesion-limited**, and every
   sub-0.7 row is still a **conditional ceiling**. Nothing on the extended
   axis is achievable, and nothing on it moves the record: **u\*(0.7 nm,
   t\* = 0.5202843 nm) = 1.4559003e7 J/m³ = 12.636 orders, dev 0.00e+00**
   against both the committed Q-37 artifact and the tunneling-verify pin.
   **Central 12.64 / buildable 15.24 UNTOUCHED.**
2. **There IS an anomaly in the exponent, and it is a real feature of the
   model, not a bug: p_u(s) is NON-MONOTONE.** It falls from 2.98 at 1.0 nm
   to a genuine interior minimum **p_u,min = 1.504 at s = 0.469 nm**
   (parabola vertex in ln s; grid minimum 1.505 at 0.475 nm) and then rises
   back to 2.32 at 0.3 nm. One interior turning point, **no sign anomaly**
   (p_u > 0 at every gap — u never stops growing as the gap closes), and the
   whole structure lives in the tunneling drag term.
3. **The softening is entirely tunneling, not van der Waals.** The
   untunneled (SRM-only) exponent is smooth and monotone, 3.006 → 2.698 over
   1.0 → 0.3 nm — i.e. **the naive s^−3 is very nearly right for the
   untunneled stack**. Q-37's s^−1.97 anchor reproduces exactly (0.7 → 0.5
   finite difference = **1.9681**), and the decomposition shows it is bought
   with a drag of p_F = −1.30 at 0.5 nm, not with retardation.
4. **N3b's "growth dies at 0.4–0.7 nm" does NOT transfer to Ir**, as
   tunneling-verify's withdrawal of N3b §3 predicts. On the record path Ir's
   per-area exponent bottoms at **p_E ≈ 1.00 near 0.47 nm** and never goes
   near zero; there is no knee anywhere in [0.3, 1.0] nm. Graded at Ir's
   W = 5.27 eV the >10 % gate now fires at **7 of 15** points (the two new
   gaps add 3 firings, incl. 0.4/cond_wkb at +10.02 %, just over the line).
5. **0.4 nm gets the same grading as 0.3 nm: MODEL-DIAGNOSTIC ONLY.** At
   0.4 nm the gap is **1.47 Ir atomic diameters** — N3b §4's own "≈1.4 = not
   a continuum gap" line — and τ_mid = 8.5e-3 is at the edge of the QCM
   τ ≪ 1 regime. **Do not quote 12.198 (0.4 nm) or 11.948 (0.3 nm) as
   achievable floors.**

## §1 The extended axis (record path, t\* re-optimised per gap)

`t1_floor_volumetric.u_of(s, t, tun="worst", srm=True)`, t\* defined by
du/dt = 0, SRM reflection-plane shift + maximin over 9 tunneling
variant × γ_t rungs. Worst rung is `cond_mid/au_anchor` at **every** gap —
no variant crossover anywhere on the extended axis.

| s (nm) | t\* (nm) | t\* (ML) | s (Ir diam.) | u\* (J/m³) | orders | gain vs 0.7 | F(s) | τ_mid | p_u | p_E,srm | p_F | p_cell |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.70 | 0.5203 | 2.35 | 2.58 | 1.4559e7 | **12.636** | 0 (record) | 0.9373 | 2.47e−4 | 2.503 | 2.394 | −0.465 | 0.574 |
| 0.60 | 0.4861 | 2.19 | 2.21 | 2.0605e7 | 12.485 | +0.151 | 0.8399 | 8.03e−4 | 1.989 | 2.369 | −0.932 | 0.552 |
| 0.50 | 0.4701 | 2.12 | 1.84 | 2.8231e7 | 12.348 | +0.288 | 0.6781 | 2.61e−3 | 1.539 | 2.327 | −1.303 | 0.515 |
| 0.40 | 0.4433 | 2.00 | 1.47 | 3.9898e7 | 12.198 | +0.438 | 0.5077 | 8.48e−3 | 1.679 | 2.281 | −1.076 | 0.474 |
| 0.30 | 0.3696 | 1.67 | 1.10 | 7.0984e7 | 11.948 | +0.688 | 0.3939 | 2.76e−2 | 2.324 | 2.250 | −0.374 | 0.448 |

Report-blocking gates (all PASS): R1 t\*(s) strictly increasing in s; R2
u\*(s) strictly decreasing in s; R3 F(s) strictly increasing in s (the
tunneling charge deepens monotonically toward small s — **no crossover
up-turn on Ir**, consistent with tunneling-verify §7 pin P7); R4 exponent
split identity closes to 7.8e−14; R5 envelope theorem verified against
re-optimised t\* at two gaps (dev 1.3e−4 / 1.7e−4).

Cross-pins, all dev **0.00e+00** at tol 1e−6: u(0.7) and F(0.7) = 0.9373313,
u(0.5) and F(0.5) = 0.6780837, u(0.3) and F(0.3) = 0.3939019 against
tunneling-verify `paths.P_stack`; u(0.6), u(0.8), u(1.0) against the
m03-forensics sub-nm sweep. The 0.4 nm row is new and is now itself a frozen
pin (t\* = 0.44334154 nm, u = 3.9898499e7, stationarity |d ln u/d ln t| =
8.0e−5).

## §2 p_u(s) — the exponent audit

### 2.1 Definition and why it is trustworthy

p_u(s) = −d ln u\*/d ln s along the **envelope** u\*(s) = u(s, t\*(s)).
Because t\* is defined by ∂u/∂t = 0, the envelope theorem gives
du\*/ds = ∂u/∂s|_{t=t\*}, so the local exponent is taken at **fixed
t = t\***, which avoids differentiating the golden-section optimiser
(xatol 1e−3 in ln t). Gate R5 confirms this directly: re-optimising t\* at
s·e^{±0.02} and differentiating the resulting u\* reproduces the fixed-t\*
exponent to 1.3e−4 (0.7 nm) and 1.7e−4 (0.4 nm).

### 2.2 Two independent estimators agree

**Adjacent-grid finite differences** (t\* re-optimised at both ends — the
Q-37 estimator):

| interval | p_u | gain (orders) |
|---|---|---|
| 0.70 → 0.60 | 2.2531 | +0.1508 |
| 0.60 → 0.50 | 1.7272 | +0.1368 |
| 0.50 → 0.40 | **1.5502** | +0.1502 |
| 0.40 → 0.30 | 2.0026 | +0.2502 |
| 0.70 → 0.50 (Q-37 anchor) | **1.9681** | +0.2876 |

The 0.7 → 0.5 value reproduces Q-37 §1's published **s^−1.97** to 4 d.p.
(cross-pin PASS). The interval exponents are **non-monotone** with the
minimum in 0.50 → 0.40, i.e. the coarse axis alone already shows the
inflection.

**Local (fixed-t\*) exponents, 15-point dense grid** — s = 0.30, 0.325,
0.35, 0.375, 0.40, 0.425, 0.45, 0.475, 0.50, 0.55, 0.60, 0.65, 0.70, 0.80,
1.00 nm:

| s (nm) | 1.00 | 0.80 | 0.70 | 0.65 | 0.60 | 0.55 | 0.50 | 0.475 | 0.45 | 0.425 | 0.40 | 0.375 | 0.35 | 0.325 | 0.30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| p_u | 2.982 | 2.801 | 2.503 | 2.267 | 1.989 | 1.720 | 1.539 | **1.505** | 1.517 | 1.576 | 1.679 | 1.817 | 1.979 | 2.153 | 2.324 |
| p_F | −0.024 | −0.189 | −0.465 | −0.682 | −0.932 | −1.165 | −1.303 | **−1.314** | −1.279 | −1.199 | −1.076 | −0.920 | −0.742 | −0.556 | −0.374 |
| p_u (SRM only) | 3.006 | 2.990 | 2.968 | 2.949 | 2.921 | 2.885 | 2.842 | 2.819 | 2.797 | 2.775 | 2.755 | 2.737 | 2.722 | 2.709 | 2.698 |

### 2.3 Findings

- **Inflection: YES, one interior minimum.** p_u,min = 1.5037 at
  **s = 0.4685 nm** (parabola vertex through the bracketing triple in ln s);
  grid minimum 1.5053 at 0.475 nm. Exactly one interior turning point over
  [0.3, 1.0] nm.
- **Sign anomaly: NONE.** p_u > 0 at all 15 gaps. u\* grows monotonically as
  the gap closes across the whole axis; the growth never dies. The per-area
  exponent p_E = p_u − p_cell bottoms at **≈ 1.00 at 0.475 nm** (1.024 at
  0.5, 1.204 at 0.4, 1.876 at 0.3) — a factor ~1 away from the zero-crossing
  that would constitute a knee.
- **Non-monotonicity: YES, and it is the drag term.** The decomposition is
  exact (u = |E|/((s+t)·1 nm) ⇒ p_u = p_E,srm + p_F + p_cell, residual
  7.8e−14):
  - **p_E,srm** (untunneled Casimir/vdW growth) is smooth and monotone,
    2.417 → 2.250 over 1.0 → 0.3 nm — the physically expected gentle
    non-retarded softening;
  - **p_cell** = s/(s+t\*) (cell-shrink gain) is smooth and monotone,
    0.589 → 0.448;
  - **p_F = −d ln F/d ln s** (tunneling drag) is the ONLY non-monotone term,
    with its own minimum **−1.314 at 0.475 nm** — the same gap, to the grid
    step, as the p_u minimum.
  So the untunneled envelope obeys **u ∝ s^−2.70…−3.01** — the naive s^−3 is
  essentially correct — and every departure from it, including Q-37's
  s^−1.97 and the inflection below 0.5 nm, is bought by the QCM junction.
- **Mechanism.** F(s) is a sigmoid in ln s: F → 1 at large gaps and flattens
  toward a floor at small gaps as the junction plasma saturates. The steepest
  log-log slope of a sigmoid is at its inflection, here ≈ 0.47 nm; below it
  the drag *relaxes* and p_u climbs back toward the untunneled 2.7.
- **The recovery below 0.47 nm is a systematic, not headroom.** It is
  produced by the junction model saturating — the same free-carrier
  saturation m03-forensics flagged as a constant ×0.40 haircut below 0.2 nm,
  visibly setting in already at 0.3–0.4 nm here (F falls only 0.508 → 0.394
  over 0.4 → 0.3 nm, against 0.678 → 0.508 over 0.5 → 0.4 nm). It sits
  entirely inside the model-diagnostic zone of §4. **Labelled as a
  model-scope artifact; no |E| claim is derived from it.**
- **Consequence for extrapolation.** A naive s^−3 from the record to 0.3 nm
  would promise **+1.104 orders**; the actual corrected value is **+0.688**.
  Even the inflection's "recovery" does not restore the naive scaling.

## §3 N3b cross-check (primary grading: Ir's W = 5.27 eV)

Graded per the tunneling-verify ruling: **primary = (b)**, N3b's own code
path re-evaluated at Ir's work function, on the flat SRM primary path with
N3b's own γ_t = 5.32e13 (`au_anchor` rung); **N3b's literal Au numbers
(W = 5.10 eV) are context only.** This is mandatory here: N3b §3's
"tunneling parameters are baseline-independent / same knee location" is
**WITHDRAWN on record** (tunneling-verify §5 — on N3b's own code the
cond/WKB knee is s\* = 0.40 nm for Drude-Au but does not exist at all down to
0.25 nm for KK-Au), and the record charges **Ir's own** tunneling.

| s (nm) | variant | F_Ir | (b) N3b @ Ir W | dev (b) | (a) Au literal | gate |
|---|---|---|---|---|---|---|
| 0.70 | cond/WKB | 1.0000 | 0.9998 | +0.0 % | 0.9998 | ok |
| 0.70 | dens/WKB | 1.0000 | 0.9999 | +0.0 % | 0.9999 | ok |
| 0.70 | cond/mid | 0.9442 | 0.7780 | +21.4 % | 0.7552 | **FIRED** |
| **0.60** | cond/WKB | 0.9998 | 0.9984 | +0.1 % | 0.9981 | ok |
| **0.60** | dens/WKB | 1.0000 | 0.9994 | +0.1 % | 0.9993 | ok |
| **0.60** | cond/mid | 0.8544 | 0.5049 | **+69.2 %** | 0.4743 | **FIRED** |
| 0.50 | cond/WKB | 0.9979 | 0.9861 | +1.2 % | 0.9836 | ok |
| 0.50 | dens/WKB | 0.9997 | 0.9964 | +0.3 % | 0.9959 | ok |
| 0.50 | cond/mid | 0.6936 | 0.2235 | +210.3 % | 0.2112 | **FIRED** |
| **0.40** | cond/WKB | 0.9797 | 0.8905 | **+10.0 %** | 0.8766 \* | **FIRED** |
| **0.40** | dens/WKB | 0.9983 | 0.9845 | +1.4 % | 0.9832 \* | ok |
| **0.40** | cond/mid | 0.5205 | 0.2737 | **+90.2 %** | 0.2849 \* | **FIRED** |
| 0.30 | cond/WKB | 0.8469 | 0.4517 | +87.5 % | 0.4247 \* | **FIRED** |
| 0.30 | dens/WKB | 0.9918 | 0.9479 | +4.6 % | 0.9450 \* | ok |
| 0.30 | cond/mid | 0.4310 | 0.6424 | −32.9 % | 0.6526 \* | **FIRED** |

(Bold rows are new; \* = N3b's own §4 adhesion-crossover flag. The 0.7 / 0.5 /
0.3 rows reproduce tunneling-verify §4 exactly.)

**Gate fires at 7 of 15 points**, up from 4 of 9 — the two new gaps
contribute 3 firings. Direction unchanged: at every firing point except
0.3/cond-mid (an N3b row N3b itself flags as crossover-contaminated), **Ir
suppresses LESS than N3b's Au model predicts**, i.e. the Au table
over-charges the penalty. The new 0.4/cond_WKB point lands at **+10.02 %**, just
over the 10 % line, and it is the interesting one: N3b's Drude-Au cond/WKB curve
**dies** at s\* = 0.38–0.40 nm (running exponent crossing zero between 0.40
and 0.35 nm), whereas the same variant on Ir is still at F = 0.980 there and
Ir's envelope exponent is **p_u = +1.68 and RISING**.

**Conclusion of the cross-check: N3b's "growth dies at 0.4–0.7 nm" is a
Drude-Au statement and does not describe iridium.** The mechanism is the one
already on record (tunneling-verify §5): Ir's bound background ε_b(0) = 76.0
against Drude-Au's 1.0 gives the plate a large surface admittance, so the
junction's perturbation to r_TM is small — **iridium is hard to short**.
Nothing here re-opens or amends the withdrawn N3b §3 sentence; it stays
withdrawn, and this run supplies two more gaps of evidence in the same
direction. N3b §2's Au table and its Au conclusions are untouched.

## §4 Granularity grading — every gap, explicitly

Two independent axes are kept separate. **Model validity** uses N3b §4's own
line (~2.4 atomic diameters "marginal but meaningful", ~1.4 "not a continuum
gap") plus tunneling-verify §6's τ_mid ≳ 1e−2 QCM-scope limit.
**Buildability** (t\* vs the 3 ML continuity floor / Q-31 percolation) is a
separate flag that fires on the record row too — it is exactly why the
buildable number is 15.24 and not 12.64, and it does **not** make the record
model-diagnostic.

| s (nm) | Ir atomic diameters | t\* (ML) | τ_mid | grade |
|---|---|---|---|---|
| 0.70 | 2.58 | 2.35 | 2.47e−4 | record row (continuum marginal); buildability flag: 2.35 ML < 3 ML |
| 0.60 | 2.21 | 2.19 | 8.03e−4 | **CONDITIONAL CEILING** (continuum marginal); 2.19 ML < 3 ML |
| 0.50 | 1.84 | 2.12 | 2.61e−3 | **CONDITIONAL CEILING** (sub-continuum, < 2 diameters, granularity-blocked); 2.12 ML < 3 ML |
| 0.40 | **1.47** | 2.00 | 8.48e−3 | **MODEL-DIAGNOSTIC ONLY** — 1.47 diameters is N3b §4's "not a continuum gap"; τ at the QCM edge; 2.00 ML < 3 ML |
| 0.30 | 1.10 | 1.67 | 2.76e−2 | **MODEL-DIAGNOSTIC ONLY** — 1.10 diameters; τ_mid = 2.8e−2 leaves the QCM τ ≪ 1 regime; 1.67 ML < 3 ML |

**0.4 nm is graded exactly like 0.3 nm.** A 0.4 nm vacuum gap between Ir
surfaces is 1.47 nearest-neighbour distances wide: there is no continuum
"gap" there, the Lifshitz kernel is being quoted outside its validity, and
the optimal film has fallen to exactly 2.00 ML. **Do not quote 12.198 orders
(0.4 nm) or 11.948 (0.3 nm) as achievable floors.** 0.6 nm and 0.5 nm remain
conditional ceilings in the Q-34/Q-37 sense — real on paper, conditional on a
gap that cannot exist as a continuum, never headroom.

The premise-level ruling is unchanged and now better supported: **the 0.7 nm
floor is granularity-limited, not adhesion-limited.** Nothing on the extended
axis is an adhesion-limited quantity; the three binding constraints (atomic
granularity, film continuity, model scope) all tighten monotonically as s
falls, and they bind before any tunneling knee does — indeed there is no
tunneling knee for Ir at all.

## §5 Does the adhesion-ceiling bound hold on the extended axis? — YES

- The bound's *shape* is confirmed: gains are strictly diminishing per
  nanometre in the region that matters (2.25 → 1.73 → 1.55 over
  0.7 → 0.6 → 0.5 → 0.4), and the total 0.7 → 0.3 nm gain is +0.688 orders,
  **below the naive s^−3 promise of +1.104** and far below the 0.5-order
  escalation bar per *useful* (non-model-diagnostic) gap: the best
  non-model-diagnostic row, 0.5 nm, is +0.288 and 0.6 nm is +0.151.
- The bound's *premise* is confirmed: the constraint that binds at every gap
  is granularity/continuity, never adhesion, and the two new gaps make that
  sharper, not weaker (0.4 nm fails N3b's own continuum line).
- The one new structural feature, the p_u inflection at 0.469 nm, sits at the
  boundary of and below the sub-continuum line, and its "recovery" branch is
  a junction-saturation systematic. It changes no verdict and yields no
  headroom.
- **Central 12.64 / buildable 15.24 UNTOUCHED. No frozen doc edited
  (N3b, N8, Q-37, lever-roadmap, tunneling-verify all read-only). No
  withdrawn claim revived.**

## §6 F1–F4 audit

Static T = 0 equilibrium Casimir throughout — no sampling time, no
worldline, **no QI claim**; Ford–Roman does not apply to a static
equilibrium configuration and none is invoked. **F1**: nothing is extracted;
every number is an equilibrium energy density of a fixed configuration.
**F2**: no thrust. **F4**: no timeline. **F3**: the maximum over the 15 gaps
of the **worst-rung** F (maximin over the 9 variant × γ_t rungs) is
**0.99788 ≤ 1** (artifact key `f3_audit.max_F`), and the per-rung direction
gate is enforced separately by pins P4 (0.5 nm) and **P9 (the new 0.4 and
0.3 nm gaps)**: all 9 rungs individually SUPPRESS at each. Zero
|E|-increasing points anywhere, so no anomaly to adjudicate. The only |E|-increasing lever in this report is closing the gap
itself, and every sub-0.7 row is explicitly graded **conditional ceiling**
(0.6, 0.5) or **model-diagnostic only** (0.4, 0.3) — **not headroom, not a
floor, do not relay as achievable.** The p_u recovery below 0.47 nm is
labelled a model-scope systematic, not a discovery.

## §7 Reproduce

    python scripts/t1_adhesion_ceiling.py --check            # 24 pins, ~30 s
    python scripts/t1_adhesion_ceiling.py --check --subnm --json   # ~35 min
    pytest foundry/tests/ -q -m "not slow"                   # 109 passed

`--check` covers the original 15 Q-37 pin lines plus P7 (tunneling-verify
P_stack cross-pins at 0.7/0.5/0.3, u and F, all dev 0.00e+00), P8 (the new
0.4 nm value pin + du/dt = 0 stationarity) and P9 (F3 direction gate at the
new gaps). `S_GRID_NM` and `data/artifacts/q37/adhesion_ceiling.json` are
untouched; `--subnm` writes only `data/artifacts/q37/subnm_floor.json`.
