---
tags: [t1, theorist, casimir, volumetric, iridium, tunneling, n8, floor]
type: agent-report
date: 2026-08-06
run_date: 2026-08-19
task: N8 (queue) — volumetric number of record for Ir/vacuum stacks at the tunneling floor
script: scripts/t1_floor_volumetric.py (--check = 11 pins P0-P10, PASS, ~10 s)
tests: foundry/tests/test_n8_floor_volumetric.py (10 fast + 2 slow)
artifact: data/artifacts/n8/t1_floor_volumetric.json
inputs: N2 (2026-08-06-volumetric-stack.md), N3 (nonlocal-floor.md),
        N3b (tunneling-floor.md), Ir promotion audit (literature_miner)
status: delivered — coordinator merges; no frozen doc edited
---

# N8 — the volumetric number of record: Ir/vacuum stacks from the fab floor to the tunneling floor

*(Filed on the 2026-08-06 N-series date for continuity; the computation was
run 2026-08-19.)*

## §0 Verdict — three numbers of record

`u(s,t) = |E_add(s,t)|/(s+t)` for the infinite periodic **[Ir(t) | vacuum(s)]**
stack, N2's conventions exactly (per-period energy of the infinite stack by
the thermodynamic-limit argument, exact two-sided TMM, no per-interface
double counting), on the **audit-grade Ir ε(iξ)**, with the **N3 nonlocal
(SRM) correction** and the **N3b tunneling gap-shorting correction** charged:

| # | point | s (nm) | t (nm) | **u\* (J/m³)** | **ρ\* (kg/m³)** | orders below 700 kg/m³ |
|---|---|---|---|---|---|---|
| **(a)** | buildable (fab floor, min feature ≥ 5 nm on BOTH s and t) | 5.0 | 5.0 | **3.615e4** | **4.022e-13** | **15.24** |
| (a′) | same gap, unconstrained physics t\* | 5.0 | 2.98 | 3.879e4 | 4.316e-13 | 15.21 |
| **(b)** | litho roadmap (2.5 nm half-pitch), unconstrained t\* | 2.5 | 1.63 | **3.312e5** | **3.685e-12** | **14.28** |
| (b′) | litho gap, fab-constrained t = 5 nm | 2.5 | 5.0 | 2.402e5 | 2.673e-12 | 14.42 |
| **(c)** | **physics floor, worst-variant tunneling (the number of record)** | 0.7 | 0.52 | **1.456e7** | **1.620e-10** | **12.64** |
| (c′) | floor gap, 3-monolayer film-continuity floor | 0.7 | 0.665 | 1.432e7 | 1.593e-10 | 12.64 |

**Bands on (c), the headline:** Ir source-systematic ×[0.940, 1.250] →
[1.37e7, 1.82e7] J/m³; reflection plane ±0.1 nm/surface → **[6.7e6, 3.5e7]
J/m³** (−54 % / +142 %) — the plane, not the material, is the dominant
systematic at the floor. Charging both worst-on-worst: **[6.3e6, 4.4e7]
J/m³ = [7.0e-11, 4.9e-10] kg/m³, i.e. 12.15–13.00 orders below
700 kg/m³**.

**Three headline consequences.**

