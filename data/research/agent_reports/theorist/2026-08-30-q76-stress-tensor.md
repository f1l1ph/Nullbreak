---
tags: [theorist, t1, t2, casimir, stress-tensor, nec, qi, f3, q76]
type: analysis
date: 2026-08-30
status: complete
---

# Q-76 — the full Casimir stress tensor (ρ, p_∥, p_z) at s = 5 / 2.5 / 1 / 0.7 nm

**Task (roadmap P1 Test 1, extended).** Write down all three components of the
Casimir stress tensor for (a) the flat iridium half-space pair and (b) the N8
floor stack, at four gaps, with anisotropy ratios, NEC combinations, and
propagated confidence bands. F3 gate: a zero/negative NEC minimum is flagged
VERIFY-REQUIRED.

**One-line verdict.** The whole 24-row table collapses onto **one number per
row** — the anisotropy η = p_z/ρ — because tracelessness of the vacuum gap
field forces the exact identities

$$\rho + p_z = (1+\eta)\,\rho,\qquad \rho + p_\parallel = \tfrac{3-\eta}{2}\,\rho .$$

η runs **1.93 – 2.50** across every geometry and gap measured here, always
**below the perfect-mirror value 3**, so **both** NEC combinations are
negative everywhere: the in-plane NEC deficit exists *only* because iridium is
not a perfect conductor, and it is proportional to the distance from the
retarded limit, (3 − η)/2. The F3 flag fires on all 12 configurations and is
**discharged**: this is Brown–Maclay textbook physics, it reproduces the
analytic PEC limit to 1.1 × 10⁻⁵, it reproduces the frozen N8 floor
u\* = 1.4559003 × 10⁷ J/m³ **bit-for-bit (dev 0.00e+00)**, and every row sits
5.8–49× below the Ford–Roman ceiling on its own light-crossing time.

**F1–F4 clean.** Static T = 0 equilibrium numbers, no QI claim, no capability
claim, no frozen number moved: 12.6356 / ±0.1411 / 15.24 are untouched (the
0.7 nm record row is *reproduced*, not recomputed differently).

---

## 0. Verify-brief — two corrections to the dispatch

Per the standing practice of checking a relayed brief against the frozen
record, two items in the Q-76 dispatch do not match.

**(1) The PEC-limit sign convention in the dispatch is inverted.** The
dispatch states "for the ideal Casimir vacuum between plates,
T^μ_ν = diag(ρ, p_∥, p_∥, p_z) with **p_z = −3ρ and p_∥ = ρ**". In the
repo's convention of record (Q-18; p < 0 = tension, p > 0 = compression,
signature (−,+,+,+)) the Brown & Maclay (1969) tensor is

$$\rho = -\frac{\pi^2\hbar c}{720\,s^4},\qquad p_z = +3\rho,\qquad p_\parallel = -\rho .$$

The two differ by an overall sign on the pressures, i.e. they are the same
tensor written with opposite pressure conventions — **not** a different
physical claim. But taken literally with ρ < 0, the dispatch's form gives
ρ + p_∥ = 2ρ < 0, i.e. an *in-plane* NEC violation for the ideal PEC gap,
which is wrong: the PEC Casimir vacuum **saturates** NEC transversally
(ρ + p_∥ = 0 exactly) and violates it **only along the plate normal**
(ρ + p_z = 4ρ < 0). This report uses the repo convention throughout; it is
pinned by gate G5 and by `test_pec_limit_is_brown_maclay_in_the_repo_sign_convention`.

**(2) "N8 = Ir / 0.7 nm / vac / 0.52 nm" is the s = 0.7 nm row only.** The N8
stack is a 1-D planar periodic multilayer [Ir film t | vacuum gap s]^∞ whose
film thickness is *re-optimised at every gap*. The specification of record is
`data/artifacts/n8/t1_floor_volumetric.json → table.t_star`, at full
precision:

| s (nm) | t\*(local) nm | t\*(record) nm | u\*(record) J/m³ |
|---|---|---|---|
| 0.7 | 0.4848328986254084 | **0.5202843282806653** | **1.4559003265700039e7** |
| 1.0 | 0.6858556251677643 | 0.6978860955184769 | 5.320875658011141e6 |
| 2.5 | 1.6230029854462804 | 1.6345146164663802 | 3.312185284750613e5 |
| 5.0 | 2.9731796172897558 | 2.9843133811821780 | 3.8793633994153184e4 |

Q-18's `scripts/t1_stress_tensor.py` used 3–4 s.f. roundings of the
*corrected* column (0.520 / 0.698 / 1.635 / 2.984) for **both** paths; this
report uses each path's own t\* at full precision, which is why the local-path
rows differ slightly from Q-18's (e.g. ρ_gap(0.7) = −2.7022e7 here at
t\*_local = 0.48483 vs −2.7789e7 at t = 0.520). Both are correct at their own
t; the Q-18 rows are reproduced exactly as a gate (G8b).

---

## 1. Method and conventions

### 1.1 What is exact and what is a convention

* **p_z = T_zz in the gap = −dE/ds is exact and convention-free.** In static
  equilibrium ∂_z T_zz = 0, so the normal stress is uniform across the gap
  *and continuous through the films*, and equals minus the derivative of the
  interaction energy per area. It is computed two independent ways — a direct
  Lifshitz pressure integral (differentiating the log1p integrand
  analytically, so no cancellation of large numbers) and a central difference
  of E — which agree to **5.1 × 10⁻⁵** at every gap (gate G6). Pressure being
  the better-converged route, as the dispatch specifies, is visible in the
  band table: the direct integral's grid sensitivity is 5 × 10⁻⁶ while the
  finite-difference route carries 5 × 10⁻⁵.
* **ρ̄ = E/s is a gap-attributed mean density, not a local field value.** It
  is exact only for PEC mirrors; for dispersive mirrors part of the
  interaction energy sits *inside* the metal, so E/s is an attribution and it
  is an **upper** bound on the in-gap field energy. Every ratio built on ρ̄
  inherits that convention. (Unchanged from Q-18; stated, not hidden.)
* **p_∥ = (ρ̄ − p_z)/2** follows from tracelessness of the source-free EM
  field in the vacuum gap, T^μ_μ = −ρ + 2p_∥ + p_z = 0 (residual **exactly
  0.0**, gate G11). This holds for *any* mirror material, *any* separation and
  *any* geometry, because it is conformal invariance of the free Maxwell field
  in the gap region.
* **η ≡ p_z/ρ̄ = −d ln|E|/d ln s** — the local power law, verified against a
  numerical log-derivative to 1.0 × 10⁻⁷ (gate G7b). η = 3 exactly for PEC.
* **Per-cell stack quantities:** ρ_cell = E_add/(s+t); p_z,cell = p_z (T_zz is
  continuous through the films); p_∥,cell = p_∥,gap · s/(s+t) — the films are
  credited with *zero* lateral Casimir stress. This is Q-18's convention and
  it is why w_z,cell can exceed 3; it is a bookkeeping choice, not physics.

### 1.2 Machinery

`scripts/t1_q76_stress_tensor.py`. The pair quadrature is a *parameterised*
copy of `scripts/lifshitz_ref.py` / `scripts/t1_stress_tensor.py` — parameters
exposed so the grid can be refined, defaults reproducing the record machinery
**bit-for-bit** (gates G1/G2, dev exactly 0.0). The stack uses N8's own
two-sided TMM (`scripts/t1_floor_volumetric.py`, M = 24 periods, GL-64 per
axis) with the gap pressure taken as −dE/dd of
[new plate | gap d | frozen semi-infinite stack], which isolates the stress in
**one** gap. The record path carries the N3 SRM reflection-plane shift and the
N3b worst-variant QCM tunneling, both **re-evaluated at the displaced gap**,
so the full s-dependence enters the pressure. The Ir ε(iξ) of record is used
byte-untouched (imported, never re-fitted).

