---
tags: [theorist, t2, demand, soliton, literature, p1, qi, f3]
type: analysis
status: complete
date: 2026-09-03
task: P1 — positive-energy soliton demand audit from the published literature
scripts: scripts/t2_soliton_demand_audit.py
artifacts: data/artifacts/p1/soliton_demand_audit.json
---

# P1 — what the *published* positive-energy solitons actually demand

## §0 Verdict, and verify-briefs

**One-line verdict.** The published positive-energy / "physical" warp-soliton
families demand peak energy densities of **4.3 × 10³⁹ … 2.9 × 10⁴³ J/m³** — the
same 10³⁹–10⁴³ band as this repo's *exotic* T2 optima — but they demand it as
**positive** energy, so they carry **no Ford–Roman-bounded demand at all**. The
branch does not remove the wall; it **moves** it, from a quantum-inequality wall
to an **equation-of-state wall**: every family claiming positive energy needs
matter at **10²² – 10²⁶ kg/m³**, i.e. **5.3 – 9.1 orders above nuclear
saturation** and 4–8 orders above a neutron-star core. The pre-registered falsifier
(|T₀₀|max ≤ 10¹² J/m³) **DOES NOT FIRE**, by ≥ 23.8 orders. This is
confirmation of Q-18 / P1 Test 2 / Q-77, not discovery — but it is the first
time the *papers' own numbers* (rather than repo optimizations of their metric
families) are on the ledger, which is the gap Q-77 §2.1 explicitly left open.

F1–F4 clean. No solver, no Docker. Every number traces to
`python scripts/t2_soliton_demand_audit.py --all` (**12 gates PASS, < 1 s**) and
`data/artifacts/p1/soliton_demand_audit.json`.

**Verify-briefs — three corrections to the dispatch.**

* **0.1 — the N8 supply figure 1.456 × 10⁷ J/m³ is CONFIRMED.** Checked against
  `diary/2026-08-19-n8-floor-volumetric.md`: "1.456e7 J/m³ = 1.62e-10 kg/m³,
  12.64 orders". The full-precision number of record is
  u\* = 1.4559003265700039 × 10⁷ J/m³ (Q-76/Q-77 pin); the brief's 3-figure
  quote agrees to 6.9 × 10⁻⁵ relative (gate G3). No discrepancy.
* **0.2 — the Q-77 cross-check cannot be asserted to ≤ 1 × 10⁻⁶.** Q-77 Table A
  prints |ρ_QI| = 9.2919 × 10⁻³¹ J/m³ to **five significant figures**; the
  attainable agreement is that printing's half-ulp, 5 × 10⁻⁶. Recomputing from
  Δ = 0.424 m, v = 0.1 c gives τ₀ = 1.4143118 × 10⁻⁸ s and
  |ρ_QI| = **9.291909 × 10⁻³¹ J/m³**, dev **1.02 × 10⁻⁶** — i.e. the row is
  reproduced exactly (same A, same formula) and the residual is pure rounding.
  Gate G2b is therefore set at 5 × 10⁻⁶ and says so in its own output.
* **0.3 — the brief's τ = R_soliton/c is not the repo convention and is the
  *more* forgiving of the two only for thin-wall families.** `qi-analysis.md`
  §2.1 fixes τ₀ = Δ/(v c). All three (R/c, Δ/c, Δ/(v c)) are carried per row in
  the artifact; §3 reports R/c and Δ/c as the brief asks and Δ/(v c) alongside.
  Since |ρ_QI| ∝ τ⁻⁴ this choice is worth up to ~7 orders per row, and it is
  reported rather than chosen.

---

## §1 Sources — what was quoted, and from where