1. **The floor lever is worth ×403 volumetrically, not ×30.** N3b priced
   the 5 nm → 0.7 nm move at ×30 in J/m² (per-area, flat plates). In J/m³
   the *period* shrinks with the gap too, so u\* scales as **s^−3.02**
   (5 → 0.7 nm, matching N2's s^−3.07 for Au) and the same move is worth
   **×403** over the buildable point (a) — from 15.24 to 12.64 orders.
   Volumetric accounting is what makes the sub-nm floor the single most
   valuable knob in T1.
2. **The buildable stack is 0.83× STATE's own legacy anchor.** STATE quotes
   "Casimir @ 10 nm ≈ −4.3e4 J/m³ ≈ 5e-13 kg/m³". That anchor is
   `|E_PEC(10 nm)|/10 nm` — perfect mirrors and *zero plate volume*. A real
   Ir stack at the 5 nm fab floor, with real ε and real plates paying for
   their own volume, lands at 3.61e4 J/m³ = **0.834× the anchor**. Material
   and geometry work has not beaten the legacy number; only lowering the
   gap does (7.6× at 2.5 nm, 336× at 0.7 nm).
3. **Nonlocality is dead as a concern for Ir, and tunneling nearly so.** On
   the audit-grade Ir ε the SRM reflection-plane recession is
   **+0.0031…0.0037 nm/surface** (Drude Au: +0.064 nm — 17–20× larger,
   because Ir's interband background screens the longitudinal plasmon), and
   the worst-variant tunneling charge on u is **−6.3 % at 0.7 nm, −0.2 % at
   1 nm, < 0.01 % at ≥ 2.5 nm**. **N3b's s\* = 0.38–0.73 nm death bracket
   does not transfer to Ir**: on Ir's own ε, W and γ_t the worst-variant
   |E(s)| curve never turns over above 0.2 nm (flattest point p = 0.95 at
   0.45 nm). For Ir the 0.7 nm floor is set by **granularity and adhesion**
   (0.7 nm = 2.58 Ir atomic diameters), not by tunneling.

**F3 / firewall:** every number here is a **static, T = 0 equilibrium
Casimir energy density**. No sampling time is involved, no Ford–Roman
inequality is engaged, and none is claimed to be violated. §9 also records
the number that matters for anyone tempted to read ρ\* as a warp-metric
source: the stack's *positive* plate rest-mass density exceeds |ρ\*| by
**13.8 orders**.

---

## §1 What was computed, and the machinery reused

**Metric and conventions — N2, unchanged.** A macroscopic volume is tiled by
periods [plate t | vacuum s]. The energy per period per area of the
*infinite* stack is the "bring one more plate in from infinity" energy

```
E_add(s,t) = E[ Ir(t) slab, vacuum above | gap s | semi-infinite periodic stack ]
u(s,t)     = |E_add| / (s + t)          phi = E_add / E_flat,bulk-Ir(s)
```

evaluated by a two-sided layered TMM (through-film coupling to *all* deeper
plates and multiple scattering included). This is a **per-period** energy,
not a per-interface one; the finite film thickness is exact, not a
correction. `scripts/t1_floor_volumetric.py` carries a generalization of
N2's two-sided TMM that additionally allows an **arbitrary gap medium**
(needed to charge tunneling exactly rather than as a multiplicative
factor); pin P2 shows the generalized code reproduces N2's Au number
bit-for-bit (E_add dev 0.0e0, u = 1.9124e4 vs N2's 1.912e4).

**Material.** The audit-grade Drude+4-oscillator Ir fit, bit-identical to the
Q-9-registered `lifshitz_ref.EPS["Ir"]` (pin P0; see §10 for why the script
carries its own copy). **Pin verified before anything else was trusted:**
|E_flat,Ir(5 nm)| = **4.12925e-4 J/m²**, ratio to PEC 0.1191 — the Ir
promotion audit's 4.129e-4 and 0.119 to 4 s.f. ✔

**N3 (nonlocality).** Carried in its own exact currency — the *rigid
reflection-plane shift* δ per surface that reproduces the SRM energy —
computed for **Ir's own** Drude parameters (ω_p = 1.36301e16 rad/s,
γ = 3.39944e14 rad/s) with the 4 oscillators as the **local bound
background** (`eps_b_fn`), exactly as `t1_nonlocal_floor` treats Au's KK
interband term. In a *stack* the plane recedes into the film from both
sides, so the period is preserved:

```
s_eff = s + 2 delta,    t_eff = t - 2 delta
```

Pin P4: β = 0 collapses the SRM path to the local Ir ε to 1e-12 (algebraic
identity: eps_T = eps_b + ω_p²/ξ(ξ+γ) is exactly the model-of-record ε).

**N3b (tunneling).** The QCM junction medium (Esteban et al. 2012) with WKB
transmission τ(s) = e^(−2κ_t s), κ_t = √(2 m_e W)/ħ, **fills every gap of
the stack** inside the TMM — not applied as a half-space suppression factor.
Pin P3: τ = 0 reduces to the vacuum path bit-exactly; pin P9: filling the
gap with the plate material (τ = 1 plus the bound background) kills the
energy to 9.1e-18 of the vacuum value.

**Legitimacy of factorizing N3 from N3b (pin P10).** Nonlocality enters as a
rigid shift while tunneling enters exactly; the cross-term is bounded
directly at half-space level (SRM-optics suppression vs local-optics
suppression, over all 9 variant × γ_t combinations at s = 1.0 and 0.7 nm):
**worst deviation 9.6e-3**, and one-sided (SRM optics suppress *more*). So
the 0.7 nm row carries an extra **−1.0 % one-sided** systematic from the
cross-term. For Drude Au the same cross-term is large (N3b's SRM-optics
suppression 0.755 vs local-optics 0.902 at 0.7 nm) — it is small here only
because Ir's nonlocal correction is itself small.

**Pin battery (`--check`, 11/11 PASS, 10 s).** P0 local Ir eps bit-equal to
the `lifshitz_ref.EPS["Ir"]` registry (see §10) · P1 Ir audit pin · P2 N2
regression (two routes) · P3 τ=0 exact reduction · P4 SRM β=0 identity ·
P5 stack truncation M = 24 vs 48 at the worst coupling case (s = 0.7,
t = 0.35): 2.3e-6 · P6 quadrature n = 64 vs 96: 4.5e-7 · **P7 static-F3
envelope gate** |E_add| ≤ |E_flat,bulk-Ir(s)|·1.02 at every (s,t) — by the
N4 grouping argument a pure-Ir stack can never beat its own bulk pair, so a
violation is a bug · P8 tunneling is monotone-suppressive · P9 contact limit
· P10 cross-term bound.

---

## §2 u(s,t) — the table

`u_local` = no corrections; `u_srm` = N3 shift applied; `u_tun` = N3
+ worst-variant N3b (maximin over 3 tunneling parametrizations × 3 γ_t,
see §5). ρ = u/c², from `u_tun`. E_add and φ in this table are the
**uncorrected** values (§4 quotes φ on the corrected E, hence e.g. 0.879
here vs 0.875 there for the 5/5 nm point). Full 72-row grid in the artifact
JSON; the rows that matter:

| s (nm) | t (nm) | E_add (J/m²) | φ | u_local | u_srm | **u_tun** | supp | ρ (kg/m³) |
|---|---|---|---|---|---|---|---|---|
| 0.70 | 0.25 | −1.364e-2 | 0.491 | 1.436e7 | 1.383e7 | 1.261e7 | 0.912 | 1.40e-10 |
| 0.70 | 0.35 | −1.633e-2 | 0.588 | 1.555e7 | 1.507e7 | 1.395e7 | 0.926 | 1.55e-10 |
| **0.70** | **0.50** | −1.915e-2 | 0.690 | **1.596e7** | **1.554e7** | **1.455e7** | 0.936 | 1.62e-10 |
| 0.70 | 0.75 | −2.204e-2 | 0.794 | 1.520e7 | 1.486e7 | 1.403e7 | 0.945 | 1.56e-10 |
| 0.70 | 1.00 | −2.373e-2 | 0.855 | 1.396e7 | 1.367e7 | 1.296e7 | 0.949 | 1.44e-10 |
| 0.70 | 5.00 | −2.756e-2 | 0.992 | 4.835e6 | 4.747e6 | 4.539e6 | 0.956 | 5.05e-11 |
| 1.00 | 0.50 | −7.956e-3 | 0.597 | 5.304e6 | 5.184e6 | 5.172e6 | 0.998 | 5.75e-11 |
| **1.00** | **0.75** | −9.498e-3 | 0.713 | **5.427e6** | **5.325e6** | **5.314e6** | 0.998 | 5.91e-11 |
| 1.00 | 1.00 | −1.049e-2 | 0.787 | 5.243e6 | 5.153e6 | 5.143e6 | 0.998 | 5.72e-11 |
| 1.00 | 5.00 | −1.314e-2 | 0.986 | 2.189e6 | 2.159e6 | 2.156e6 | 0.999 | 2.40e-11 |
| 2.50 | 1.00 | −1.103e-3 | 0.575 | 3.152e5 | 3.118e5 | 3.118e5 | 1.000 | 3.47e-12 |
| **2.50** | **1.50** | −1.334e-3 | 0.696 | **3.336e5** | **3.306e5** | **3.306e5** | 1.000 | 3.68e-12 |
| 2.50 | 2.00 | −1.487e-3 | 0.775 | 3.303e5 | 3.277e5 | 3.277e5 | 1.000 | 3.65e-12 |
| 2.50 | 5.00 | −1.813e-3 | 0.945 | 2.418e5 | 2.402e5 | 2.402e5 | 1.000 | 2.67e-12 |
| 5.00 | 2.50 | −2.901e-4 | 0.702 | 3.867e4 | 3.848e4 | 3.848e4 | 1.000 | 4.28e-13 |
| **5.00** | **3.00** | −3.118e-4 | 0.755 | **3.897e4** | **3.879e4** | **3.879e4** | 1.000 | 4.32e-13 |
| 5.00 | 4.00 | −3.427e-4 | 0.830 | 3.808e4 | 3.792e4 | 3.792e4 | 1.000 | 4.22e-13 |
| **5.00** | **5.00** | −3.629e-4 | 0.879 | 3.629e4 | **3.615e4** | 3.615e4 | 1.000 | 4.02e-13 |
| 5.00 | 10.0 | −4.009e-4 | 0.971 | 2.673e4 | 2.663e4 | 2.663e4 | 1.000 | 2.96e-13 |
| 5.00 | 50.0 | −4.129e-4 | 1.000 | 7.507e3 | 7.482e3 | 7.482e3 | 1.000 | 8.33e-14 |

The interior optimum is unmistakable and the plateau is broad: at s = 5 nm
every t ∈ [2.0, 4.0] nm is within 4 % of u\*; at s = 0.7 nm every
t ∈ [0.35, 0.75] nm is within 4 %. Fab-tolerant, exactly as N2 found.

---

## §3 t\* per gap, and N2's t\* rule under test

Unconstrained optimum, both without corrections (`local`) and with
N3+N3b (`corr`):

| s (nm) | t\*_local | t\*/s | t\*_corr | t\*/s | u\*(corr) (J/m³) | period (nm) | t\* in Ir(111) ML |
|---|---|---|---|---|---|---|---|
| 0.70 | 0.485 | 0.693 | 0.520 | 0.743 | 1.456e7 | 1.220 | 2.35 |
| 1.00 | 0.686 | 0.686 | 0.698 | 0.698 | 5.321e6 | 1.698 | 3.15 |
| 2.50 | 1.623 | 0.649 | 1.635 | 0.654 | 3.312e5 | 4.135 | 7.37 |
| 5.00 | 2.973 | 0.595 | 2.984 | 0.597 | 3.879e4 | 7.984 | 13.46 |

**Correction to N2's rule (quantitative, not structural).** N2's
"t\* ≈ 0.5·s" was measured on **Drude Au**. Run on identical machinery,
material by material:

| s (nm) | Au t\*/s | Au u\* | Ir t\*/s | Ir u\* | Ir/Au |
|---|---|---|---|---|---|
| 5.0 | 0.537 | 1.9124e4 | 0.595 | 3.8974e4 | ×2.038 |
| 2.5 | 0.550 | 1.5444e5 | 0.649 | 3.3410e5 | ×2.163 |
| 1.0 | 0.555 | 2.4225e6 | 0.686 | 5.4383e6 | ×2.245 |
| 0.7 | 0.555 | 7.0661e6 | 0.693 | 1.5965e7 | ×2.259 |

(The Au 5 nm row reproduces N2's t\* = 2.7 nm / u\* = 1.912e4 exactly, so
this is a material effect, not a method difference.) Two readings:

* **Drude Au's t\*/s ≈ 0.55 is flat below 5 nm; Ir's rises from 0.60 to
  0.74 as the gap closes.** Ir wants *thicker* films relative to its gap.
  Design rule for Ir stacks: **t\* ≈ 0.6·s at 5 nm, ≈ 0.7·s at and below
  1 nm** — N2's 0.5 rule under-thickens Ir films by 20–40 % (costing only
  1–4 % of u\* thanks to the broad plateau, so this is a refinement, not a
  correction of anything downstream).
* Ir's volumetric advantage over Drude Au **grows as the gap closes**:
  ×2.04 at 5 nm → ×2.26 at 0.7 nm. At 5 nm the audit's per-area figure was
  ×1.99; the extra 2 % is the optimum's freedom to re-pick t.

**Min-feature constraint.** The 5 nm minimum feature applied to *both* the
gap and the film gives point (a): t = 5 nm, u = 3.615e4 (−6.8 % vs the
unconstrained t\* = 2.98 nm). N2 flagged the "does the 5 nm minimum apply to
vertical film thickness?" scope question as still open; **it is still open**,
and the answer is worth 6.8 % at the fab point (nothing qualitative). Below
5 nm gaps the question is moot — those gaps are not fab-reachable anyway,
so (b) and (c) are quoted at the unconstrained t\* with the fab-t variants
in §0 for comparison.

**New constraint that N2 did not have to face: film granularity.** t\* at
the floor is **2.35 Ir(111) monolayers** (d_111 = 0.2217 nm) — 0.52 nm of
iridium. A 2-monolayer film with bulk ε is not a defensible object. Imposing
a 3 ML continuity floor (t ≥ 0.665 nm) costs only **−1.6 %** (point (c′)),
so the headline is robust to the objection; but see §7.5 — the *ε* of a 3 ML
film is a bigger worry than its existence.

---

## §4 The three numbers of record, with bands

### (a) Buildable — s = 5 nm, t = 5 nm (min feature on both)

```
u* = 3.615e4 J/m^3      rho* = 4.022e-13 kg/m^3      15.24 orders below 700 kg/m^3
phi = 0.875   SRM delta = +0.0037 nm/surface   tunneling: nil (supp = 1.0000)
Ir source band       x[0.947, 1.203]  ->  [3.42e4, 4.35e4] J/m^3
reflection plane     +-0.1 nm/surface ->  [3.27e4, 4.04e4] J/m^3  (-9.5% / +11.6%)
```

### (b) Litho roadmap — s = 2.5 nm, t\* = 1.63 nm

```
u* = 3.312e5 J/m^3      rho* = 3.685e-12 kg/m^3      14.28 orders below 700
phi = 0.714   SRM delta = +0.0035 nm/surface   tunneling: nil (supp = 1.0000)
Ir source band       x[0.943, 1.234]  ->  [3.12e5, 4.09e5] J/m^3
reflection plane     +-0.1 nm/surface ->  [2.61e5, 4.27e5] J/m^3  (-21.1% / +29.0%)
fab-constrained t = 5 nm: u = 2.402e5, rho = 2.673e-12, 14.42 orders
```

### (c) Physics floor — s = 0.7 nm, t\* = 0.52 nm, worst-variant tunneling

```
u* = 1.456e7 J/m^3      rho* = 1.620e-10 kg/m^3      12.64 orders below 700
phi = 0.640   SRM delta = +0.0031 nm/surface
tunneling: worst of 9 variants = conductance/midgap with the pessimistic
           gamma_t anchor, tau = 2.47e-4, charge -6.3% on u
Ir source band       x[0.940, 1.250]  ->  [1.37e7, 1.82e7] J/m^3
reflection plane     +-0.1 nm/surface ->  [6.72e6, 3.52e7] J/m^3  (-53.8% / +141.9%)
work function W      5.00 / 5.27 / 5.76 eV -> 1.436e7 / 1.456e7 / 1.484e7
                     image-force-lowered W_eff = 2 eV -> 7.87e6 (-46%)
gamma_t bracket (fixed cond/midgap): film 1.536e7 / bulk 1.484e7 /
                     Au anchor 1.456e7  -> the gamma_t choice is worth -5.2%
                     and the maximin takes the most pessimistic member
SRM x tunneling cross-term: -1.0% one-sided
3 ML continuity floor (t = 0.665 nm): 1.432e7 (-1.6%)
```

**How to quote (c).** Central **1.46e7 J/m³ = 1.62e-10 kg/m³, 12.64 orders
below 700 kg/m³**; defensible range **[6.7e6, 3.5e7] J/m³** = **12.31–13.00
orders** on the plane band alone, **[6.3e6, 4.4e7] = 12.15–13.00 orders**
with the Ir source band folded in worst-on-worst; dominated by the
reflection plane throughout. If the image-force barrier lowering of N3b §3
is real at 0.7 nm the central value drops to 7.9e6 (12.90 orders) — which is also the argument for quoting the floor at
0.7 nm rather than at 0.5 nm, where that same effect bites much harder.

**Ladder (all worst-variant-charged, unconstrained t\*):**

| s (nm) | u\* (J/m³) | ρ\* (kg/m³) | ×(a) | orders to 700 |
|---|---|---|---|---|
| 5.0 (t = 5, fab) | 3.615e4 | 4.02e-13 | ×1 | 15.24 |
| 5.0 (t\*) | 3.879e4 | 4.32e-13 | ×1.07 | 15.21 |
| 2.5 | 3.312e5 | 3.69e-12 | ×9.2 | 14.28 |
| 1.0 | 5.321e6 | 5.92e-11 | ×147 | 13.07 |
| **0.7** | **1.456e7** | **1.62e-10** | **×403** | **12.64** |

u\* ∝ s^−3.02 over 5 → 0.7 nm (N2 measured s^−3.07 for Au over 5 → 50 nm).

---

## §5 Which corrections are non-negligible where

| s (nm) | N3 nonlocal (SRM) charge on u | N3b tunneling charge on u (worst of 9) |
|---|---|---|
| 5.0 | −0.39 % | 0 (identically) |
| 2.5 | −0.89 % | −5e-9 % |
| 1.0 | −1.9 % | −0.21 % |
| 0.7 | −2.6 % | −6.3 % |

* **Nonlocality:** δ_Ir = +0.0031…0.0037 nm/surface, essentially
  gap-independent — the same structural statement N3 made for Au, with the
  magnitude 17–20× smaller. Cause: Ir's interband background (ε_b = 76.0 as
  ξ → 0, from the immediate 5d interband onset that makes Ir beat Au in the
  first place) screens the hydrodynamic longitudinal plasmon. N3 already
  noted the KK-Au correction shrinks ~6× vs Drude Au; with audit-grade Ir it
  shrinks ~17×. **Realistic ε keeps making nonlocality less relevant.**
  Note the *stack* pays 4–7× more for the shift than a flat pair does
  (−0.39 % vs −0.33 % at 5 nm, −2.6 % vs −1.8 % at 0.7 nm), because the
  same recession that widens the gap also thins the film.