**Gate battery: 40/40 PASS** (`--check`, 12 s). G1–G2 record machinery
bit-for-bit; G3–G5 PEC limit; G6 pressure two ways; G7 Ir audit pin + η
identity; G8 frozen Q-18/P1 artefact rows (dev 0.0); G9 N8 floor
(u\*, ρ_cell, 12.635629653588119 orders — dev 0.0); G10 stack → pair as
t → 50 nm; G11 tracelessness; G12 N8 local u pins; G13 Ford–Roman anchor of
record (cτ = 2.13 nm); G14 QI-yardstick calibration; G15 frozen traceless
shape ceiling. Unit tests: `foundry/tests/test_q76_stress_tensor.py`,
**27 pins, 7.5 s**; repo fast suite 160 passed.

---

## 2. Results — flat Ir half-space pair (local ε of record)

Densities J/m³ = Pa (1 J/m³ ≡ 1 Pa; pressures are quoted in the same
numbers). ρ < 0 = negative energy density; **p < 0 = tension, p > 0 =
compression**. ± rows are the relative **numerical** band (§4).

| s (nm) | ρ (J/m³) | p_z (Pa) | p_∥ (Pa) | p_z/ρ | p_∥/ρ | ρ+p_∥ | ρ+p_z | E/A (J/m²) | E/E_PEC |
|---|---|---|---|---|---|---|---|---|---|
| 5.0 | −8.2585e4 | −1.87311e5 | +5.2363e4 | **2.2681** | −0.6341 | −3.0222e4 | −2.6990e5 | −4.12925e−4 | 0.1191 |
| 2.5 | −7.6736e5 | −1.66270e6 | +4.4767e5 | **2.1668** | −0.5834 | −3.1969e5 | −2.4301e6 | −1.918394e−3 | 0.0692 |
| 1.0 | −1.33228e7 | −2.76041e7 | +7.1406e6 | **2.0719** | −0.5360 | −6.1822e6 | −4.0927e7 | −1.332282e−2 | 0.0307 |
| 0.7 | −3.96786e7 | −8.12904e7 | +2.08059e7 | **2.0487** | −0.5244 | −1.88727e7 | −1.20969e8 | −2.777502e−2 | 0.0220 |
| ± (rel) | 5–7e−6 | 5–6e−6 | 5e−6 | 1e−7…8e−7 | 3e−7…2e−6 | 6e−6…1e−5 | 5–6e−6 | — | — |

PEC reference at the same gaps (ρ_PEC = −π²ħc/720s⁴, p_z = 3ρ, p_∥ = −ρ):
−6.9344e5 / −1.10950e7 / −4.33398e8 / −1.80507e9 J/m³ at 5 / 2.5 / 1 / 0.7 nm.

**Reading.**

* **η rises monotonically with gap** — 2.0487 → 2.0719 → 2.1668 → 2.2681 — and
  stays below 3 everywhere. This is the van-der-Waals→retarded crossover seen
  in the stress tensor rather than in the energy: at 0.7 nm iridium is much
  closer to the non-retarded s⁻² law than to the retarded s⁻³ one. The
  monotonicity is a pinned test, not an observation
  (`test_anisotropy_rises_monotonically_toward_the_pec_value`).
* **The ideal-mirror deficit compounds in magnitude** — at 0.7 nm the pair
  delivers only **2.2 %** of the PEC energy, at 5 nm 11.9 % — **but not in
  shape** (§6.1): moving *away* from η = 3 is what the demand side wants.
* **NEC is violated on both axes, by very different amounts.** |ρ+p_z| =
  (1+η)|ρ̄| = **3.05 ×** |ρ̄| at 0.7 nm; |ρ+p_∥| = (3−η)/2 · |ρ̄| = only
  **0.48 ×** |ρ̄|. The normal direction is where the Casimir vacuum does its
  work — reproducing Q-18's "+0.48 to +0.71 orders, a factor not orders".

