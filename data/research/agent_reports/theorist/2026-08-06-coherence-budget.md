# N6 — Driven-cavity coherence budget (Q-8), 2026-08-06

Task: Q-8 (`.claude/TASK_QUEUE.md`), the first open question of
`data/research/agent_reports/theorist/2026-08-06-driven-redistribution.md` §8:
*"crossover Q at which the coherent dip survives contact with the bath for n
drive periods."*  CPU-only, no Docker.  Engine:
`scripts/t1_driven_redistribution.py` (N6 block); tests:
`surrogate/tests/test_n6_coherence_budget.py` (18 fast, ~21 s); artifacts:
`data/artifacts/n6/`.

N5 established that a driven (Floquet) cavity vacuum holds a period-averaged
local energy density BELOW the static Casimir baseline outside the modulated
slab — indefinitely if lossless, and that for any κ > 0 the t → ∞ steady state
is drive-heated and buries it.  It never resolved the transient.  This does.

## 0. Verdict

1. **The hold time is exactly computable, and it is NOT the coherence time.**
   Starting from the lossless Floquet vacuum, the period-averaged local
   density at the observation point obeys, to the accuracy of every row
   measured,

   ```
   rho_bar(t) = rho_ss + (rho_F - rho_ss) e^{-kappa t}
   ```

   with `rho_F < 0` the lossless sustained dip and `rho_ss > 0` the
   κ-independent drive-heated floor.  It crosses back above the static
   Casimir baseline at

   ```
   t_hold = ln(1 + r) / kappa ,      r = |rho_F| / rho_ss
   n_hold = floor( ln(1+r) / (kappa T_d) + 1/2 )   drive periods
          = floor( ln(1+r) * Q_d / (2 pi) + 1/2 ) ,   Q_d = omega_d / kappa
   ```

   **Measured against this law over four decades of Q (9 rows, Q₁ = ω₁/κ from
   1.6e3 to 2e7): every row agrees to ≤ 1 drive period** — 1/3/10/31/104/312/
   1041/3123/10411 measured vs 1.33/3.62/10.91/31.72/104.58/312.73/1041.27/
   3122.80/10408.05 predicted.  All rows pass the physicality and E ≥ 0 gates.

2. **The correction factor is `ln(1+r) ≈ r`, and r is a hardware number, not
   a constant.**  N5's reading — "the hold time is the coherence time ~Q drive
   cycles" — is the *upper envelope*, reached only when the modulated region
   is as sharp as the drive bandwidth allows.  At N5's default geometry
   (Gaussian slab w = 0.08 L, bandwidth Ω_c = 10 ω₁) **r = 0.0107**, so the
   dip survives **1.07 % of the coherence time**: `n_hold = 5.20e-4 · Q₁`.
   Over the scanned family r ∈ [0.0016, 1.22]; it is **exactly independent of
   drive depth δ₀** (0.01075/0.01070/0.01069/0.01070 at δ₀ = 0.05/0.1/0.2/0.3
   — both ρ_F and ρ_ss are clean O(δ₀²)), weakly dependent on drive frequency,
   and strongly dependent on how sharply the drive is structured in space —
   which is the same axis the modulation bandwidth controls.  **r carries a
   large hardware systematic: ±20 % on Ω_c moves it by ×25 at the default
   geometry** (§4.3).  The law is exact; the prefactor must be computed per
   device.  The one robust bound: nothing measured held longer than the naive
   coherence time 1/κ (that needs r > e − 1 = 1.72; max measured r = 1.22).

3. **N5's "any κ > 0 buries it (tested to Q ≈ 1600)" is now explained
   quantitatively, not just observed.**  At Q₁ = 1600 the law gives
   n_hold = 1: the dip is gone before the second drive period completes.  The
   crossover Q for surviving *n* periods at the default geometry is
   **Q₁ = 1922 n** (Q_d = 591 n).  N5 simply never went above the n = 1 point.

4. **The heating is a statement about WHICH vacuum the bath is in.**  Replace
   the bare-vacuum T = 0 dissipator D = (κ/2)·1 by D(t) = κ·V_F(t), a bath
   equilibrated with the *dressed* (Floquet) vacuum, and V_F becomes an exact
   steady state — the dip then never decays at all (invariance residual
   1.4e-10 vs state scale 0.5).  No such bath exists for a real cavity:
   nothing modulates the field outside it.  The coherence budget is therefore
   structural, not a modelling artifact — and it is **insensitive to the loss
   model**: switching from uniform loss to ohmic (κ_n ∝ ω_n, constant-Q
   mirrors) moves r by 0.4 % (0.01069 → 0.01065).