* **Tunneling:** negligible at and above 1 nm (≤0.2 %), and only −6.3 % at
  the floor. The maximin is taken over 3 parametrizations
  (conductance/WKB, density/WKB, conductance/midgap) × 3 junction
  scattering rates γ_t (Ir film-fitted 0.224 eV, Ir bulk-resistivity
  0.051 eV, and Au's 5.32e13 rad/s as a pessimistic external anchor — γ_t
  enters as γ_t/τ and *smaller* γ_t shorts harder, so the Au value is the
  conservative choice for a datum nobody has measured). The winning worst
  case is always conductance/midgap with the Au anchor; at s = 0.7 nm the
  γ_t choice alone spans u = 1.536e7 (Ir film γ) → 1.484e7 (Ir bulk γ) →
  1.456e7 (Au anchor), i.e. **−5.2 % across the bracket**, which is most of
  the total tunneling charge.
  A *stack* is charged more than a flat pair (−6.3 % vs −4.6 % at 0.7 nm),
  because the junction medium shorts **every** gap in the stack, including
  the deeper ones the top plate couples to through the film.

---

## §6 Ir's own tunneling knee — a correction to N3b's transferability

N3b's floor bracket s\* = 0.38–0.73 nm was computed for **Drude Au** with
Au's W = 5.10 eV and Au's γ. Recomputed on the audit-grade Ir ε with Ir's
own W = 5.27 eV and the γ_t bracket (flat half-spaces, N3b machinery,
worst-of-9 at each gap):

