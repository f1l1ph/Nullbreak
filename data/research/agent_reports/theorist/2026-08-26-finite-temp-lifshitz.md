---
tags: [t1, theorist, casimir, iridium, floor, finite-temperature, matsubara, lifshitz]
type: agent-report
date: 2026-08-26
task: finite-temperature (Matsubara) Lifshitz — does T = 300 K move the T1 floor quantities?
script: scripts/t1_finite_temp.py (--check = 26 gates P0-P8, PASS, ~15 min; --all ~30 min;
        --replot re-renders the figures from the committed JSON)
core: scripts/lifshitz_ref.py — new lifshitz_E_per_A_T / lifshitz_E_per_A_T0_matsubara
tests: foundry/tests/test_finite_temp_lifshitz.py (11 fast, ~12 s)
artifact: data/artifacts/t1_finite_temp/ (JSON + 2 plots)
inputs: N8 (2026-08-06-floor-volumetric.md), M-03 floor forensics (2026-08-26), P2 (2026-08-25-feibelman-ir.md)
status: delivered — coordinator merges; no frozen doc edited, no number of record moved
---

# Finite-temperature Lifshitz — the T1 floor is thermally immune to 5 significant figures

## §0 Verdict in five lines

1. **At 300 K the T1 floor quantities move by 1 part in 10⁵ or less.** Flat
   bulk-Ir pair: |F(300 K)|/|F(0)| = **1.0000028** (0.7 nm), **1.0000026**
   (1 nm), **0.9999886** (5 nm). N8 stack per-period E_add: **1.0000295**
   (0.7 nm), **1.0000320** (1 nm), **1.0000417** (5 nm).
2. **In the currency of the record that is 1.2e-6 to 1.8e-5 ORDERS.** The
   0.7 nm floor of record, 12.636 orders below 700 kg/m³, becomes 12.63599 —
   a shift **four orders of magnitude smaller than the smallest systematic
   already carried** (±0.11 orders reflection plane, ±0.13 orders Ir ε band).
   **Nothing on the record moves. T is not a lever and not a threat.**
3. **Some ratios exceed 1 (thermal makes |F| very slightly LARGER).** This is
   real, small and fully explained: the shift is the Euler–Maclaurin defect
   of the Matsubara trapezoid, `ΔF = −(ħ ξ₁²/48π²)·I′(0)`, and pin P8
   reproduces the measured shift from `I′(0)` alone to 3 % / 6 % at 0.7/1 nm.
   `I′(0)` is a competition between a positive TM term ∝ 1/s² and a
   **gap-independent negative TE term** (the Drude TE turn-on), so the sign
   of the flat-pair shift **flips between 2.5 and 3.0 nm**. Not a bug — but
   also not a lever: the magnitude never leaves the 1e-5 class.
4. **The nm-gap immunity is graphical and has a crossover.** At 300 K the
   flat-pair deviation runs 2.8e-6 (0.7 nm) → 1.1e-5 (5 nm) → 5.1e-4
   (25 nm) → 0.76 % (100 nm) → 15.6 % (1 µm). T1 works 3–4 decades below
   λ_T/2π = 1.21 µm; the thermal-Casimir literature's regime of interest is
   a different experiment.
5. **Drude-vs-plasma is bounded either way and does not matter here.** The
   repo's model of record is Drude (r_TM(0) = 1, r_TE(0) = 0) and is kept.
   Recomputing the whole scan with the plasma n = 0 prescription gives
   deviations of **3.1e-8 (0.7 nm) / 3.2e-7 (5 nm)** — i.e. the plasma
   branch is *smaller*, and the controversy spans at most the 1e-5 class it
   sits inside.

## §1 What was computed

### 1.1 The finite-T formula

`lifshitz_ref.lifshitz_E_per_A_T(d, eps_fn, T)` evaluates

    F/A(T) = (k_B T / 2π) Σ′_{n≥0} ∫ k dk [ ln(1 − r_TM² e^{−2κd})
                                          + ln(1 − r_TE² e^{−2κd}) ]

at ξ_n = 2π n k_B T/ħ, prime = ½ weight on n = 0. Everything else is the
committed T = 0 routine `lifshitz_E_per_A`: the same Fresnel algebra
(r_TM = (εκ − κ₁)/(εκ + κ₁), r_TE = (κ − κ₁)/(κ + κ₁)), the same log-k
trapezoid **1e4 → 1e12 m⁻¹, 400 points**, the same ε(iξ) model of record
(audit-grade Ir, Drude + 4 oscillators, `lifshitz_ref.EPS["Ir"]`).