| # | paper | id | what was taken | where |
|---|---|---|---|---|
| 1 | Lentz, *Breaking the warp barrier: hyper-fast solitons in Einstein–Maxwell-plasma theory* | CQG **38** 075015 (2021), arXiv:2006.07125 (+ proceedings arXiv:2201.00652) | "E_tot ∼ (few) × 10⁻¹ M_⊙ v_s²" for "central region mean radius **R = 100 m** and average source thickness along the z-axis **w = 1 m**"; scaling "E_tot ∼ C v_s² R²/w"; "The energy density is everywhere positive and therefore satisfies the weak energy condition" | Eq. 23 + discussion; Fig. 3 caption |
| 2 | Bobrick & Martire, *Introducing physical warp drives* | CQG **38** 105017 (2021), arXiv:2102.06824 | Class-I statement "All spherically symmetric positive-energy warp drive solutions … are always subluminal, satisfy the energy conditions"; general shell density w(r) = (1/8πr²)(1 − (r/Λ)′); the QI in their Eq. 4 (identical constant 3/32π²τ₀⁴ to ours) | §3.2, Eqs. 4, 6, 7 |
| 3 | Fuchs, Helmerich, Bobrick, Sellers, Melcher, Martire, *Constant velocity physical warp drive solution* | CQG **41** 095013 (2024), arXiv:2405.02709 | "For a shell with parameters: **R₁ = 10 m, R₂ = 20 m, M = 4.49 × 10²⁷ kg (2.365 Jupiter masses)**"; "**β_warp = 0.02** without any energy condition violation"; "No energy condition violations exist beyond the numerical precision limits that exist at **10³⁴** in this setup"; energy-density axis **0 … 15 × 10³⁹ J/m³** | §3.1 text; §4.1; Figs. 6, 7, 10 |
| 4 | Fell & Heisenberg, *Positive energy warp drive from hidden geometric structures* | CQG **38** 155020 (2021), arXiv:2104.06488 | "**ρ_max ≈ 3.2 × 10²⁶ kg/m³**"; "**E_total ≈ 9.25 × 10⁴³ J**"; "E_⊙ ≈ 1.78 × 10⁴⁷ J"; "More than likely, any attempt to construct this specific configuration will form a black hole" | §3.4 "Numerics" |
| 5 | Helmerich, Fuchs, Bobrick, Sellers, Melcher, Martire, *Analyzing warp drive spacetimes with Warp Factory* | CQG **41** 205001 (2024), arXiv:2404.03095 | Parameters: Alcubierre "v_s = 0.1c, **R = 300 m, σ = 0.015 m⁻¹**"; Lentz-inspired "v_s = 0.1c … **Gaussian smoothing factor of 10 m**"; 1 m grid; "Units are in J/m³"; "metrics like the Lentz-inspired solution … which may exhibit solely positive Eulerian energy density, can still violate the weak energy condition" | §§4–7, Figs. 2–19 |
| 6 | Santiago, Schuster & Visser, *Generic warp drives violate the null energy condition* | PRD **105** 064038 (2022), arXiv:2105.03079 | Sign/structure theorem only: all generic Natário-class drives violate NEC; **no quantitative bound is published** | abstract + main theorem |
| 7 | Rodal, *A warp drive with predominantly positive invariant energy density and global Hawking–Ellis Type I* | arXiv:2512.18008 (2025) | Only **relative** figures: peak proper-energy deficit ≈ 38× smaller than Alcubierre, 2.6 × 10³× smaller than Natário; NEC violation > 60× smaller than Natário; net proper energy "consistent with zero to four decimal places" | abstract |

**Could not be obtained (stated plainly).** (a) **No** paper in this set prints
a peak T₀₀ *number*; every |T₀₀| below is either a figure-axis read or derived
from quoted M/R/Δ/E_tot. (b) Bobrick–Martire 2021 contains **no numerical
example of its own positive-energy shell** (see §2.4). (c) Helmerich et al.
print no powers of ten in text — their energy-density figures are labelled
"Units are in J/m³" but the colorbar values are not machine-readable from the
arXiv text layer, so rows 5–6 of §2 are *derived from their stated metric
parameters*, not read from their plots. (d) Rodal 2025 gives ratios only and
therefore **cannot be entered as a row**. (e) Lentz publishes no per-point
energy density, only E_tot; his ρ is derived here.

---

## §2 Per-family |T₀₀|max — conventions stated

**Unit convention.** Where a paper works in G = c = 1 with the 8πG factored
into the Einstein equation, a density quoted as a curvature (m⁻²) converts as
ρ[J/m³] = ρ[m⁻²]·c⁴/(8πG), with c⁴/(8πG) = **4.815454 × 10⁴² J/m**. None of the
rows below actually required that conversion: rows 1–4 come from masses and
energies already in SI, rows 5–6 are computed directly in SI from the same
prefactor. Nuclear saturation is taken as 2.3 × 10¹⁷ kg/m³ = 2.067 × 10³⁴ J/m³.