| s (nm) | E_vac (J/m²) | worst supp | E_worst (J/m²) | running p | s / d_atom(Ir) |
|---|---|---|---|---|---|
| 1.50 | 5.712e-3 | 1.0000 | 5.712e-3 | 2.10 | 5.52 |
| 1.00 | 1.332e-2 | 0.9985 | 1.330e-2 | 2.04 | 3.68 |
| 0.85 | 1.864e-2 | 0.9912 | 1.848e-2 | 1.95 | 3.13 |
| **0.70** | 2.778e-2 | **0.9538** | 2.649e-2 | 1.67 | **2.58** |
| 0.60 | 3.807e-2 | 0.8790 | 3.346e-2 | 1.33 | 2.21 |
| 0.50 | 5.518e-2 | 0.7437 | 4.104e-2 | 1.00 | 1.84 |
| 0.45 | 6.835e-2 | 0.6626 | 4.529e-2 | **0.95** | 1.66 |
| 0.40 | 8.678e-2 | 0.5846 | 5.073e-2 | 1.04 | 1.47 |
| 0.30 | 1.552e-1 | 0.4689 | 7.276e-2 | 1.48 | 1.10 |
| 0.20 | 3.510e-1 | 0.4171 | 1.464e-1 | 1.81 | 0.74 |