Constants: ξ₁(300 K) = **2.4677e14 rad/s**, λ_T = ħc/k_BT = **7.633 µm**.

### 1.2 The n = 0 term

Two routes are implemented and pinned equal:

* `n0_mode="analytic"` — the vacuum k₀ is set to **0** (so κ = k) while the
  *material* term ε k₀² is evaluated at a probe ξ = 1 rad/s;
* `n0_mode="tiny"` — the full algebra at ξ = 1 rad/s.

They agree to **0.00e+00 relative** (P0) for Ir (Drude), SiO₂ (dielectric)
and the plasma variant. The one trap worth recording: **ε k₀² must not be
set to zero blindly.** For Drude ε ~ w_p²/(ξγ) so ε k₀² → 0 and TE dies; for
a *plasma* ε ~ w_p²/ξ² so ε k₀² → w_p²/c² stays finite and TE does **not**
die. Evaluating that single product at the probe is limit-correct for all
three material classes at once; a hard-coded k₀ = 0 would have silently
returned the Drude answer for every model. A test pins it
(`test_n0_plasma_TE_does_not_vanish`).

For Drude the n = 0 term is therefore *exactly* the ideal-metal one,
∫k dk ln(1 − e^{−2kd}) = **−ζ(3)/(4d²)**, reproduced to 4.0e-8 (P0 — that
residual **is** the log-k trapezoid error, a useful independent read on the
grid). It carries 0.73 % (0.7 nm) → 0.96 % (5 nm) → 32 % (1 µm) of the total.

Non-obvious corollary, verified numerically: **in the stack the n = 0 term is
independent of the Ir film thickness.** At ξ → 0 every κ → k, each interface
has r_TM = ±(ε−1)/(ε+1) → ±1, and the Airy sum collapses to
(1 − e^{−2kt})/(1 − e^{−2kt}) = 1 for any t. The stack's n = 0 integrand comes
out as −ζ(3)/(4s²) to 8 significant figures — a 0.52 nm Ir film is a perfect
electrostatic screen.

### 1.3 n_max

ξ_max = 22.5 c/d, where the gap exponential has decayed by e^{−45}
(9.6e18 rad/s at 0.7 nm, comparable to the T = 0 grid's 1e19 ceiling;
n_max ≈ 3.9e4 at 300 K). Doubling ξ_max changes the answer by **0.00e+00**
(P3, flat at 0.7/5 nm and stack at 0.7 nm) — the tail is below double
precision, not merely below 1e-6. The sum is vectorized over n in chunks and
costs 0.2 s (flat) / 7 s (stack) at 0.7 nm.

### 1.4 The T = 0 baseline — why it is recomputed here

**The finite-T sum IS the trapezoidal rule for the T = 0 integral with step
ξ₁.** The effect we are chasing is 1e-5 to 1e-6; the committed T = 0 routines
use *different* quadratures (400-pt log-ξ trapezoid; GL-64) and differ from
the Matsubara pipeline by 5.9e-6 to 7.7e-6 (P5) — the same size as the
signal. Differencing them would have produced a meaningless number.

So every ratio here uses a baseline from the **same pipeline driven to zero
step**: `sub` divides the Matsubara step, and `lifshitz_E_per_A_T0_matsubara`
Richardson-extrapolates the ladder sub = 1, 2, 4, 8, 16. Observed convergence
order **p = 1.89–2.01** (clean, consistent with the leading Euler–Maclaurin
h² term); Richardson residual 1.1e-8 (flat) / 2.2e-7 (stack) relative.
Re-extrapolating from the shorter ladder (1,2,4,8) moves the *deviation* by
2–3 % — that is the numerical uncertainty on every "1 − ratio" quoted below.

### 1.5 The stack

`stack_E_add_xi` is the two-sided TMM of `t1_floor_volumetric` —
[Ir plate(t) | vacuum gap(s)] periods, bottom-up Airy recursion, M = 24
periods, GL-64 in κ — re-expressed with an arbitrary ξ quadrature and
vectorized over ξ. **Fed the Gauss-Legendre nodes of
`lifshitz_twosided_gap`, it returns `e_add` to 0.0e+00 / 1.8e-16 relative**
(P2). Fed Matsubara nodes, it is the finite-T stack.