| row | family | |T₀₀|max (J/m³) | tag | mass density (kg/m³) | most-negative T₀₀ |
|---|---|---|---|---|---|
| 1 | Lentz 2021, v_s = c | **4.267 × 10⁴¹** | [derived] E_tot/(4πR²w) | 4.75 × 10²⁴ | **0** as published (contested) |
| 2 | Lentz 2021, v_s = 0.1 c | **4.267 × 10³⁹** | [derived], E ∝ v_s² | 4.75 × 10²² | **0** as published (contested) |
| 3 | Fuchs et al. 2024 warp shell | **1.376 × 10⁴⁰** | [derived] Mc²/V_shell; [figread] 1.5 × 10⁴⁰ — agree to **0.037 orders** | 1.53 × 10²³ | **0**; published residual bound ≤ 10³⁴ (double-precision floor) |
| 4 | Fell & Heisenberg 2021 | **2.876 × 10⁴³** | [quoted] ρ_max = 3.2 × 10²⁶ kg/m³ × c² | 3.20 × 10²⁶ | **0** as published (falsified by repo S1-C3) |
| 5 | Helmerich Lentz-inspired (published params) | **1.204 × 10³⁸** | [derived] wall estimator (c⁴/8πG)(v²/4)/Δ², Δ = 10 m | 1.34 × 10²¹ | **> 0 but unquantified** — paper states WEC violation, prints no magnitude |
| 6 | Alcubierre @ Helmerich params (exotic control) | **6.775 × 10³⁵** | [derived] Alcubierre 1994 Eq. 19 peak, σ = 0.015, R = 300 m, v = 0.1c | 7.54 × 10¹⁸ | **6.775 × 10³⁵** (T₀₀ negative wherever nonzero) |

**Range: 6.775 × 10³⁵ … 2.876 × 10⁴³ J/m³** (10^35.83 … 10^43.46). Restricted to
families whose authors *claim* positive energy (rows 1–4): **4.267 × 10³⁹ …
2.876 × 10⁴³ J/m³**.

**2.1 Lentz — brackets, not a point.** E_tot = 0.3 M_⊙ c² v_s² spread over the
boundary shell 4πR²w gives 4.27 × 10⁴¹ J/m³ at v_s = c; spread over the whole
central region (4/3)πR³ it gives 1.28 × 10⁴⁰. The shell figure is the headline
because Lentz's source is shell-localized (his own w is a *source* thickness);
the bulk figure is the lower bracket. Consistency check on his own Eq. 23:
C = E_tot w/(v_s² R² c²/G) = **0.0443**, against his "form factor typically of
order unity" — a factor ~20 tension, flagged, and it moves the row by at most
1.3 orders in the *upward* direction if C really is ~1.

**2.2 Fuchs et al. — the one row with an independent cross-check.** The derived
shell mean density and the figure-axis read agree to 0.037 orders. Two further
sanity numbers, both new here: compactness 2GM/(R₂c²) = **0.3334** (legitimately
relativistic, well inside Buchdahl 8/9), and shell mass density **1.53 × 10²³
kg/m³ ≈ 6.6 × 10⁵ × nuclear saturation**. Their paper's own physicality
requirement — "these pressures are all lower in magnitude than the value of the
energy density" — is satisfied, but nothing in the paper identifies a material.

**2.3 The residual-violation column is the QI-relevant one, and it is empty.**
Rows 1–4 publish **zero** negative T₀₀. That is not a small demand; it is *no*
QI-bounded demand. Rows 1, 2 and 4 are **contested**: Santiago–Schuster–Visser
2022 prove generic Natário-class drives violate the NEC; Helmerich et al. 2024
find the Lentz-inspired construction violates the WEC for non-Eulerian
observers; this repo's R3 reproduces that, and S1-C3 falsified Fell–Heisenberg
on CPU. **None of those papers publishes a magnitude for the negative part**,
so no contested row can be given a violation number from the literature. The
repo's own optimized descendants supply the only such numbers we have
(`lentz_smoothed` 2.2105 × 10⁴⁰ J/m³, Q-77 Table A row 1).