**The growth never dies above 0.2 nm.** It flattens (p → 0.95) around
0.45 nm and then steepens again — the "turn-back-up" signature N3b
identified as the adhesion crossover, here reached without ever crossing
p = 0. Attribution of the Ir-vs-Au difference at 0.7 nm (cond/midgap, local
optics, so all four rows are directly comparable):

| change | suppression |
|---|---|
| Au ε, W = 5.10 eV, γ_Au (N3b's case, local optics) | 0.902 |
| → Ir ε | 0.948 |
| → Ir ε + W = 5.27 eV | 0.954 |
| → Ir ε + W = 5.27 + Ir bulk γ_t | 0.967 |
| → Ir ε + W = 5.27 + Ir film γ_t | 0.992 |

So the driver is the **material** (Ir's much larger mid-ξ ε makes a weak
junction plasma relatively less able to short the gap), then γ_t; the higher
work function contributes only ~1 %. **Consequence for the floor ladder:
N3b's "5 → 0.7 nm = ×30" and its 0.4–0.7 nm death bracket are Au-specific.
Under the same worst-variant per-area accounting Ir's 5 → 0.7 nm lever is
**×64** (2.649e-2 / 4.129e-4 J/m², vs Au's ×30 — the same class as N3b's
KK-Au ×67), and the tunneling knee is deeper than 0.45 nm — but the floor should still be quoted at 0.7 nm, on granularity
(0.7 nm = 2.58 Ir atomic diameters; 0.45 nm = 1.66, not a continuum gap),
adhesion, and the image-force-lowering risk.** Recommend the STATE floor
ladder keep 0.7 nm with the *reason* changed for Ir.

---

## §7 Honest systematics

### 7.1 Ir ε source band ([×0.994, ×1.231] at 5 nm, per the audit)

The audit's band on the *ratio to corrected Au* at 5 nm (central ×1.045,
band [×0.994, ×1.231]) is a band on |E_flat,Ir| of ×[0.951, 1.178]. Here it
is **recomputed per gap, through u**, by rebuilding the audit's own spines
(`t1_ir_eps_ixi.build`: spine A = Schmitt-MS + Hass-300C + Windt + Henke;
spine B = Schmitt-ALD + Hass-40C + Windt + Henke; renorm = f-sum-closure
upper bracket) and running each through the full stack TMM:

| s (nm) | spine B (lower) | central (A) | renorm (upper) |
|---|---|---|---|
| 5.0 | ×0.947 | 1 | ×1.203 |
| 2.5 | ×0.943 | 1 | ×1.234 |
| 0.7 | ×0.940 | 1 | ×1.250 |

The 5 nm row reproduces the audit's flat-plate band ×[0.951, 1.178] to
0.4 pp (lower) / 2.5 pp (upper) and the band is **essentially
gap-independent**, widening slightly toward the floor (the f-sum deficit
lives in the 10–517 eV branches, which weigh more as ξ_c = c/2s rises:
19.7 eV at 5 nm, 141.0 eV at 0.7 nm). Not folded in, and
one-sided **upward**: the audit's film-scattering-γ systematic (+4.2 % at
5 nm) and the film-density deficit direction. The single measurement that
would tighten this remains a modern bulk-density Ir ε₂ over 10–25 eV.

### 7.2 Reflection plane ±0.1 nm/surface — the dominant systematic at the floor

Convention: the plane uncertainty is a property of the *surface*, so it is
applied period-preserving (s → s ± 0.2, t → t ∓ 0.2) — the same convention
as the SRM shift in §1. It does **not** cancel in u:

| s (nm) | flat pair (Ir, gap only) | **stack, period-preserving** | stack, gap-only |
|---|---|---|---|
| 5.0 | −8.5 % / +9.7 % | **−9.5 % / +11.6 %** | −10.4 % / +13.0 % |
| 2.5 | −15.4 % / +19.8 % | **−21.1 % / +29.0 %** | −20.4 % / +30.1 % |
| 0.7 | −40.4 % / +98.7 % | **−53.8 % / +141.9 %** | −49.0 % / +190.1 % |

Two facts worth carrying forward: (i) the stack amplifies the plane band
relative to a flat pair by ~1.2–1.4×, because a receding plane both widens
the gap and thins the film; (ii) at 0.7 nm ±0.1 nm/surface is ±29 % of the
gap, and u ∝ s^−3, so **the plane band alone is ±0.4 orders on the headline
density**. Any future tightening of the floor number is a
reflection-plane-metrology problem first and a materials problem second.

### 7.3 SRM parameters for Ir (v_F, β) — the one datum that does not exist

`srm_r_coeffs`'s β = √(3/5)·v_F is calibrated for Au (v_F = 1.40e6 m/s).
**No published Ir Fermi velocity or hydrodynamic β was found** (searched;
same class of gap as the Ir audit's missing Hamaker constant — Ir's Fermi
surface is a multi-sheet 5d object and no single v_F is tabulated). Used
here: the free-electron value *self-consistent with the fitted Drude
plasma*, n = ε₀ m_e ω_p²/e² = 5.84e28 m⁻³, k_F = (3π²n)^{1/3} = 1.200e10
m⁻¹, **v_F = ħk_F/m_e = 1.389e6 m/s** (Ashcroft & Mermin ch. 2) — within
1 % of Au's, which is why the number is usable despite having no
measurement behind it. Sensitivity at the worst point (s = 0.7, t = 0.35):

| β | u (J/m³) |
|---|---|
| √(1/3)·v_F | 1.5178e7 |
| √(3/5)·v_F (used) | 1.5069e7 |
| 1.0·v_F | 1.4954e7 |
| 0.5·v_F (a d-band-suppressed guess) | 1.5222e7 |

**±1 % over a factor-2.4 range in β.** The missing v_F is not load-bearing:
Ir's interband screening has already made the whole nonlocal channel a
sub-3 % effect, and β only modulates that.

### 7.4 Work function and the adhesion anchor for Ir

N3b used Au's W = 5.10 eV and the 2γ_Au ≈ 2.4–3.0 J/m² adhesion anchor.
For Ir (Michaelson, *J. Appl. Phys.* **48**, 4729 (1977), Table III,
verified from the source): **polycrystalline 5.27 eV**, faces 5.00 (210) /
5.42 (110) / 5.67 (100) / **5.76 (111)**. Used: 5.27 eV central,
5.00–5.76 bracket. κ_t = √(2m_eW)/ħ = **1.1760e10 m⁻¹** (Au: 1.157e10),
decay length 0.0850 nm (Au 0.0864).

* **Effect on the knee:** at fixed τ the knee scales as 1/κ_t, so the
  higher barrier moves it *inward* (deeper) by 1.6 % at W = 5.27 and 5.9 %
  at W = 5.76 — i.e. Ir's higher work function is a small favourable shift,
  and it is swamped by the material effect in §6.
* **Effect on u at 0.7 nm:** −0.8 % (W = 5.00) to +1.9 % (W = 5.76).
* **The real risk stays image-force barrier lowering**, exactly as N3b
  found: W_eff = 2 eV costs **−46 %** at 0.7 nm. This is the largest
  single tunneling-side systematic and it is one-sided down.