**BARE stack**: no SRM reflection-plane shift, no tunneling junction medium.
Both are multiplicative corrections on the reflection coefficients at fixed
geometry and are T-independent at leading order, so they cancel in a
T-dependence ratio. **The absolute stack energies in §3 are therefore not the
N8 numbers of record** (which carry both); only the ratios are the deliverable.

Film thickness per gap — the t of record, stated explicitly because the
ratio *does* depend on it (§4.3):

| s (nm) | t/s | t (nm) | source |
|---|---|---|---|
| 0.7 | 0.743 | 0.5201 | N8 §3 / M-03 forensics t\* |
| 1.0 | 0.70  | 0.7000 | interpolated between the two (task spec) |
| 5.0 | 0.597 | 2.9850 | N8 §3 t\* |

## §2 Validation pins (26 gates, all PASS)

| pin | statement | result |
|---|---|---|
| P0 | n = 0 analytic limit == full algebra at ξ = 1 rad/s (Ir, SiO₂) | dev **0.00e+00** (tol 1e-12) |
| P0 | Drude n = 0 term == −ζ(3)/(4d²) | dev **4.04e-08** (tol 1e-6) |
| **P1** | **low-T limit: F(10 K) vs committed `lifshitz_E_per_A`, 5 nm Ir** | **dev 7.8e-06** (tol 0.5 %) |
| P2 | stack machinery + GL nodes == `e_add`, s = 5 nm / 0.7 nm | dev **0.00e+00** / **1.8e-16** |
| P3 | ξ_max tail: doubling the cutoff (flat 5, 0.7 nm; stack 0.7 nm) | dev **0.00e+00** (tol 1e-9) |
| **P4** | **classical limit, ε = 1e8, 5 µm / 20 µm vs −ζ(3)k_BT/(16πd²)** | **0.80 % / 0.021 %** |
| P4 | ideal-metal closed form → PEC at 0.7 nm | dev 1.1e-11 |
| P4 | ideal-metal closed form → −ζ(3)k_BT/(8πd²) at 50 µm | dev 1.6e-16 |
| P5 | Richardson T = 0 limit vs committed routines (flat 0.7/5 nm, stack) | 5.9e-6 / 7.7e-6 / 4.6e-7 |
| P6 | thick-film limit: stack ratio (t = 120 nm) → flat-pair ratio | dev 2.0e-07 |
| P6b | ratio vs M = 12/24 and n_κ = 32/64/96 | 5.9e-8 / 2.0e-9 / 1.1e-10 |
| P7 | F3: |F(T)| within 0.1 % of |F(0)| at every nm gap, F < 0 | max 2.95e-5 |
| P8 | mechanism: measured shift == Euler–Maclaurin defect | 3 % / 6 % / 33 % at 0.7/1/5 nm |

Note on the task's stated P4 target. The pin is written against
**−ζ(3)k_BT/(16πd²)**, which is correct for the ε = 1e8 *dielectric* the task
specifies: a finite ε has r_TE(0) = 0, so only the n = 0 TM mode survives. A
true **ideal metal** (r_TM² = r_TE² = 1 at every n, including n = 0 TE) has
**exactly twice** that classical limit. Both constants are implemented
(`classical_n0_TM`, `classical_ideal_metal`) and the factor 2 between them is
the Drude/plasma split in the classical regime.

Also recorded: **ε = 1e8 is not a good ideal-metal proxy at nm gaps.** Its TE
reflection only switches on above ξ ≈ ck/√ε, a feature narrower than ξ₁ that
the Matsubara sum then under-resolves — an ε = 1e8 "ideal metal" reports a
6.4e-4 thermal deviation at 5 nm, three orders too big. The reference curve
in this report is instead the **exact** ideal-metal free energy, obtained by
doing the κ integral and the n sum analytically:

    F/A = −(k_B T/4πd²) [ ζ(3)/2 + Σ_{m≥1} ( (t/m²)·x_m/(1−x_m)²
                                            + (1/m³)·x_m/(1−x_m) ) ],
    x_m = e^{−mt},  t = 4π d k_B T/(ħ c)

which needs no quadrature at all, converges in ~10³ terms at any T (the
summand → 2/(m⁴t)), and hits **both** analytic limits to 1e-11 / 1e-16.

## §3 The table