5. **F3: CLEAN**, with one correction to N5 on the way (§5).  The applicable
   gates — Gaussian physicality, the exact invariant ∫ρ dx = ⟨:H₀:⟩ ≥ 0, and
   N5's Theorem T2 (the Floquet vacuum lower-bounds the period-averaged local
   density over all Gaussian states) — all pass at every row: the bath can
   only RAISE the local density, never deepen the dip.  The Minkowski-form
   Flanagan diagnostic shows two crossings, neither a violation: a
   Q-independent fast one at σ ≈ 1 L/c from the O(δ₀) instantaneous response
   in the slab's near-field skirt (**this corrects N5 §5's "σ ≳ 15" figure,
   which was measured in the far field — reproduced here to 0.7 %**), and the
   sustained one at σ ≳ 20 L/c, which is now **gated by the coherence budget:
   present at Q₁ ≥ 6e4, absent at Q₁ ≤ 4e4**.  Both are cross-background
   comparisons against the wrong vacuum — the static Casimir baseline itself
   "crosses" the same bound at σ = 1/π = 0.318 L/c, before either of them.

6. **Two numerical pathologies caught by the gates and fixed (§6).**  One of
   them is textbook F3: iterating the damped period map naively (or handing it
   to `solve_discrete_lyapunov`) returns a **negative** drive-heated floor
   below κT_d ≈ 1e-5, diverging as κ → 0 — which reads as *"above Q ≈ 1e6 the
   lossy steady state itself sits below the Casimir baseline forever, and gets
   deeper the higher the Q."*  That is an unbounded sustained negative energy
   density.  It is a cancellation bug, not physics; root-caused and fixed
   (§6.1), after which ρ_ss is constant to 5 significant figures over four
   decades of κ.

7. **For the program: nothing changes for T1, and T2 gets a harder number.**
   The driven route was already closed on magnitude by N5 (O(δ₀²) dressing,
   600–2400× weaker than inserting the same material statically).  N6 adds
   that even the *duration* is worse than N5 assumed by ~2 orders at the
   geometry N5 studied.  The deliverable for T2 mission arithmetic is §7's
   two-line conversion, and the honest headline for it: **a driven cavity
   delivers a finite, Q-linear negative-energy-time budget; the same material
   sitting there statically delivers an unbounded one, 600–2400× deeper.**

## 1. Model and what is new

The physical model is N5's, unchanged: 1+1D massless scalar, Dirichlet on
[0, L], ħ = c = L = 1, static modes f_n = √2 sin(nπx), ω_n = nπ; drive =
Gaussian dielectric slab modulated as ε(x,t) = 1 + δ₀ g(x) sin(ω_d t) with a
UV rolloff c_j = exp(−(ω_j/Ω_c)²) modelling finite modulation bandwidth;
observable ρ(x,t) = ⟨:T₀₀(x):⟩ normal-ordered against the STATIC cavity
vacuum, so ρ < 0 means *below the static Casimir baseline at that point*.
Quantitative runs at N = 40 modes, DOP853, rtol 1e-12, atol 1e-14 (N5
discipline, unchanged); N = 56 agrees to 5 significant figures.

The bath is the standard T = 0 Markovian one, Lindblad operators
L_n = √κ_n a_n in the STATIC mode basis, giving Gaussian dynamics
`dV/dt = M(t)V + V M(t)^T + D`, `M = M_0(t) − diag(κ)/2`, `D = diag(κ)/2`.
With the drive off this relaxes to the bare vacuum exactly (regression test);
with the drive on it heats, which is the physical parametric-plus-loss effect
(the bath keeps resetting modes toward the bare vacuum and the drive keeps
re-squeezing them).

What is new is that the transient is resolved **in closed form** rather than
integrated.  Two structural facts make that possible:

* ρ is affine in V and the one-period map is affine, so
  `V_n = Phi^n V_F (Phi^n)^T + C_n`, `C_n = Σ_{k<n} Phi^k C (Phi^k)^T`;
* for uniform loss `Phi = e^{-κT_d/2} Phi_0` with `Phi_0` the *lossless*
  period map, and `Phi_0 V_F Phi_0^T = V_F` exactly, so the coherent piece is
  a pure exponential `e^{-κ n T_d} V_F` and every other term is bath-fed.

`C_n` is then summed as a geometric series in the eigenbasis of `Phi_0`,
which is what makes arbitrarily high Q reachable (§6.1) — Q₁ = 2e7 needs
10⁴ drive periods of coherent propagation and would be pure accumulated
round-off otherwise.

## 2. Engine validation