* **Adhesion crossover anchor moves up for Ir:** γ_Ir ≈ 2.6–3.1 J/m²
  (Tyson & Miller, *Surf. Sci.* **62**, 267 (1977); Vitos et al., *Surf.
  Sci.* **411**, 186 (1998)) vs γ_Au ≈ 1.2–1.5 in the same tabulations, so
  **2γ_Ir ≈ 5.2–6.2 J/m², about 2× N3b's Au anchor** [lit-est,
  class-level]. The largest |E_add| anywhere in this study, 1.78e-2 J/m²,
  is **0.34 % of 2γ_Ir** (N3b's Au peak was 0.6 % of 2γ_Au). Read
  correctly: the Casimir channel is *relatively smaller* against Ir
  cohesion, which means the mechanical jump-to-contact / cold-weld hazard
  at sub-nm gaps is **worse** for Ir, not better. 2γ only sets the s → 0
  anchor magnitude, not the crossover location (which is τ-driven and
  therefore W-driven), so §6's ladder is unaffected.

### 7.5 Thin-film ε — the biggest un-modelled systematic at (b) and (c)

t\* is 13.5 ML at s = 5 nm (a routine deposited film — clean), 7.4 ML at
2.5 nm, 3.15 ML at 1 nm and **2.35 ML at 0.7 nm**. Bulk ε(iξ) is used
throughout. Real 2–4 ML metal films have reduced carrier density, elevated
scattering, quantum-confinement gaps and (for very thin sputter/ALD films)
percolation problems — the audit's own ε already carries a *film*-γ
inflation for 10–50 nm films. Direction is unambiguous: real ultrathin-film
ε is **weaker**, so **(b) and (c) are upper bounds on this axis**. Two
mitigations: u is flat near t\* (the 3 ML continuity floor costs 1.6 %), and
Ir is the standard high-melting ALD/sputter film with no native oxide. But
the honest statement is that **nobody has measured ε(iξ) for a 3 ML Ir
film**, and this — not tunneling, not nonlocality — is the assumption the
0.7 nm row leans on hardest after the reflection plane.

### 7.6 Multilayer proximity — the brief's premise was wrong, and the sign is favourable

The brief asked to bound "N2's u treats periods as independent gaps". It
does not: N2's E_add *is* the exact periodic per-period energy (two-sided
TMM, semi-infinite stack, multiple scattering and through-film coupling to
all deeper plates included), and so is this work's. Quantifying the effect
that concern was about — periodic E_add vs an **isolated two-film pair** of
the same t (no deeper plates at all):

| s (nm) | t (nm) | E_add (periodic) | E (isolated pair) | ratio | φ vs bulk |
|---|---|---|---|---|---|
| 0.70 | 0.520 | −1.9453e-2 | −1.8840e-2 | 1.0325 | 0.700 |
| 0.70 | 5.000 | −2.7560e-2 | −2.7481e-2 | 1.0028 | 0.992 |
| 1.00 | 0.698 | −9.2335e-3 | −8.9449e-3 | 1.0323 | 0.693 |
| 2.50 | 1.635 | −1.3815e-3 | −1.3435e-3 | 1.0283 | 0.720 |
| 5.00 | 2.984 | −3.1117e-4 | −3.0394e-4 | 1.0238 | 0.754 |
| 5.00 | 5.000 | −3.6288e-4 | −3.5748e-4 | 1.0151 | 0.879 |

Cross-talk through the film **adds 1.5–3.3 % of binding** at t\* (deeper
plates pull too); it does not degrade the per-gap energy. What degrades it
is finite film transparency alone — that is the φ = 0.64–0.88 column, and it
is exact here, not a correction. **No proximity correction is owed.** (P5
confirms M = 24 periods is a converged stand-in for infinity: 2.3e-6 vs
M = 48 at the worst coupling case.)

### 7.7 Carried over from N2 without re-derivation

Ideal planar films, T = 0, no roughness; a real stack needs lateral spacers
which dilute u by roughly their area fraction (the lateral-contrast closure
says patterning cannot *gain*, only dilute); the numbers above are for the
ideal spacer-free stack. Roughness at 0.5 nm film / 0.7 nm gap scale is a
fab question nobody has an answer to.

---

## §8 Mission arithmetic

### 8.1 Orders to the target

| reference | ρ (kg/m³) | orders below 700 kg/m³ |
|---|---|---|
| STATE anchor: PEC, 10 nm gap, **zero plate volume** | 4.82e-13 | 15.16 |
| N2 number of record (Drude Au, 5 nm, t\*) | 2.13e-13 | 15.52 |
| **(a) this work — buildable Ir stack, 5 nm gap / 5 nm film** | **4.02e-13** | **15.24** |
| (b) litho roadmap, 2.5 nm | 3.69e-12 | 14.28 |
| **(c) this work — physics floor, 0.7 nm, tunneling charged** | **1.62e-10** | **12.64** |
| (c) with all systematics worst-on-worst | 7.0e-11 … 4.9e-10 | 13.00 … 12.15 |