---

## 3. Results — N8 periodic Ir/vacuum stack

### 3.1 Local-ε path (no SRM, no tunneling), each gap at its own t\*_local

| s (nm) | t\* (nm) | ρ_gap | p_z | p_∥,gap | p_z/ρ | p_∥/ρ | ρ+p_∥ | ρ+p_z | ρ_cell | p_∥,cell |
|---|---|---|---|---|---|---|---|---|---|---|
| 5.0 | 2.9732 | −6.2149e4 | −1.53984e5 | +4.5917e4 | **2.4776** | −0.7388 | −1.6232e4 | −2.1613e5 | −3.8974e4 | +2.8795e4 |
| 2.5 | 1.6230 | −5.5100e5 | −1.34051e6 | +3.9476e5 | **2.4329** | −0.7164 | −1.5624e5 | −1.89151e6 | −3.3410e5 | +2.3936e5 |
| 1.0 | 0.6859 | −9.1682e6 | −2.19606e7 | +6.3962e6 | **2.3953** | −0.6977 | −2.7720e6 | −3.11288e7 | −5.4383e6 | +3.7940e6 |
| 0.7 | 0.4848 | −2.70219e7 | −6.45115e7 | +1.87448e7 | **2.3874** | −0.6937 | −8.2772e6 | −9.15334e7 | −1.59646e7 | +1.10744e7 |
| ± (rel) | | 3e−8…2e−6 | 7.0e−4 | 1.2e−3 | 7.0e−4 | 1.2e−3 | 2.7e−3 | 4.9e−4 | | |

### 3.2 RECORD path (N3 SRM shift + N3b worst-variant tunneling) — the certified floor

| s (nm) | t\* (nm) | ρ_gap | p_z | p_∥,gap | p_z/ρ | p_∥/ρ | ρ+p_∥ | ρ+p_z | ρ_cell (= −u\*) | orders to 700 kg/m³ |
|---|---|---|---|---|---|---|---|---|---|---|
| 5.0 | 2.9843 | −6.1948e4 | −1.55110e5 | +4.6581e4 | **2.5039** | −0.7519 | −1.5367e4 | −2.17058e5 | −3.87936e4 | 15.2100 |
| 2.5 | 1.6345 | −5.4777e5 | −1.34801e6 | +4.0012e5 | **2.4609** | −0.7304 | −1.4765e5 | −1.89578e6 | −3.31219e5 | 14.2786 |
| 1.0 | 0.6979 | −9.0342e6 | −2.16379e7 | +6.3018e6 | **2.3951** | −0.6975 | −2.7324e6 | −3.06721e7 | −5.32088e6 | 13.0728 |
| **0.7** | **0.5203** | **−2.53802e7** | **−4.89522e7** | **+1.17860e7** | **1.9288** | **−0.4644** | **−1.35942e7** | **−7.43324e7** | **−1.4559003e7** | **12.63563** |
| ± (rel) | | 1e−8…7e−7 | 1.1–3.0e−3 | 2.2–4.9e−3 | 1.1–3.0e−3 | 2.2–4.9e−3 | 1.9e−3…1.5e−2 | 7e−4…2.1e−3 | | |

Per cell at 0.7 nm: p_∥,cell = +6.76089e6, w_z,cell = 3.3623, ρ+p_z|cell =
−6.35112e7, ρ+p_∥|cell = −7.79811e6.

**Reconciliation with the certified supply density (dispatch requirement).**
ρ_cell on the record path *is* −u\* by construction: ρ_cell = E_add/(s+t) and
u\* = |E_add|/(s+t). The computed value at (0.7, 0.5202843282806653) is
**−1.4559003265700039 × 10⁷ J/m³**, i.e. **dev 0.00e+00** against the frozen
N8 record, and orders_to_700kg = **12.635629653588119**, dev 0.00e+00 (gate
G9). No discrepancy to explain. Note that the gap-attributed ρ̄ at the same
row is −2.538 × 10⁷ J/m³: the factor s/(s+t) = 0.5738 between the two is a
*convention*, not a physics disagreement, and both are reported.