Free energy per area, Ir, T = 300 K vs the same-pipeline T = 0 limit.
"Δorders" = |log₁₀(ratio)| — the shift in the currency of the record.

| s (nm) | quantity | t (nm) | \|F(0)\| (J/m²) | \|F(300 K)\| (J/m²) | ratio | 1 − ratio | Δorders |
|---|---|---|---|---|---|---|---|
| 0.7 | flat Ir pair | — | 2.777518e-02 | 2.777526e-02 | **1.0000028036** | −2.804e-06 | 1.22e-06 |
| 0.7 | stack E_add | 0.5201 | 1.945395e-02 | 1.945453e-02 | **1.0000295162** | −2.952e-05 | 1.28e-05 |
| 1.0 | flat Ir pair | — | 1.332290e-02 | 1.332294e-02 | **1.0000026258** | −2.626e-06 | 1.14e-06 |
| 1.0 | stack E_add | 0.7000 | 9.244153e-03 | 9.244449e-03 | **1.0000319838** | −3.198e-05 | 1.39e-05 |
| 5.0 | flat Ir pair | — | 4.129282e-04 | 4.129235e-04 | **0.9999886195** | +1.138e-05 | 4.94e-06 |
| 5.0 | stack E_add | 2.9850 | 3.112065e-04 | 3.112195e-04 | **1.0000416500** | −4.165e-05 | 1.81e-05 |

Numerical uncertainty on every "1 − ratio": **±2–3 %** (short-ladder
re-extrapolation, §1.4). The T = 0 column agrees with the committed routines
to 5.9e-6 (flat) / 4.6e-7 (stack) — cross-quadrature, not a re-derivation of
the record.

Since u = |E_add|/(s+t) at fixed geometry, **the stack u ratio is the E_add
ratio**: u(300 K)/u(0) = 1.0000295 at the 0.7 nm floor.

### 3.1 Free energy vs internal energy

The Matsubara sum is the **free** energy F. The internal energy follows from
the measured power law F(T) = F₀ + aT^q as U = F₀ + a(1−q)T^q, so

    U(T) − F₀ = (1 − q)·(F(T) − F₀).

With the fitted q = 1.99 (stack) and 2.01–2.14 (flat at 0.7/1 nm), U's
deviation has the **opposite sign and essentially the same magnitude**. At
5 nm flat (q = 1.57, near the sign cancellation) it is 0.57× the F deviation.
**Whichever energy the mission arithmetic wants, the answer stays in the 1e-5
class.** The T = 0 energy of record needs no correction at any of these gaps.

### 3.2 The trivial thermal channel, for completeness

The ambient 300 K blackbody energy density is
4σT⁴/c = **6.13e-6 J/m³**, *positive*, and **12.4 orders below** the floor
magnitude 1.4559e7 J/m³ (ratio 4.2e-13). Room temperature does not
contaminate the sign of the floor either.

## §4 Mechanism — why the ratios look the way they do

### 4.1 The shift is a trapezoid defect

Because the Matsubara sum is the trapezoid rule for the T = 0 integral with
step ξ₁, Euler–Maclaurin gives the shift in closed form (I(ξ) = the inner
k-integral, I(∞) = 0):

    ΔF = F(T) − F(0) = −(ħ/4π²)·(ξ₁²/12)·I′(0)   ∝ T².

Pin P8 measures I′(0) by one-sided differences and predicts ΔF:

| s (nm) | I′_TM(0) | I′_TE(0) | predicted ΔF | measured ΔF | ratio |
|---|---|---|---|---|---|
| 0.7 | +6.157 | −0.5855 | −7.553e-08 | −7.787e-08 | 0.97 |
| 1.0 | +3.020 | −0.5853 | −3.301e-08 | −3.498e-08 | 0.94 |
| 5.0 | +0.1225 | −0.5824 | +6.235e-09 | +4.699e-09 | 1.33 |

(units J/m² per rad/s for I′). The measured T-exponents q = 1.99–2.14 confirm
the T² law; the 5 nm mismatch is the subleading Euler–Maclaurin content
becoming visible where the two terms nearly cancel (fitted q = 1.57 there).

### 4.2 TM vs TE, and the sign flip at s ≈ 2.5–3.0 nm

* **I′_TM(0) > 0, scaling as 1/s²** (0.1225 → 3.02 → 6.16 at 5 → 1 → 0.7 nm,
  i.e. exactly ∝ s⁻²). Physically: as ξ rises off zero the Drude ε falls and
  κ grows, so the TM binding weakens. Alone it makes |F| *shrink* with T.