Reading: **the entire T1 materials-plus-geometry programme, cashed out
volumetrically, moves the honest number from 15.52 (N2's Drude-Au) to 15.24
orders at what we can build — a factor of 1.9 — and the *only* remaining
large static lever is the gap, worth ×403 (2.6 orders) if fab ever reaches
0.7 nm.** Even there we are 12.6 orders short, and the last 12.6 orders
have no identified static mechanism. This is the quantitative case, on our
own numbers, for weighting T2-side demand reduction over further T1 supply
optimization.

**Bookkeeping note for the ceiling-table owner (not edited here):**
CLAUDE.md and STATE quote "Casimir @ 10 nm ≈ −4.3e4 J/m³ ≈ 5e-13 kg/m³ vs
~700 kg/m³, gap ≈ 30 orders". Those two numbers give **15.2** orders, not
30 (and it is 15.2 whether you compare in J/m³ or kg/m³ — the c² cancels).
N2 already re-derived it as 15.52 for its own configuration. The "30
orders" headline does not follow from its own anchor pair and should be
reconciled or re-sourced by whoever owns the ceiling table.

### 8.2 The positive mass sitting on top (the number that should accompany any ρ\* quote)

u is the **negative Casimir** component only. The stack also contains
iridium (ρ_Ir = 22.56e3 kg/m³) at filling fraction t/(s+t):

| point | fill | plate rest-mass density (kg/m³) | \|ρ\*\| (kg/m³) | ratio |
|---|---|---|---|---|
| (a) 5/5 nm | 0.500 | 1.128e4 | 4.02e-13 | 2.8e16 (16.45 orders) |
| (b) 2.5/1.63 nm | 0.395 | 8.92e3 | 3.69e-12 | 2.4e15 (15.38 orders) |
| **(c) 0.7/0.52 nm** | 0.426 | 9.62e3 | 1.62e-10 | **5.9e13 (13.77 orders)** |

The net stress-energy of any such stack is **overwhelmingly positive**; the
negative part is 13.8–16.5 orders below the positive part, improving by 2.7
orders across the whole floor ladder. Nothing in this report is a
net-negative-energy region, and ρ\* must never be relayed as if it were a
warp-metric source density.

---

## §9 F3 / firewall

* **Static, T = 0 equilibrium Casimir energy density.** No sampling
  function, no duration, no Ford–Roman quantity is computed or claimed. A
  volumetric density is a static Casimir number and is stated as such
  (the same status as every other row in the T1 ceiling table).
* **Static-F3 CI:** pin P7 (envelope gate) — |E_add| ≤ |E_flat,bulk-Ir(s)|
  ·1.02 at every (s,t) on the grid. By the N4 grouping argument a pure-Ir
  stack cannot beat its own bulk pair at the same gap; a violation would be
  a bug. Pin P8: charging tunneling can only reduce |u|. Pin P9: filling the
  gap kills the energy. All green.
* **One F3-class trap avoided and recorded:** the naive "τ = 1 must kill the
  energy" pin *fails* for any material with an interband background if the
  junction medium is free-carrier-only (ratio 0.269, not ~0) — because the
  gap medium then never equals the plate. That is a model-scope artifact,
  not a physical residual binding; the pin is stated correctly as "gap
  filled with the *plate material*" (bound background included → 9.1e-18).
  N3b's version of this pin was exact only because Drude Au has no bound
  part. Anyone extending `--tunneling` to KK-Au or Ir should not read the
  free-carrier τ→1 residue as physics.
* No extraction, no thrust, no timeline. F1–F4 clean.

---

## §10 Reproduce

```
python scripts/t1_floor_volumetric.py --check        # 11 pins, ~10 s
python scripts/t1_floor_volumetric.py --all --json   # tables + record, ~6 min
pytest foundry/tests/test_n8_floor_volumetric.py -q -m "not slow"   # 10 fast
```

Artifact: `data/artifacts/n8/t1_floor_volumetric.json` (72-row u(s,t) grid,
t\* per gap, the three records with all bands, the Ir knee ladder, the
proximity table, the full model-parameter block).

**Uncommitted-dependency handling.** Two of this repo's Ir/Au ε assets were
in flight in concurrent sessions at this commit, so the script is
self-contained by construction:

* `lifshitz_ref.EPS["Ir"]` (Q-9's registry entry) was **uncommitted**. The
  script therefore carries its own copy of the six-significant-figure Ir
  constants with provenance — the same pattern `t1_nonlocal_floor.py` uses
  for the Task-A Au KK constants — and **pin P0 asserts bit-equality against
  the registry whenever the registry has an `Ir` entry** (currently: max rel
  dev 0.0 over ξ ∈ [1e11, 1e19]). The corresponding test skips cleanly if
  Q-9 has not landed. Nothing in this report depends on an uncommitted file.
* The Ir source band (§7.1) rebuilds the audit spines via
  `scripts/t1_ir_eps_ixi.py`, which imports `t1_au_eps_ixi` (Task-A,
  **uncommitted**). That import is wrapped: if it is unavailable the band
  columns are skipped with a warning and the central numbers are unaffected.
  Band columns will move if Task-A's audit revises.

---

## §11 One-paragraph summary (relay-ready)

Stacking the best material we have (iridium) into the best geometry we know
(periodic films at half to three-quarters of the gap thickness), the honest
volumetric negative-energy density is **3.6e4 J/m³ = 4.0e-13 kg/m³ at what
we could actually build today** (5 nm gaps, 5 nm films) — which is 0.83× the
legacy "Casimir at 10 nm" anchor STATE has been quoting, because that anchor
assumed perfect mirrors and plates of zero thickness. Pushing the gap to the
production-litho roadmap (2.5 nm) gives 3.3e5 J/m³, and pushing it to the
true physics floor (0.7 nm, with electron tunneling and nonlocality both
charged) gives **1.5e7 J/m³ = 1.6e-10 kg/m³**, with a defensible range of
7e6–3.5e7 dominated not by any material uncertainty but by ±0.1 nm of
uncertainty in where a metal surface's reflecting plane actually sits.
Volumetrically the sub-nm floor is worth **×400**, not the ×30 the per-area
analysis suggested, because the whole period shrinks with the gap — that
makes it by far the most valuable remaining static knob. Two honest
findings came out of the run that change earlier conclusions slightly:
nonlocality and tunneling are both much weaker for iridium than for the
Drude-gold model they were calibrated on (the reflecting-plane recession is
17× smaller and the tunneling penalty at 0.7 nm is 6 % instead of 25 %), so
for iridium the 0.7 nm floor is set by atomic granularity and adhesion
rather than by tunneling; and the film thickness optimum for iridium is
0.6–0.74× the gap rather than N2's 0.5×. **The bottom line is unchanged and
should be relayed unsoftened: the buildable number is 15.2 orders of
magnitude below the 700 kg/m³ target, the physics floor is 12.6 orders
below, the last 12.6 orders have no identified static mechanism, and the
stack's own iridium outweighs its negative energy by ~14 orders — so this is
a supply-side ceiling measurement, not a step toward a net-negative-energy
region.**