**Reading.**

* **The stack gap is stiffer than the pair gap.** At every gap the periodic
  stack has larger η than the flat pair (2.39 vs 2.05 at 0.7 nm, local path):
  the neighbouring cells add s-dependence to the gap's energy that a
  half-space pair does not have.
* **The record path's anisotropy is flat in s except at 0.7 nm, where
  tunneling breaks it.** The N3b junction transmission on the record path is
  τ = 7.1e−52 / 1.6e−13 / 7.2e−6 / **2.5e−4** at s = 5 / 2.5 / 1 / 0.7 nm — it
  is *numerically irrelevant above 1 nm*, so those rows are pure SRM and sit
  ~1 % above their local counterparts (η 2.478 → 2.504 at 5 nm). At 0.7 nm the
  junction becomes active and **η drops 19 %, 2.387 → 1.929**, because the
  tunneling suppression grows as the gap shrinks and therefore *flattens*
  d|E|/ds. The N3b correction therefore does not merely shave the magnitude of
  the floor (SRM + tunneling together cost 8.8 % of u at 0.7 nm, N8 table:
  1.59646e7 → 1.45590e7); it makes the floor cell's stress tensor the **least
  PEC-like** configuration in the whole table — which, as §6.1 shows, is the
  direction the demand side actually rewards.
* **Sign structure is identical everywhere**: ρ < 0, p_z < 0 (tension along
  the normal), p_∥ > 0 (in-plane compression). Forced by tracelessness: a
  traceless tensor with ρ < 0 and p_z < 0 *must* have p_∥ > 0.

---

## 4. Confidence bands

### 4.1 Numerical (quadrature / truncation / step)

Bands are the max relative deviation of each quantity over refinement
variants, taken against the record grid.

| geometry | variants probed | driver of the band | ρ | p_z, p_∥ | η, w_∥ | ρ+p_∥ |
|---|---|---|---|---|---|---|
| flat pair | n = 200/400/800 log-grid points per axis; extents (1e11,1e19)×(1e4,1e12) vs (1e10,1e20)×(1e3,1e13) | grid extent + order jointly (`n800+wide`) | 5.3–7.0e−6 | 5.1–6.2e−6 | 1.3e−7 – 1.6e−6 | 5.6e−6 – 9.6e−6 |
| stack, local | GL n = 48/64/96, M = 24/48 periods, FD step h/2 and 2h | **the FD step** (2h) | 3e−8 – 1.8e−6 | 7.0e−4 – 1.2e−3 | 7.0e−4 – 1.2e−3 | 2.7e−3 – 3.5e−3 |
| stack, record | GL n = 64/96, M = 24/48, FD step h/2 and 2h | **the FD step** (2h) | 1.1e−8 – 6.5e−7 | 1.1e−3 – 4.9e−3 | 1.1e−3 – 4.9e−3 | 1.9e−3 – 1.5e−2 |

* The **energy** is converged at the 1e−6…1e−8 level everywhere; the
  **pressure** is limited by whichever route is used. For the pair the direct
  pressure integral inherits the energy's convergence (5e−6) — this is the
  concrete sense in which "pressure is better converged", and it is why the
  pair rows carry bands three orders tighter than the stack rows, which have
  no direct pressure integral through the TMM and must use a finite
  difference.
* The **worst** band in the whole table is ρ+p_∥ on the record path at 5 nm
  (1.5 × 10⁻²), because ρ+p_∥ = (3−η)ρ/2 is a *difference* against 3 and 5 nm
  is the row closest to the PEC value — a small absolute error in η is a large
  relative error in the cancellation. Even there the sign and order of
  magnitude are safe by three decades.