* **I′_TE(0) < 0 and gap-independent** (−0.5824, −0.5853, −0.5855 — it moves
  0.5 % over a factor 7 in gap). Physically: for Drude, r_TE ≈ −1 for
  κ ≲ w_p√(ξ/γ)/c, a window that opens **linearly in ξ** at a wavevector far
  below 1/2s, so the whole effect sits in the κs ≪ 1 corner and depends on
  the gap only logarithmically. Alone it makes |F| *grow* with T.

The competition is the whole story. Measured flat-pair deviations across the
crossover: −7.8e-08 (2.5 nm), +1.45e-06 (3.0), +3.35e-06 (3.5), +5.63e-06
(4.0), +1.138e-05 (5.0) — **the sign flips between 2.5 and 3.0 nm** (leading
EM order alone would put the zero at ≈2.3 nm). Below the crossover 300 K
makes the pair *very slightly* more binding; above it, less.

**F3 discipline on the >1 ratios.** A ratio above 1 means a larger |F| at
300 K, i.e. slightly more negative free energy. It is not an energy source
and not a QI issue: (i) the magnitude is 1e-5, (ii) it is the Drude TE
turn-on, textbook thermal-Casimir behaviour and the same term behind the
known Drude entropy anomaly, (iii) it is *reproduced from I′(0) alone* to 3–6 % at 0.7/1 nm, (iv) it is invariant under every numerical knob tested (k-grid
1e4→1e2 lower cutoff, 400→800 points, ξ cutoff ×2, M = 12/24, n_κ = 32/96 —
all move it by ≤6e-8 absolute in ratio), and (v) the internal energy U flips
the sign back (§3.1). Static Casimir at T > 0 remains a bounded equilibrium
quantity; no extraction, no violation.

### 4.3 The stack ratio depends on the film thickness

All three stack ratios exceed 1 and are ~10× the flat-pair value, because a
thin Ir film loses TM reflectivity with ξ faster than a half-space does
(while, per §1.2, remaining a perfect reflector exactly at ξ = 0) — so
I′_TM(0) is larger and the TE term no longer competes. Measured at s = 5 nm:

| t (nm) | 2.0 | 2.985 (t\*) | 5.0 | 15.0 | 40.0 | 120.0 | flat pair |
|---|---|---|---|---|---|---|---|
| ratio | 1.0000712 | 1.0000417 | 1.0000214 | 1.0000023 | 0.9999929 | 0.9999888 | 0.9999886 |

The t → ∞ limit reproduces the flat-pair ratio to **2.0e-7** (P6) — a limit
pin the naive "the ratio is t-independent" assumption would have hidden. The
practical consequence is nil (the whole column lives in the 1e-5 class), but
the report quotes t explicitly for every row rather than implying invariance.

## §5 The gap scan — where thermal physics actually starts

Flat pair at 300 K, 0.7 nm → 1 µm (plot 2). The plasma-prescription Ir and
the exact ideal metal are carried as references.

| s (nm) | 2πs/λ_T | ratio (Ir, Drude) | ratio (Ir, plasma) | ratio (ideal metal) | n = 0 share |
|---|---|---|---|---|---|
| 0.7 | 5.8e-04 | 1.000002804 | 1.000000031 | 1.000000000 | 0.73 % |
| 1.0 | 8.2e-04 | 1.000002626 | 1.000000046 | 1.000000000 | 0.74 % |
| 2.5 | 2.1e-03 | 1.000000078 | 1.000000132 | 1.000000000 | 0.83 % |
| 5.0 | 4.1e-03 | 0.999988620 | 1.000000321 | 1.000000004 | 0.96 % |
| 10 | 8.2e-03 | 0.999933819 | 1.000000881 | 1.000000031 | 1.20 % |
| 25 | 2.1e-02 | 0.999486604 | 1.000004157 | 1.000000488 | 1.80 % |
| 50 | 4.1e-02 | 0.997873256 | 1.000016199 | 1.000003893 | 2.63 % |
| 100 | 8.2e-02 | 0.992357157 | 1.000074986 | 1.000030907 | 4.11 % |
| 250 | 2.1e-01 | 0.967968784 | 1.000722114 | 1.000471882 | 8.30 % |
| 500 | 4.1e-01 | 0.922286866 | 1.004545571 | 1.003627785 | 15.6 % |
| 1000 | 8.2e-01 | 0.844092143 | 1.029936338 | 1.026665984 | 31.9 % |