**2.4 Bobrick–Martire 2021 — excluded, with the reason on the record.** BM
publishes **no numerical example of a Class-I positive-energy shell**. Its only
numeric illustration is "For scale, an Earth-mass shell of 10¹⁰ meter radius
will slow down the rate of time by a small fraction of 4·10⁻⁴", and **as
rendered this is internally inconsistent**: GM/(Rc²) for those values is
4.4 × 10⁻¹³, nine orders short of 4 × 10⁻⁴. Two self-consistent repairs exist —
(A) M = M⊕ with R = 11.1 m, (B) R = 10¹⁰ m with M = 2.7 M_⊙ — giving
6.27 × 10³⁷ and 7.70 × 10¹⁹ J/m³ respectively (Δ = R/2 assumed). Neither is
adopted as a row; the BM class is represented numerically by its own explicit
realization, row 3. All three readings are carried in the artifact.

---

## §3 The QI test — and where it does and does not apply

A = 3.717796 × 10⁻⁶² J s⁴ m⁻³ (`qi-analysis.md` §1.2); |ρ_QI(τ)| = A/τ⁴.

| row | τ = R/c (s) | \|ρ_QI\| (J/m³) | τ = Δ/c (s) | \|ρ_QI\| (J/m³) | τ = Δ/(vc) (s) | ratio @R/c | ratio @Δ/c | violation? |
|---|---|---|---|---|---|---|---|---|
| 1 Lentz v=c | 3.336e-7 | 3.003e-36 | 3.336e-9 | 3.003e-28 | 3.336e-9 | 77.15 | 69.15 | **no** |
| 2 Lentz v=0.1c | 3.336e-7 | 3.003e-36 | 3.336e-9 | 3.003e-28 | 3.336e-8 | 75.15 | 67.15 | **no** |
| 3 Fuchs 2024 | 6.671e-8 | 1.877e-33 | 3.336e-8 | 3.003e-32 | 1.668e-6 | 72.87 | 71.66 | **no** |
| 4 Fell–Heisenberg | 3.054e-9 | 4.271e-28 | 3.054e-9 | 4.271e-28 | — | 70.83 | 70.83 | **no** |
| 5 Lentz-inspired | 1.001e-6 | 3.708e-38 | 3.336e-8 | 3.003e-32 | 3.336e-7 | 75.51 | 69.60 | unquantified |
| 6 **Alcubierre control** | 1.001e-6 | 3.708e-38 | 8.895e-7 | 5.939e-38 | 8.895e-6 | **73.26** | **73.06** | **YES** |

Ratios are log₁₀. **Read the "violation?" column before the ratio column.** For
rows 1–4 the ratio is a **scale ratio only**, not a violation ratio: the
Ford–Roman inequality bounds *negative* sampled energy density, so a family
that is positive everywhere is not constrained by it at any τ. Quoting "row 4
is 70.8 orders above its QI ceiling" as if that were a violation would be
F3-adjacent nonsense, and the script refuses to label it as one (`gap_is_violation`
flag; same currency discipline as Q-77 §1.2/§3). Only row 6 — the exotic
control — carries a genuine violation, **73.1–73.3 orders**, which lands inside
the frozen 70.4–75.8 band of Q-77 Table A and is the audit's independent
external check that the machinery is unchanged.

**A methodological point that is new here.** Fuchs et al.'s own stated
numerical floor is 10³⁴ J/m³ (double precision over a 10⁴⁰ signal). Their QI
ceiling at τ = Δ/c is 3.0 × 10⁻³² J/m³. So a double-precision Warp Factory
evaluation is **66 orders of magnitude too coarse** to certify that a solution's
residual negative energy is QI-compliant. "No energy condition violations
beyond numerical precision" is a true and useful statement about the classical
solution; it is not, and cannot be made into, a statement about quantum
inequalities. Any future zero-violation claim needs an analytic positivity
argument, not a finer grid.

---

## §4 Against the N8 supply floor — and against matter

u\* = 1.4559003 × 10⁷ J/m³ (N8 certified, 0.7 nm, per cell).

| row | log₁₀(\|T₀₀\|max/u\*) | log₁₀(\|T₀₀\|max/ρ_nuclear) |
|---|---|---|
| 1 Lentz v=c | 34.47 | **7.31** |
| 2 Lentz v=0.1c | 32.47 | **5.31** |
| 3 Fuchs 2024 | 32.98 | **5.82** |
| 4 Fell–Heisenberg | 36.30 | **9.14** |
| 5 Lentz-inspired | 30.92 | **3.77** |
| 6 Alcubierre control | 28.67 | **1.52** |