* Cross-check, not a band: direct p_z vs −dE/ds for the pair agrees to
  **5.1 × 10⁻⁵** at all four gaps (gate G6). The residual is the FD step, not
  the integrals.

### 4.2 Material (Ir ε source systematic) — the important result of §4

Recomputing the pair on the three Ir audit spines (`spineA` = model of record,
`spineB`, `renorm`):

| s (nm) | ρ spineA | ρ spineB | ρ renorm | ρ span | η spineA | η spineB | η renorm | **η span** |
|---|---|---|---|---|---|---|---|---|
| 5.0 | −8.2589e4 | −7.8606e4 | −9.7324e4 | ×0.952…1.178 | 2.2681 | 2.2572 | 2.3048 | **−0.48 %…+1.62 %** |
| 2.5 | −7.6734e5 | −7.2569e5 | −9.2593e5 | ×0.946…1.207 | 2.1666 | 2.1591 | 2.1973 | **−0.35 %…+1.42 %** |
| 1.0 | −1.3322e7 | −1.2537e7 | −1.6436e7 | ×0.941…1.234 | 2.0721 | 2.0686 | 2.0897 | **−0.17 %…+0.85 %** |
| 0.7 | −3.9679e7 | −3.7301e7 | −4.9223e7 | ×0.940…1.240 | 2.0490 | 2.0466 | 2.0621 | **−0.12 %…+0.64 %** |

**The anisotropy is 20–200× more robust to the ε source systematic than the
magnitude is.** The ρ span reproduces N8's own `ir_band_ratios`
(0.9400 / 1.2503) to three decimals — as it must, since ρ̄ ∝ E — but η moves
by well under 2 % on the same spines. Consequence for the demand-side
programme: **the shape statements (η ≈ 2, p_∥ > 0, ρ+p_∥ = (3−η)ρ/2) are
model-robust conclusions, while every magnitude statement carries the record's
±0.1411-order band.** Any future supply-vs-demand crossing audit should be
built on the ratios, not on |ρ|, wherever it has the choice.

The full ±0.1411-order band of record (from N8's ε spines, reflection plane,
film systematics) applies unchanged to ρ and to the two NEC combinations; it
is **not** re-derived here and nothing in this report moves it.

---

## 5. The F3 gate

**Flag raised on all 12 configurations** (4 gaps × {pair, stack-local,
stack-record}): the NEC minimum, min over null directions of
T_{μν}k^μk^ν = ρ + min_i p_i, is negative in every row, and the minimising
axis is the plate normal in every row.

| row | NEC min (J/m³) | axis | cτ_sat (nm) | density margin vs FR ceiling |
|---|---|---|---|---|
| pair 5.0 | −2.6990e5 | z | 7.766 | ×5.8 |
| pair 2.5 | −2.4301e6 | z | 4.448 | ×10.0 |
| pair 1.0 | −4.0927e7 | z | 2.179 | ×22.5 |
| pair 0.7 | −1.20969e8 | z | 1.659 | ×31.5 |
| stack-local 5.0 → 0.7 | −2.1613e5 → −9.1533e7 | z | 8.338 → 1.826 | ×7.7 → ×46.3 |
| stack-record 5.0 → 0.7 | −2.17058e5 → −7.43324e7 | z | 8.344 → 1.855 | ×7.8 → ×49.3 |

**Discharged, three independent ways.**

1. **It is the analytic limit.** Driving ε → 10⁸ reproduces Brown & Maclay's
   PEC tensor to 1.1 × 10⁻⁵: η → 3.00002, w_∥ → −1.00001, ρ+p_∥ → 0 (1.1e−5
   of |ρ|), ρ+p_z → 4ρ. A negative NEC minimum equal to 4ρ is the textbook
   property of the Casimir vacuum — this is the repo's own ground truth
   ("negative energy exists: Casimir"), not a discovery.