| check | result |
|---|---|
| closed form vs direct iteration of the period map, 12 periods, κ = 0.02 | max dev 7.4e-11, **growing monotonically with n** (that residual is the *naive* method's accumulation) |
| closed form vs direct iteration, 40 periods, Q₁ = 6e3, N = 40 | 3.6e-6 — already 5 % of the dip depth: the naive method is unusable past a few tens of periods |
| closed form steady state vs `solve_discrete_lyapunov`, κ = 0.02 | 1e-9 (agree where the Lyapunov solve is still reliable) |
| V(0) = V_F | bit-exact |
| drive-heated floor ρ_ss vs κ, four decades (κT_d 1.28e-2 → 1.02e-6) | 6.8815e-3 → 6.8816e-3, **5 s.f. flat** (N5's non-commuting-limits result, now stable) |
| multipliers of Phi_0 off the unit circle | 1.37e-10 (gated < 1e-8); cond(U) = 1.005; regularization shift 9.8e-11 |
| mode-number convergence, r at the narrow-slab champion | N = 40: 0.20942, N = 56: 0.20945 |
| Gaussian physicality min eig(V + iΩ/2) along every trajectory | ≥ −9.9e-11 (gate −1e-6) |
| exact invariant ∫ρ dx = ⟨:H₀:⟩ along every trajectory | +6.984e-3 > 0 at every sampled period, every Q |
| loss never deepens the dip (monotone burial) | enforced as a test; ρ̄ₙ strictly increasing, ρ̄ₙ ≥ ρ_F |
| single-exponential model `ρ_ss + (ρ_F−ρ_ss)e^{−κt}` vs the measured curve | residual ≤ 3.8 % of \|ρ_F\| at κT_d = 1.28e-2, ≤ 0.1 % at κT_d ≤ 3.4e-4, ≤ 0.03 % at 1.0e-5 |
| dressed-bath invariance (D = κV_F) | residual 1.4e-10 |
| ohmic loss κ_n ∝ ω_n vs uniform | r 0.01065 vs 0.01069 (0.4 %) |

N5's own engine validation (symplecticity, the free-evolution theorem, the DCE
growth-rate anchor, the QuTiP Fock cross-check at 5e-10) is unchanged and
still green — the 11 N5 tests pass against the modified engine.

## 3. The hold-time law

Default geometry (N5's): δ₀ = 0.2, ω_d = 0.3074 ω₁, slab x_c = 0.2,
w = 0.08, Ω_c = 10 ω₁; observation point x₀ = 0.4425 (the deepest sustained
dip outside the slab); ρ_F = −7.3586e-5, ρ_ss = +6.8815e-3, r = 0.010690,
ln(1+r) = 0.010633.

| Q₁ = ω₁/κ | Q_d = ω_d/κ | κT_d | n_hold (measured) | n_hold (law) | t_hold [L/c] | budget [ħ/L] |
|---|---|---|---|---|---|---|
| 1.6e3 | 4.9e2 | 1.28e-2 | 1 | 1.33 | 6.5 | 2.0e-4 |
| 6.0e3 | 1.8e3 | 3.41e-3 | 3 | 3.62 | 20 | 7.5e-4 |
| 2.0e4 | 6.1e3 | 1.02e-3 | 10 | 10.91 | 65 | 2.5e-3 |
| 6.0e4 | 1.8e4 | 3.41e-4 | 31 | 31.72 | 202 | 7.5e-3 |
| 2.0e5 | 6.1e4 | 1.02e-4 | 104 | 104.58 | 677 | 2.49e-2 |
| 6.0e5 | 1.8e5 | 3.41e-5 | 312 | 312.73 | 2030 | 7.46e-2 |
| 2.0e6 | 6.1e5 | 1.02e-5 | 1041 | 1041.27 | 6773 | 0.2487 |
| 6.0e6 | 1.8e6 | 3.41e-6 | 3123 | 3122.80 | 20318 | 0.7461 |
| 2.0e7 | 6.1e6 | 1.02e-6 | 10411 | 10408.05 | 67734 | 2.4870 |

Every row `valid = True` (physicality and E ≥ 0).  The law is linear in Q to
5 significant figures: n_hold/Q₁ = 5.206e-4, 5.206e-4, 5.206e-4 at the top
three rows.

**Crossover Q for a target hold** (default geometry, invert the law):

| survive n drive periods | 1 | 10 | 100 | 1e3 | 1e4 |
|---|---|---|---|---|---|
| required Q₁ = ω₁/κ | 1.9e3 | 1.9e4 | 1.9e5 | 1.9e6 | 1.9e7 |
| required Q_d = ω_d/κ | 5.9e2 | 5.9e3 | 5.9e4 | 5.9e5 | 5.9e6 |

The last column of §3's table is the **negative-energy-time budget actually
delivered at x₀** before burial,
`B = ∫_0^{t_hold} (−ρ̄) dt = (rho_ss/kappa)[r − ln(1+r)] ≈ rho_F²/(2 kappa rho_ss)`,
in ħ/L (energy-density × time in these units).  It is exactly linear in Q
(B = 1.2435e-7 · Q₁ at this geometry) and quadratic in δ₀ (through ρ_F²/ρ_ss
∝ δ₀²).  This is the quantity a T2 arithmetic wants; see §7.

## 4. What sets r

### 4.1 Drive depth: nothing (exactly)

| δ₀ | 0.05 | 0.10 | 0.20 | 0.30 |
|---|---|---|---|---|
| ρ_F | −4.6052e-6 | −1.8352e-5 | −7.3586e-5 | −1.6655e-4 |
| ρ_ss | +4.2830e-4 | +1.7147e-3 | +6.8815e-3 | +1.5568e-2 |
| r | 0.01075 | 0.01070 | 0.01069 | 0.01070 |

Both the dip and the drive-heated floor are clean O(δ₀²), so **the coherence
budget cannot be bought with drive power.**  Driving harder deepens the dip
and heats the bath-fed floor in exactly the same proportion.

### 4.2 Drive frequency: weak, and it fights the dip

| ω_d/ω₁ | 0.107 | 0.3074 | 0.507 | 0.807 |
|---|---|---|---|---|
| ρ_F | −7.5901e-5 | −7.3586e-5 | −6.8637e-5 | −5.1828e-5 |
| r | 0.01112 | 0.01069 | 0.00971 | 0.00710 |
| n_hold at Q₁ = 2e5 | 38 | 104 | 156 | 182 |

r *falls* with drive frequency, but n_hold *rises*, because a faster drive
fits more periods into the same wall-clock hold: n_hold ∝ ln(1+r)·ω_d.  In
seconds the hold is longest in the quasi-static limit, where the dip is also
deepest — there is no tension to exploit here.

### 4.3 Slab sharpness helps — but it is the same axis as the bandwidth

Slab width scan (δ₀ = 0.2, ω_d = 0.3074 ω₁, Ω_c = 10 ω₁, Q₁ = 2e5; x₀ is the
deepest sustained dip in the guarded region, which moves inward as the slab
narrows):

| w | 0.12 | 0.08 | 0.06 | 0.05 | 0.04 |
|---|---|---|---|---|---|
| x₀ | 0.7975 | 0.4425 | 0.3825 | 0.3525 | 0.3225 |
| ρ_F | −9.0099e-5 | −7.3586e-5 | −3.1637e-4 | −6.7583e-4 | −1.2772e-3 |
| ρ_ss | +1.0629e-2 | +6.8815e-3 | +4.5986e-3 | +3.2272e-3 | +1.6339e-3 |
| r | 0.00848 | 0.01069 | 0.06880 | 0.20942 | 0.78171 |
| n_hold | 83 | 104 | 651 | 1860 | 5652 |

Centering the slab (x_c = 0.5, w = 0.08) gives r = 0.08410, n_hold = 790.  So
the sharper the modulated region, the deeper the dip AND the longer the
fraction of the coherence time it survives; the two improve together, and at
w = 0.04 the hold reaches 79 % of the naive coherence-time estimate
(ln(1+r) = 0.796).  Note the probe migrates with w: r is a property of the
slab's near-field skirt, and the skirt moves.

**Systematic that dominates everything in this section: the modulation
bandwidth Ω_c.**  The drive's spatial resolution length is ℓ_c = π/Ω_c =
0.1 L at the nominal Ω_c = 10 ω₁, so every w ≤ 0.1 configuration is
sub-resolution and its skirt is partly the cutoff's shape.  Ω_c is a hardware
parameter (how fast the material's ε actually responds), not a convergence
knob — N5 §1 already flagged it at the ±10 % level for ρ_F alone.  Bracketed
at ±20 % **at a fixed observation point** (`omega_c_bracket.json`, so this is
the bandwidth effect alone, not the probe moving):

| Ω_c/ω₁ | 8 | 10 | 12 |
|---|---|---|---|
| r at w = 0.08, x₀ = 0.4425 | 0.04054 | 0.01069 | 0.00161 |
| r at w = 0.05, x₀ = 0.3525 | 0.48428 | 0.20942 | 0.08138 |

That is ×25 at the default geometry and ×6 at the narrow one, over a ±20 %
bandwidth change.  Mode-number convergence at the same points is 4–5 digit
clean (§2), so this is genuine physical sensitivity, not truncation.

**Ruling: the LAW is the deliverable; r is a per-device number with a large
hardware systematic.**  Quote r ≈ 0.01 [0.002, 0.04] for a smoothly modulated
slab and r up to ~0.5–1 at the bandwidth-limited sharp-modulation edge.  The
one robust statement across the whole family: the hold time never exceeded the
naive coherence time 1/κ, because that requires r > e − 1 = 1.718 and the
largest r measured anywhere was 1.216 (w = 0.04, Ω_c = 8 ω₁, giving
ln(1+r) = 0.796).  There is no theorem forbidding r > e − 1; it is empirical.

## 5. QI / F3 analysis

### 5.1 Applicable hard gates — all PASS

1. **Gaussian physicality.** min eig(V + iΩ/2) ≥ −9.9e-11 at every sampled
   period, every Q, every geometry (gate: −1e-6).  A state that is not a
   physical Gaussian state cannot be quoted.
2. **The exact invariant.** ∫ρ dx = ⟨:H₀:⟩ = +6.984e-3 > 0 at every sampled
   period and every Q, and at the steady state.  Loss redistributes and heats;
   it never manufactures net negative total energy.
3. **The applicable QI-class bound is N5's Theorem T2**, not the Minkowski
   Flanagan bound: for a stable Floquet system, the period-averaged local
   density from ANY Gaussian state is bounded below by the Floquet vacuum's
   own value, ρ̄ ≥ ρ_F.  The damped trajectory obeys it at every period, with
   ρ̄ₙ strictly increasing from ρ_F and equality only at t = 0.  A row below
   ρ_F would be a bug by exactly the F3 convention; none occurred, at any Q or
   geometry.  This is now a standing regression test
   (`test_loss_never_deepens_the_dip`).  **The bath cannot deepen the dip —
   proved by construction and checked numerically.**

### 5.2 The Minkowski-form Flanagan diagnostic (not applicable; two crossings)

Instantaneous ρ(x₀,t) along the damped worldline, Gaussian-smeared, vs
⟨ρ⟩_f ≥ −1/(24πσ²) (`coherence_qi_default.json`, `_narrow`, `_thresh`).  Two
crossings appear, with completely different physics:

**(i) The fast crossing, σ ≈ 1–2 L/c, Q-INDEPENDENT.**  At the deepest-dip
probe x₀ = 0.4425 (the slab's near-field skirt) the *instantaneous* density
swings to −4.4814e-2 — about 600× the period-averaged dip −7.36e-5 — because
the first-order response to the drive is O(δ₀) and only the rectified part
that survives period-averaging is O(δ₀²).  Smeared at σ = 1 that gives
−2.811e-2 against a bound of −1.326e-2: crossed by ×2.1, identically (4
digits) at Q₁ = 2e3, 2e4, 4e4, 6e4, 1e5, 2e5.  It has nothing to do with loss.

*Not a truncation or sampling artifact*: inst_min = −4.48136e-2 / −4.48136e-2
/ −4.48138e-2 at N = 40 / 56 / 72, and identical at M = 128 and 256 samples
per drive period.

*This corrects N5 §5.*  N5 reported the driven crossing "only at σ ≳ 15 L/c".
That figure was measured on FAR-FIELD probes (x ≥ 0.5).  Re-run in the far
field here (x₀ = 0.8325) the instantaneous swing is −1.477e-3 and the σ = 1
smeared value is −8.854e-4 vs the bound −1.326e-2 — comfortably inside, and
reproducing N5's own far-field number (−8.795e-4) to 0.7 %.  So the two
reports agree; the σ ≈ 1 crossing is a **near-skirt** feature that N5 never
probed.  For the narrow-slab champion (w = 0.05, x₀ = 0.3525, deeper in the
skirt) it moves to σ ≈ 0.5 and reaches ×105–125.

**(ii) The slow crossing, σ ≳ 15–20 L/c, and it IS Q-gated.**  This is N5's
sustained-dip crossing.  It requires the hold to outlast the smearing window,
so the coherence budget controls whether it exists at all:

| Q₁ | 2e3 | 2e4 | 4e4 | 6e4 | 1e5 | 2e5 |
|---|---|---|---|---|---|---|
| n_hold (drive periods) | 1 | 10 | 21 | 31 | 52 | 104 |
| t_hold [L/c] | 6.5 | 65 | 137 | 202 | 338 | 677 |
| σ = 20 smeared | +7.5e-4 | +1.3e-5 | −3.05e-5 | −4.51e-5 | −5.67e-5 | −6.54e-5 |
| σ = 20 bound | −3.316e-5 | −3.316e-5 | −3.316e-5 | −3.316e-5 | −3.316e-5 | −3.316e-5 |
| crossed? | no | no | **no** | **yes** | yes | yes |

**Threshold: Q₁ ≈ 5e4 (bracketed 4e4–6e4), i.e. n_hold ≈ 26 drive periods,
t_hold ≈ 170 L/c ≈ 13 σ\***, with σ\* = √(1/(24π|ρ_F|)) = 13.43 the naive
crossing scale.  Below that Q the damped driven cavity never reaches the
static-background bound at any resolvable σ except the fast near-skirt one.

### 5.3 Ruling: neither crossing is an F3 violation

Made explicitly, not asserted, on three grounds:

1. **Wrong vacuum.**  The bound −1/(24πσ²) is Flanagan's optimal 1+1D QI for
   states of the free massless field on the LINE, normal-ordered against the
   **Minkowski** vacuum.  Every ρ in this report (and in N5) is normal-ordered
   against the **static cavity** vacuum, i.e. it is the *excess over the
   Casimir baseline*.  Those are different reference states, and the
   difference is not small: the static Casimir baseline itself is
   −π/24 = −0.13090 relative to Minkowski, uniformly and for all time, so the
   *reference configuration* crosses the same Minkowski-form bound at
   σ = 1/π = 0.318 L/c — **before either of our crossings**.  At σ = 1 the
   bound being quoted (−0.0133) is ten times smaller than the background the
   excess is measured against.  Comparing an excess to a bound derived for a
   different vacuum carries no information about the drive.  (Fewster–Davies:
   boundaries modify the bound; this is the established precedent, and the
   static Casimir effect is the canonical example of a "sustained violation"
   of the Minkowski-form bound that is not a violation of anything.)
2. **Wrong background.**  With the drive on the background is time-dependent.
   The correct difference-QI reference is the driven system's own Floquet
   vacuum, and relative to THAT everything is non-negative by Theorem T2 —
   checked numerically at every row (§5.1 gate 3).
3. **The dynamics moves the wrong way.**  Loss makes the trajectory strictly
   *less* negative at every period (§5.1 gate 3, monotone burial).  No damped
   row is more QI-stressing than the lossless row N5 already ruled on, so N6
   introduces no new QI exposure — it only bounds the old one in time.

**Bug hunt (F3 due diligence).**  Before accepting (i) as a model feature it
was tested as a bug: mode-truncation (N = 40/56/72, 6-digit agreement),
time-sampling (M = 128/256, identical), integrator (DOP853 rtol 1e-12
throughout), and probe placement (the near-wall cutoff zone, which WAS an
artifact and is now excluded — §6.2).  It survives all four and reproduces
N5's independent far-field measurement, so it is a property of this model, not
of the arithmetic.  The one thing in this task that *did* look like new
physics and was a bug — a lossy steady state sitting below the Casimir
baseline forever, deeper the higher the Q — is dissected in §6.1 and fixed.

**Verdict: F3 CLEAN.**

## 6. Numerical pathologies caught by the gates

Both were flagged by the standing gates (physicality, E ≥ 0, κ-independence
of the steady state, Ω_c sensitivity) and dissected before any claim, in the
N5 §4.3 tradition.  Neither is physics.

### 6.1 The divergent drive-heated floor (F3-class)

**Symptom.**  Propagating the damped period map naively — iterate
`V ← Phi V Phi^T + C`, or equivalently hand `(Phi, C)` to
`scipy.linalg.solve_discrete_lyapunov` — the drive-heated floor ρ_ss drifts
as κ falls and then goes **negative**:

| κT_d | 1.28e-2 | 1.02e-3 | 1.02e-4 | 1.02e-5 | 1.02e-6 |
|---|---|---|---|---|---|
| ρ_ss, naive | +6.874e-3 | +6.785e-3 | +5.917e-3 | **−2.697e-3** | **−8.95e-2** |
| ρ_ss, fixed | +6.8815e-3 | +6.8815e-3 | +6.8815e-3 | +6.8815e-3 | +6.8816e-3 |

Read at face value the naive column says: *above Q₁ ≈ 1e6 the lossy,
drive-heated steady state itself sits below the static Casimir baseline
forever, and gets deeper without bound as the cavity gets better.*  That is an
unbounded sustained negative energy density, i.e. exactly the shape of result
the F3 convention says to treat as a bug.  It is one.

**Root cause.**  ρ(x₀) = Tr(Q(V − 1/2)) with ‖Q‖ ~ 1.3e3 in these units, so
the observable is a difference of two O(1.3e3) numbers yielding O(1e-3):
**V must be right to ~1e-9 ABSOLUTE.**  Summing `C_n = Σ_k Phi^k C (Phi^k)^T`
requires ~1/(κT_d) coherent applications of Phi, and the propagator's residual
symplectic error (2e-10 at DOP853/rtol 1e-12) enters the *resonant* terms of
the sum — the conjugate eigenvalue pairs, whose denominators
`1 − e^{-κT_d} λ_a λ_b` should be exactly `1 − e^{-κT_d} = κT_d` and are
instead `κT_d ± O(1e-10)`.  Those terms are amplified by 1/(κT_d) and carry
the entire steady state, so a 1e-10 multiplier error becomes an O(1e-2) error
in ρ_ss once κT_d ≲ 1e-5.  (A second, smaller contributor, fixed at the same
time: scipy's per-component error control gives only ~atol *absolute*
accuracy on an inhomogeneity whose entries are O(κ); the ODE now integrates
the scaled `Chat = C/κ`, entries O(T_d), and rescales, recovering ~rtol
*relative* accuracy at every κ.)

**Fix.**  `regularized_spectrum()`: project the lossless Floquet multipliers
onto the unit circle (exact for a stable symplectic map; LAPACK returns exact
complex-conjugate pairs for a real matrix, so after normalization
λ_a λ_ā = 1 exactly and the resonant denominators become exactly
1 − e^{-κT_d}), then sum the geometric series in closed form.  Gated:
refuses if |λ| deviates by > 1e-8 (marginal/unstable Floquet point — the N5
§4.3 pathology 1) or cond(U) > 1e3 (near-defective map).  The regularization
shift is 9.8e-11, i.e. smaller than the integrator's own residual.  After
the fix, ρ_ss is flat to 5 significant figures over four decades of κ, which
is what the κ → 0 secular limit requires: only the reciprocal-pair terms
survive, giving a κ-independent limit (independently computed as 6.9454e-3
for the end-of-period value, matching the geometric sum).

**Standing lesson (transferable):** any long-time Gaussian/covariance
propagation of a *near-marginally-stable* map must enforce the conserved
structure spectrally, not hope the integrator preserves it.  N5's warning
"keep the tight tolerances below |ρ| ~ 1e-5" is necessary but not sufficient —
tolerance alone does not survive 1/(κT_d) compositions.

### 6.2 Near-wall probe migration (cutoff artifact)

**Symptom.**  N5's `outside_mask` guards the mirrors with a fixed 0.06 wall
margin.  That is harmless at N5's default geometry (the dip minimum sits at
x = 0.4425) but for a narrow slab the reported "outside" minimum migrates to
x₀ = 0.0800, i.e. 0.08 L from a perfect mirror.  There the results are
cutoff-dominated: at w = 0.04, changing Ω_c by ±20 % moves ρ_F by −21 %/+13 %
and moves ρ_ss from −1.20e-3 to −8.89e-5 — an order of magnitude, with the sign
of the drive-heated floor itself set by the cutoff.  A row like that would
have entered §4.3 as "r = ∞, the dip never gets buried."

**Cause.**  The drive's spatial resolution length is ℓ_c = π/Ω_c = 0.1 L;
inside ~ℓ_c of a mirror the normal-ordered profile is shaped entirely by the
modulation rolloff, not by the slab.

**Fix.**  `outside_mask_n6()` scales the wall guard with the bandwidth:
observation points must satisfy x ∈ [2π/Ω_c, 1 − 2π/Ω_c] as well as
|x − x_c| > 3w.  All N6 rows use it (pinned by a test).  N5's quantitative
rows are unaffected — its reported minima are all in the bulk.

## 7. What this changes for the program

**T1: nothing, again.**  N5 already closed the driven route on magnitude.  N6
closes it on duration too, in the same direction: at the geometry N5 studied
the sub-baseline hold is ~1 % of the cavity's coherence time, not ~1 coherence
time.  For a nm-gap "cavity" (L = 10 nm ⇒ ω₁ = 9.4e16 rad/s) with an
optimistic Q ~ 10 at the relevant UV frequencies, t_hold = ln(1+r)Q₁/ω₁ ~
1e-18 s.  There is no T1 lever here and there never was.

**T2: the decoherence term N5 asked for, in closed form.**  Any mission
arithmetic that wants driven negative energy must carry:

```
t_hold   = ln(1 + r) * Q_1 / omega_1        (seconds)
n_hold   = ln(1 + r) * Q_d / (2 pi)         (drive cycles)
budget   = (rho_ss/kappa) [ r - ln(1+r) ]  ~  rho_F^2 / (2 kappa rho_ss)
         (energy density x time, linear in Q, quadratic in the drive depth)
r        = |rho_F| / rho_ss                 (per-device; 0.01 smooth slab,
                                             up to ~0.8 bandwidth-limited)
```

Worked numbers for the only hardware class that actually modulates ε fast
enough (Lähteenmäki-class superconducting DCE cavity, ω₁/2π = 5 GHz):

| Q₁ | 1e4 | 1e5 | 1e6 |
|---|---|---|---|
| t_hold, r = 0.0107 (smooth slab) | 3.4 ns | 34 ns | 0.34 µs |
| t_hold, r = 0.21 (sharp slab) | 60 ns | 0.61 µs | 6.1 µs |
| drive cycles held, r = 0.0107 | 5 | 52 | 521 |

**The framing line for any T2 use.**  The budget is finite and Q-linear
*because the dip is a property of a pure dressed state*.  The same material
sitting there statically produces a dip 600–2400× deeper (N5 §4.2) that lasts
**forever** — its budget is unbounded.  Driving is worse on depth, worse on
duration, and adds a Q requirement.  The only thing driving uniquely buys
remains N5's: sub-baseline density in a region with *no material present*.

**Recorded kill (extends N5's).**  "Build a better cavity" is now bounded as
a strategy: the hold is linear in Q with a prefactor ≤ ~1, so reaching a
1-second hold at 5 GHz needs Q₁ = ω₁/ln(1+r) — i.e. Q ≈ 3e12 for a smoothly
modulated slab, 1.7e11 even at the bandwidth-limited edge.  Records for
superconducting cavities are ~1e11 at these frequencies and are not
compatible with a δ₀ = 0.2 modulated dielectric inside them.

## 8. Reproduce

```
python scripts/t1_driven_redistribution.py coherence     # ~4 min, Q scan + gates
python scripts/t1_driven_redistribution.py rscan         # ~35 min, r vs drive/geometry
python scripts/t1_driven_redistribution.py ocbracket     # ~3 min, bandwidth systematic
python scripts/t1_driven_redistribution.py cohqi --tag default
python scripts/t1_driven_redistribution.py cohqi --tag narrow --w 0.05
python scripts/t1_driven_redistribution.py cohqi --tag thresh --M 128 --Q1 4e4 6e4 1e5
python -m pytest surrogate/tests/test_n6_coherence_budget.py -q   # 18 fast, ~21 s
python -m pytest surrogate/tests/test_n5_driven_redistribution.py -q  # 11, unchanged
```

Artifacts: `data/artifacts/n6/coherence_scan.json` (Q scan, gates,
cross-validation, dressed-bath and ohmic rows), `rscan.json` (r vs δ₀, ω_d,
geometry, Ω_c, N), `omega_c_bracket.json` (bandwidth systematic at fixed
probe), `coherence_qi_default.json`, `coherence_qi_narrow.json`,
`coherence_qi_thresh.json`.

Engine changes to `scripts/t1_driven_redistribution.py` (all backward
compatible; the 11 N5 tests pass unchanged):
`Drive.kappa_exp` + `damping_shape` (ohmic loss), scaled-noise integration in
`floquet_period`, `outside_mask_n6`, `pick_probe`, `rho_point_form`,
`period_avg_form`, `regularized_spectrum`, `DampedFloquetEvolution`,
`coherence_curve`, `crossover_period`, `coherence_row`, `dressed_bath_check`,
and the `coherence` / `rscan` / `ocbracket` / `cohqi` subcommands.

## 9. Open questions (not run)

- **Floquet–Lindblad dissipator.**  The bath here is the standard Lindblad in
  the static mode basis.  A microscopically derived dissipator for a
  time-dependent H couples the Floquet sidebands and would shift ρ_ss at
  O(ω_d/ω₁) ~ 30 %.  The §0.4 dressed-bath diagnostic brackets the extreme
  case (bath equilibrated with the dressed vacuum ⇒ no decay at all), so the
  true answer lies between "1 % of the coherence time" and "forever", with
  everything about the physical case pointing to the former.  Worth doing only
  if a T2 arithmetic ever depends on the factor.
- **Finite-temperature bath.**  T = 0 only here.  n̄ > 0 raises ρ_ss ∝ (1+2n̄)
  while leaving ρ_F alone, so r — and the hold — falls like 1/(1+2n̄).  Cheap
  to add if wanted; the qualitative verdict cannot improve.
- **Is r ≤ 1 a theorem?**  Nothing measured exceeded 0.78 and the
  bandwidth-limited edge is exactly where the model is least trustworthy.  A
  bound r ≤ 1 would mean "the sub-baseline hold never exceeds the cavity
  coherence time", which is the statement one would want to quote; it is
  currently empirical.
- **3+1D.**  Same caveat as N5: this is a 1+1D toy; the structural law
  (exponential decay of a dressed-state property against a bath-fed floor) is
  dimension-independent, the value of r is not.