Two readings:

* **T1's operating window is 3–4 decades below where this matters.** The
  deviation crosses 1 % only at ~110 nm and 10 % at ~600 nm. λ_T/2π = 1.21 µm.
* **The Drude and plasma branches diverge dramatically above ~25 nm** (0.05 %
  down vs 0.0004 % up at 25 nm; 16 % down vs 3 % up at 1 µm) — that
  divergence is the actual subject of the thermal-Casimir controversy, and it
  is an experiment at hundreds of nm, **not at the T1 floor**, where the two
  prescriptions differ by ≤ 2.8e-6.

## §6 Drude vs plasma — noted, not switched

The repo's ε(iξ) model of record for Ir (and Au) carries a Drude free-carrier
term, so the n = 0 prescription is Drude: r_TM(0) = 1, r_TE(0) = 0. The
plasma prescription (γ → 0) instead keeps ε k₀² → w_p²/c², a finite n = 0 TE
reflection, and up to twice the classical limit. Experiment has not settled
it (the Casimir-less "Drude anomaly": Drude gives a negative entropy for
ideal-lattice metals at T → 0; several precision experiments favour plasma at
hundreds of nm).

**Ruling for this task: the model is not switched.** Drude is the model of
record across N3/N3b/N8/M-03; changing it here would silently fork the
material model. And the decision is unnecessary: the whole spread between the
two prescriptions at the T1 gaps is **2.8e-6 (0.7 nm) to 1.1e-5 (5 nm)** — the
same 1e-5 class as the effect itself, so the conclusion is bounded either way.
`eps_ir_plasma` is implemented in the script for exactly this comparison and
is used for the §5 reference column; it is not exported to the material
registry.

## §7 What this changes on the record

**Nothing.** Explicitly:

* the buildable number (s = t = 5 nm, 3.615e4 J/m³, 15.24 orders) — the stack
  ratio at exactly that geometry is 1.0000214 ⇒ the floor deepens by
  **9.3e-6 orders** (at the unconstrained t\* = 2.985 nm it is 1.0000417 ⇒
  1.8e-5 orders);
* the 0.7 nm physics floor (1.4559e7 J/m³, 12.636 orders, band 12.15–13.00) —
  ratio 1.0000295 ⇒ **1.3e-5 orders deeper** (12.636 → 12.63599), against a ±0.11-order plane
  systematic and a ±0.13-order ε band. Four orders of magnitude below the
  narrowest error bar on the page;
* the Ir/Au and Ir/PEC comparisons, the t\* rules, the tunneling knee — all
  are ratios at fixed gap and shift by less than their own quoted precision.

**Room temperature is closed as a question for T1.** The register entry is:
*static Casimir at nm gaps is a T = 0 problem to 5 significant figures; the
first decimal of a thermal correction appears near 100 nm, two orders of
magnitude away from anything T1 builds.*

F1–F4 clean. F1: no extraction — F is an equilibrium free energy and the
>1 ratios are 1e-5 and sign-flip in U. F2: n/a. F3: the one result that could
read as "too good" (thermal *increasing* |negative energy|) is predicted from
first principles by P8 and is invariant under every numerical knob; it is
reported as physics with its mechanism, not as a lever. F4: no timeline.

## §8 Reproduction

```
python scripts/t1_finite_temp.py --check          # 26 gates, ~15 min
python scripts/t1_finite_temp.py --all --json     # table + scans + plots, ~30 min
python scripts/t1_finite_temp.py --replot         # figures from the committed JSON
pytest foundry/tests/test_finite_temp_lifshitz.py -q -m "not slow"   # 11 fast, ~12 s
```

Artifacts: `data/artifacts/t1_finite_temp/t1_finite_temp.json` (every number
above, plus the full pin ledger), `thermal-correction-vs-T.png` (plot 1:
|1 − |F(T)|/|F(0)|| vs T, log-log, three gaps × {flat, stack}, measured points
with fitted T^q lines extrapolated below 150 K), `thermal-correction-vs-gap.png`
(plot 2: the §5 scan, with λ_T and λ_T/2π marked and open markers where
|F(T)| > |F(0)|).

CPU-only; no Docker, no solver container, no SCUFF-EM. Total ~35 min on one
core.