**The N8 column is reported because the brief asks, and it is the wrong
comparison for rows 1–5.** Casimir is a *negative*-energy supply; the supply
side for a positive-energy soliton is ordinary matter, not vacuum engineering.
The right-hand column is the one that bites: **the published positive-energy
solitons need matter 5.3 – 9.1 orders denser than nuclear saturation**
(3–9 orders above a neutron-star core, ~10¹⁸ kg/m³). Fell & Heisenberg say so
themselves — "any attempt to construct this specific configuration will form a
black hole". So the branch's honest status is:

> **The positive-energy soliton branch does not remove the wall. It exchanges a
> ~70-order quantum-inequality wall for a ~5–9-order equation-of-state wall.**

That exchange is a real improvement in kind (an EoS wall is a materials
question, not a theorem), and it is *worse* than the 12.64-order supply gap on
the Casimir side only for Fell–Heisenberg; Fuchs et al. at 5.8 orders above
nuclear is the least-demanding published configuration on this axis. Nothing
here says that is achievable — no known matter exceeds ~10¹⁸ kg/m³ without
collapse — but it is the first time the branch's demand has been priced in the
currency it actually pays in.

---

## §5 Falsifier — pre-registered by the brief

> *Falsifier: any family with |T₀₀|max ≤ 10¹² J/m³.*

**DOES NOT FIRE**, for every family, in every reading.

* Minimum over all six rows: **6.775 × 10³⁵ J/m³** (Alcubierre control),
  **+23.83 orders** above threshold — the nearest miss.
* Minimum over the positive-energy-claiming families: **4.267 × 10³⁹ J/m³**
  (Lentz at v_s = 0.1 c), **+27.63 orders**.
* Excluded BM illustration: under repair A **6.27 × 10³⁷** (+25.8), under repair
  B **7.70 × 10¹⁹** (+7.9) — both clear. Only the *internally inconsistent*
  literal reading (M⊕ at R = 10¹⁰ m) gives 8.54 × 10¹⁰ J/m³, which would fire;
  it is excluded because it fails its own paper's stated 4 × 10⁻⁴ time-rate by
  nine orders, not because it is inconvenient. **This is stated so the verdict
  cannot be accused of survivorship: the one sub-threshold number in the entire
  literature set is a typo.** (Gate G10.)
* The verdict is robust to the τ choice (τ enters no row of the falsifier) and
  to the Lentz volume convention (bulk bracket 1.28 × 10⁴⁰ still +28.1).

---

## §6 What this adds beyond Q-18 / P1 Test 2 / Q-77

Honestly: **mostly confirmation, with two genuinely new items.** Q-18 and P1
Test 2 ledgered the on-disk families; Q-77 added three more rows plus the
NEC-currency branch and stated in its §2.1 that the *published* Lentz and
Bobrick–Martire numbers were never entered. This report enters them, and they
land where the frozen record predicted: the published families' peak densities
(10³⁹–10⁴³ J/m³) sit inside the same band as the repo's optimized descendants
(10³⁹–10⁴¹), and the one exotic control row reproduces Q-77's 70–76-order
violation band to within its own conventions. The frozen verdict was not an
artifact of the repo's optimizer. The two new things are (i) the observation
that the published positive-energy families' demand should be priced against
*nuclear density*, not against the Casimir floor, and that in that currency the
branch's wall is 5.3–9.1 orders rather than 32–36; and (ii) the precision
argument in §3 — a double-precision numerical energy-condition check sits ~66
orders above the QI ceiling, so **no Warp Factory-class computation can ever
certify QI compliance**, only classical energy conditions. Neither changes a
project verdict. Neither is a supply-side order.

---

## §7 Script output (verbatim)