2. **It reproduces the frozen floor bit-for-bit.** u\*, ρ_cell and
   orders_to_700kg at the record row all match the committed N8 artefact to
   dev 0.00e+00 (gate G9). A bug large enough to fake a NEC minimum would not
   leave the energy invariant to 16 digits.
3. **No quantum inequality is violated.** With the Ford–Roman constant of
   record, ρ_QI(τ) = −A/τ⁴, A = 3.717796e−62 J·s⁴/m³ (`docs/qi-analysis.md`
   §1.2), and the gap's own light crossing time τ = s/c, every row is
   compliant, by ×5.8 to ×49 in density.

**And the yardstick is calibrated** (new, exact, gate G14): for an ideal PEC
gap the ratio

$$\frac{|\rho_{\rm QI}(s/c)|}{|\rho_{\rm PEC}|} = \frac{3\hbar c/(32\pi^2 s^4)}{\pi^2\hbar c/(720 s^4)} = \frac{2160}{32\pi^4} = \frac{67.5}{\pi^4} = 0.69296$$

is a **pure number** — ħ, c and s all cancel — so the *ideal* Casimir vacuum
sits a factor **π⁴/67.5 = 1.4431 above** the naive crossing-time Ford–Roman
ceiling at every separation, i.e. (cτ_sat/s)_PEC = 0.9124 < 1. That is a
property of the yardstick, not a violation: the Ford–Roman τ⁻⁴ bound is a
statement about energy density sampled along an inertial worldline in
*Minkowski* vacuum, whereas the applicable rigorous bound for a static
Casimir configuration is the spatial/difference QEI (Fewster & Eveson, PRD 58,
084010 (1998)), which the Casimir vacuum satisfies by construction. The number
is useful precisely because it fixes the scale: a row at margin ×30 is a
factor ≈ 43 below where the *best physically possible* mirror pair would sit.
It also explains, without hand-waving, STATE's "static supply is already
QI-saturated, cτ = 2.13 nm" — reproduced here to 5.5 × 10⁻⁴ (gate G13).

**VERDICT: VERIFY-REQUIRED raised on all 12 rows and DISCHARGED. Expected
Casimir physics; no QI violation; no bug-class finding. F3 intact.**

---

## 6. What this does and does not unlock

**It completes the supply-side equation of state at four gaps**, which is the
stated prerequisite for a supply-vs-demand crossing audit (Q-77). The demand
side and the shape comparison already exist
(`2026-08-29-p1-test1-tmuv.md`, `2026-08-29-p1-t_mu_nu-n8-stack.md`): the
convention-matched best-case overlap with a thin Alcubierre wall is
**cos 0.862544** (30.40°) for the N8 record cell, **99.66 %** of the
closed-form traceless ceiling √3/2, and the three structural obstructions
(trace, sign pattern, momentum density) are unchanged by anything here.
**This report does not move the 32.3-order magnitude gap or the shape ceiling;
it supplies the gap-resolved inputs and their error bars.**

### 6.1 The η(s) table read against the frozen shape ceiling

Because the frozen ceiling is a closed form in η alone —
cos θ(η) = (1+3η)/(√12·√(3/2 − η + 3/2 η²)), maximal at **η\* = 5/3** with
cos θ_max = √3/2 — every row of §2–§3 can be scored directly:

| row | η | cos θ (exact thin-wall limit) | % of ceiling |
|---|---|---|---|
| ideal PEC gap | 3.0000 | 0.833333 | 96.23 % |
| stack record 5.0 nm | 2.5039 | 0.847767 | 97.89 % |
| stack local 0.7 nm | 2.3874 | 0.851221 | 98.29 % |
| pair 5.0 nm | 2.2681 | 0.854680 | 98.69 % |
| pair 0.7 nm | 2.0487 | 0.860510 | 99.36 % |
| **stack RECORD 0.7 nm** | **1.9288** | **0.863133** | **99.67 %** |
| shape optimum | 5/3 | 0.866025 | 100 % |