```
gate battery
  [PASS] G1 QI constant: A = 3.717796e-62 J s^4 m^-3 vs qi-analysis 1.2 3.717796e-62
  [PASS] G2a Q-77 tau: tau = 1.414312e-08 s vs printed 1.4140e-08 (dev 2.20e-04)
  [PASS] G2b Q-77 rho_QI: 9.291909e-31 vs printed 9.2919e-31 (dev 1.02e-06; 5-sf half-ulp = 5e-6)
  [PASS] G3 N8 floor: u* = 1.4559003e+07 J/m^3 vs brief's 1.456e7 (dev 6.85e-05) - brief CONFIRMED
  [PASS] G4a direction vs QI: all gaps >= 0 (offenders: [])
  [PASS] G4b direction vs N8: all gaps >= 0 (offenders: [])
  [PASS] G5 Fuchs derived vs figure-read: derived 1.376e+40 vs figread 1.5e+40 (0.037 orders)
  [PASS] G6 tau^-4 scaling: factor 3 in tau -> 81.000000
  [PASS] G7 Fuchs compactness: 2GM/(R2 c^2) = 0.3334 < Buchdahl 8/9
  [PASS] G8 Lentz form factor: C = E_tot w/(v^2 R^2 c^2/G) = 0.0443 (paper says 'order unity')
  [PASS] G9 falsifier direction: min |T00|max = 6.775e+35 J/m^3 > 1e+12 (+23.83 orders)
  [PASS] G10 BM repairs clear threshold: literal 8.54e+10; repair A 6.27e+37; repair B 7.70e+19

ALL GATES PASS

family                               |T00|max     kg/m^3      tau_R    |rhoQI|   gapQI   gapN8   /nuc  neg?
-----------------------------------------------------------------------------------------------------------
lentz2021_vs1                       4.267e+41  4.748e+24  3.336e-07  3.003e-36   77.15   34.47   7.31    no
lentz2021_vs0.1                     4.267e+39  4.748e+22  3.336e-07  3.003e-36   75.15   32.47   5.31    no
fuchs2024_warpshell                 1.376e+40  1.531e+23  6.671e-08  1.877e-33   72.87   32.98   5.82    no
fell_heisenberg2021                 2.876e+43  3.200e+26  3.054e-09  4.271e-28   70.83   36.30   9.14    no
helmerich2024_lentz_inspired        1.204e+38  1.339e+21  1.001e-06  3.708e-38   75.51   30.92   3.77    no
helmerich2024_alcubierre            6.775e+35  7.538e+18  1.001e-06  3.708e-38   73.26   28.67   1.52   YES

  gapQI is a VIOLATION ratio only for rows marked neg?=YES;
  for positive-energy rows it is a scale ratio only (no QI demand).

|T00|max range: 6.775e+35 .. 2.876e+43 J/m^3 (10^35.83 .. 10^43.46)
falsifier (<= 1e+12 J/m^3): DOES NOT FIRE; nearest miss helmerich2024_alcubierre at +23.83 orders
```

---

## §8 References

* Alcubierre, *CQG* **11** L73 (1994).
* Bobrick & Martire, *CQG* **38** 105017 (2021), arXiv:2102.06824.
* Fell & Heisenberg, *CQG* **38** 155020 (2021), arXiv:2104.06488.
* Ford & Roman, *PRD* **51** 4277 (1995); *PRD* **60** 104018 (1999).
* Fuchs, Helmerich, Bobrick, Sellers, Melcher & Martire, *CQG* **41** 095013 (2024), arXiv:2405.02709.
* Helmerich, Fuchs, Bobrick, Sellers, Melcher & Martire, *CQG* **41** 205001 (2024), arXiv:2404.03095; Warp Factory toolkit arXiv:2404.10855.
* Lentz, *CQG* **38** 075015 (2021), arXiv:2006.07125; proceedings arXiv:2201.00652.
* Pfenning & Ford, *CQG* **14** 1743 (1997).
* Rodal, arXiv:2512.18008 (2025) — ratios only, not enterable.
* Santiago, Schuster & Visser, *PRD* **105** 064038 (2022), arXiv:2105.03079.
* Repo: `docs/qi-analysis.md`; Q-18 `2026-08-27-t2-demand-side.md`; P1 Test 2
  `2026-09-10-p1-test2-demand-ceiling.md`; Q-77
  `2026-08-30-q77-demand-crossing-audit.md`; N8 floor
  `diary/2026-08-19-n8-floor-volumetric.md`.

**F1–F4 compliance.** F1 — no vacuum-energy extraction is proposed or implied.
F2 — no reactionless thrust; every family here is a GR source problem, and BM's
own conclusion that "any warp drive requires propulsion" is noted. F3 — no QI
violation is claimed as a result; the one violating row is the exotic control
and is reported as a violation of *demand*, and positive-energy rows are
explicitly excluded from violation-ratio language. F4 — no date, no timeline,
no portal claim.