(The frozen table quotes 0.859888 and 0.862544 for the last two against its
numerical σR = 1000 wall; the 6 × 10⁻⁴ offset from the values above is that
wall's own convergence to the thin-wall limit, which the frozen report
already documents as 5.8 × 10⁻⁴. Nothing is superseded.)

Two corrections to intuition fall out:

* **Closing the gap improves magnitude AND shape simultaneously — there is no
  trade-off on this axis.** η falls monotonically toward η\* = 5/3 *from
  above* as s shrinks, so the ideal PEC mirror (η = 3) is the **worst-shaped**
  source in the table and the tunneling-softened N8 floor cell (η = 1.9288) is
  the best. This is the mechanism behind the frozen finding that "tunneling
  HELPS the cosine (+0.011534)": tunneling flattens d|E|/ds, which lowers η,
  which walks the tensor toward 5/3. It is a *mechanism*, not a new lever —
  the remaining headroom is 0.33 % of a cosine, and the frozen verdict "the
  shape axis is saturated" stands.
* **The shape statements are model-robust; the magnitude statements are
  not.** η moves ≤1.6 % over the whole audit-grade Ir ε spine family (§4.2)
  while ρ moves ×0.94–1.24. So "engineer the material to reshape the tensor"
  is bounded before it is attempted: the entire ε source band moves η by less
  than a single step in gap does. A future crossing audit should be built on
  the ratios wherever it has the choice.

**Nothing here is a new claim about nature.** Every component is a
standard-Lifshitz consequence of the ε(iξ) of record.

---

## 7. Artefacts

* Script: `scripts/t1_q76_stress_tensor.py` (`--check` 40 gates ≈ 12 s;
  `--all` ≈ 119 s).
* Tests: `foundry/tests/test_q76_stress_tensor.py` (27 pins, 7.5 s; repo fast
  suite 160 passed).
* Machine-readable: `data/artifacts/q76/t1_stress_tensor_q76.json` — all rows
  in both conventions, per-variant band data, PEC reference rows, ε-spine
  rows, per-row `cos_thin_wall` / `pct_of_shape_ceiling`, F3 block, QI
  calibration block.
* Reproduces / does not supersede: `data/artifacts/p1/tmunu_eos.json` (Q-18 /
  P1 0.7 nm rows, dev 0.0), `data/artifacts/n8/t1_floor_volumetric.json`
  (u\*, t\*, orders — dev 0.0).

## 8. References

* Brown, L. S. & Maclay, G. J., *Phys. Rev.* **184**, 1272 (1969) — vacuum
  stress tensor between conducting plates; the (1,1,1,−3)/(−1,−1,−1,3)
  structure and T^μ_μ = 0.
* Lifshitz, E. M., *Sov. Phys. JETP* **2**, 73 (1956); Dzyaloshinskii, Lifshitz
  & Pitaevskii, *Adv. Phys.* **10**, 165 (1961) — the energy/pressure
  formulae implemented here.
* Ford, L. H. & Roman, T. A., *Phys. Rev. D* **51**, 4277 (1995); **55**, 2082
  (1997) — the τ⁻⁴ quantum inequality used as the yardstick.
* Fewster, C. J. & Eveson, S. P., *Phys. Rev. D* **58**, 084010 (1998) — the
  QEI that actually applies to a static Casimir configuration.
* Internal: N8 `2026-08-06-floor-volumetric.md` (stack, t\*, u\*), N3/N3b
  (SRM, tunneling), Q-18 `2026-08-27-t2-demand-side.md` (first p_z/p_∥),
  P1 `2026-08-29-p1-test1-tmuv.md` and `2026-08-29-p1-t_mu_nu-n8-stack.md`
  (demand side, shape overlap, traceless ceiling), `docs/qi-analysis.md`
  (Ford–Roman constant of record).
