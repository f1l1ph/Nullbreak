# theorist — agent reports

Physics-reasoning memos written by the `@nullbreak-physicist` (theorist)
agent: Casimir/Lifshitz analysis, warp-metric and energy-condition work, QI
checks, and the priced-uncertainty ledger entries behind the T1 floor.

This index was created 2026-08-29 alongside Q-57; the folder pre-dates it
with 27 reports that are indexed by date/filename only. New entries should
be added here by their author with a one-line verdict.

- `2026-09-01-q100-phonon-substrate.md` — **Q-100**: can the acoustic
  phonons of a 4 K He/Ne/Ar matrix around the 0.7 nm Ir stack feed the
  Casimir integrand? **Falsifier NOT FIRED, CLOSED.** Phonon channel is
  exactly zero (Z* = 0, acoustic sum rule); at a granted Z* = 1 it is
  +5.9e-6 orders, independent of Θ_D (26–120 K) and T. Whole-substrate
  electronic effect under the t* film ≤ +0.034 orders and one-signed below
  the Ir substrate the record assumes; filling the gap is adverse
  (−0.014…−0.094). Script `scripts/t1_q100_phonon_substrate.py` (46 gates);
  solver `lifshitz_multilayer.py` gained `eps_gap` + `DebyeSubstrate`;
  artifact `data/artifacts/q100/`.
- `2026-08-29-q57-ir-oxidation.md` — **Q-57**: does partially oxidic
  ultrathin Ir (Paul et al. 2023, 32 % oxidic at 0.9 nm ALD Ir) move the
  0.7 nm volumetric floor? Bruggeman + Hashin–Shtrikman + Wiener mixing of
  the record Ir ε(iξ) with measured IrO₂ (Kim, cond-mat/0607027).
  **Falsifier NOT FIRED** — every oxidation fraction is one-sided down
  (−0.116 / −0.180 / −0.235 orders at 30/50/70 %), the maximum over all
  microstructures is bounded by pure Ir, and the whole tunneling-junction
  budget is +0.028 orders. Floor 12.636 UNCHANGED; band coincides with
  Q-36's, so charge one not both. Script `scripts/t1_ir_oxidation_floor.py`;
  artifact `data/artifacts/q57/oxidation_floor.json`.

- `2026-08-29-p2-dparam-integrated.md` — **P2**: integrate the per-ξ Ir
  d-parameters into the 0.7 nm volumetric floor, replacing the rigid ±0.1 nm
  reflection-plane proxy. **Both falsifiers PASS, no escalation.** Central
  **12.6356 UNCHANGED**; band **12.3745–12.9874 → 12.5038–12.7861**, a ×2.17
  tightening (±0.3064 → ±0.1411). New signed statement the proxy could not
  make: all four screened models are spill-IN, so the floor is 0.079–0.140
  orders *deeper* than the record, and the record's SRM plane sits on the
  d-parameter family's lower bound (M4, +8.3 %). F3 flag raised on the ±0.11
  gate under an orders reading only (clear in the shift currency); the M5
  unscreened-jellium spill-out row is carried as sign risk, never headroom.
  Script `scripts/t1_floor_volumetric.py` (`--dparam`, `--rp-mode`); artifact
  `data/artifacts/p2-dparam/floor_dparam.json`.

- `2026-08-29-p1-t_mu_nu-n8-stack.md` — **P1 follow-up**: the N8 stack's full
  T_μν on the record path (gap-attributed ρ = −2.5374e7, p_∥ = +1.1784e7,
  p_z = −4.8942e7 J/m³, η = 1.9288, ρ+p_z = −7.4316e7; per cell ρ = −u\* =
  −1.4559e7) vs the flat Ir pair. **Verdict: CLOSER, but +0.0027 in cosine,
  not the +0.0365 P1 implied — 93 % of that was the per-cell convention
  (P1 caveat C2 propagating into the headline), and the 7 % that is physics
  comes from tunneling, not stacking** (stacking alone is −0.0089). New
  closed-form result: any **traceless** tensor — i.e. any vacuum-gap Casimir
  tensor, any material/gap/geometry — caps at **cos = √3/2 (30.00°) at
  η = 5/3, w_∥ = −1/3, residual floor exactly 50 %**. Record cell is at
  **99.66 % of that ceiling ⇒ the shape axis is saturated**; ideal PEC
  (η = 3) is *worse* than every real dispersive row; against a realistic
  momentum-carrying wall the ceiling collapses to 0.4007, so **O3 momentum
  binds, not O1 trace**. Script `scripts/t1_p1_n8_shape.py` (6 gate groups);
  artifact `data/artifacts/p1/tmunu_n8_shape.json`.

- `2026-09-10-p1-test2-demand-ceiling.md` — **P1 Test 2**: demand triples
  (ρ_req, τ = Δ/vc, Δ) for every on-disk T2 family vs the Ford–Roman ceiling
  A/τ⁴ (A from `qi-analysis.md` §1.2) and vs the N8 supply floor u\*.
  **Pre-registered verdict FIRES on both disjuncts for all six families:
  70.4–75.8 orders above their own ceiling at their own τ₀ (bar ≥30) and
  Γ_ρ = 32.00–34.32 above u\* (bar ≥15); nearest margin +17.0.** Correction:
  the two Q-18 `[est]` rows (poly, const-D3) have **measured `t00_min` on
  disk** — using it moves them **+2.706 / +2.184 orders, upward in demand**;
  the transferred |T₀₀|/|NEC| ratio is not a constant (0.058→2.465 across the
  D3 compactness sweep, 0.0135–6.01 repo-wide). No positive-energy-soliton
  row exists on disk (ρ_req = 0 is not representable); Natário and
  modified_time excluded for lack of a logged T₀₀. Also flags that
  **12.64 = log₁₀(700c²/u\*) is a supply-vs-ship-target number, not a
  demand/supply ratio**. Script `scripts/t2_p1_test2_demand_ceiling.py`
  (13 gates); artifact `data/artifacts/p1/demand_ceiling_test2.json`.

- `2026-09-12-q67-m03-diagnostics.md` — **Q-67 / M-03**: is the sub-nm Ir
  Lifshitz curve sound, and what class of failure is the SCUFF miss?
  **Verdict (a): a ξ-quadrature bug in the runner's protocol, plus a
  coarse-mesh error that masked it — not the Lifshitz model.** For Ir at
  0.7 nm **82.9 %** of the ξ-weight sits below GL-10's lowest node (22.07 eV)
  vs **8.6 %** for PEC ⇒ quadrature factors 0.6292 (Ir) vs 1.0001 (PEC); with
  that charged, both fine-mesh flat-Ir rows (M-03 and Q-66, different cells)
  agree to −1.7 %/+5.3 %, inside the PEC control's own +8.3 %. **Revises the
  Q-66 side finding**: the −32 % mesh drift is convergence *onto* the
  as-configured protocol's answer, not a broken dielectric path. Lifshitz
  shows **no inflection** over [0.5, 1.0] nm (p 2.072→2.033, zero curvature
  sign changes); the softening is the N3b tunneling charge, which SCUFF does
  not model. Ir has **no tunneling stall above 0.20 nm** on any of 9 rungs
  (Au: 0.40/0.70). ε-input band on u\*(0.7): **12.533–12.664 orders**
  (0.131 wide), record 12.636 inside. Script `scripts/t1_q67_m03_diag.py`
  (8 pins); artifacts `data/artifacts/m03/q67_*`.

- `2026-08-29-q68-cryogenic-ir.md` — **Q-68**: do low-temperature (T < 50 K)
  optical constants of Ir/Au/Nb/Ta/V deepen the 0.7 nm Lifshitz floor?
  **GATE FIRES — cryogenic operation is COST-ONLY.** Max *physical*
  enhancement **+3.700e-03 orders** (Au, γ → 0 plus contracted ω_p); Ir
  +1.861e-03; gate was +0.05. Structural reason: **the γ → 0 limit of the
  Drude ε(iξ) IS the T = 0 two-fluid/plasma superconductor**, so
  |E(γ=0)|/|E(γ=γ₀)| = **+0.0016 orders** is a strict ceiling on scattering
  freeze-out *and* condensation for any Drude metal — no Nb/Ta/V ε model
  needed. A model-free PEC/vacuum bracket below the real BCS gaps gives
  ±1.1e-04 (Nb) to ±4.0e-04 (NbTiN) orders. Matsubara channel priced too:
  300 K → 4 K moves |E| by ~1e-6 orders. **Literature: no T < 50 K ε exists
  for Ir, Nb, Ta or V in any modality** (arXiv `iridium AND ellipsometry` = 0,
  `gold AND ellipsometry AND cryogenic` = 0, controls green); the only 4.2 K
  dataset for any Q-68 material is **Weaver 1981** (Au, 0.1–4 eV, pre-window).
  Confirmed externally by Bimonte PRA 99, 052507 (ΔP/|P| = 8e-5 at 100 nm)
  and the Norte 2018 null result. **Side finding:**
  `data/materials/au/ordal-1987-au.txt` is partly a transcription of Weaver's
  4.2 K data with the temperature stripped (Olmon 2012 fn. 18) — harmless
  today (Ordal is used only in gate V1, never in a spine), flagged for any
  future promotion. Script `scripts/t1_q68_cryogenic_eps.py` (12 gates);
  artifacts `data/artifacts/q68/`.

- `2026-08-30-q67-m03-protocol-fix.md` — **Q-72**: implements the Q-67 fix
  in the M-03 runner ahead of the 2026-09-06 window. (a) ξ nodes placed by
  GL-n in the *target material's own* cumulative-weight coordinate; (b) a
  ~0.5 s pre-flight guard that refuses a row with >10 % of the ξ-weight below
  its lowest node (it refuses the M-03 protocol as executed **and** the frozen
  v3 GL-32 set); (c) the two-gap film difference pinned to a shared grid so
  the slab self-energies cancel exactly. **PEC reproduces bit-for-bit**
  (nodes, weights, `xi.dat` bytes) because `rule="auto"` keeps the legacy grid
  wherever it passes; **Ir 0.6185 → 1.0374 predicted / 1.0624 projected**.
  Raising n is not the fix: GL-32 scores 0.9785 on the CC-9 Ir integrand vs
  **0.9988 for material GL-10**, so the corrected set costs 0.31× the v3 plan.
  Overshoot decomposed (CC-9 BZ +4.6 %, PEC control shows it too, CC-13 trend
  → 1.0011), F3 clean. M-03 still OPEN on substance. Module
  `scripts/t1_xi_rule.py` (13 pins), prereg `scripts/t1_m03_v4_calc.py`
  (7 pins) → `data/artifacts/m03_scuff_v4/prereg_calc.json`; row set `v4` in
  `scripts/t1_m03_scuff.py`; tests `foundry/tests/test_xi_rule.py`.

Earlier reports (not yet summarised here):
`2026-08-06`…`2026-08-27` Ir promotion / N3 nonlocal / N4 interdigitated /
Q-34 / Q-37 adhesion / tunneling-verify / Q-42 NEC boundary-vs-bulk /
QI volumetric audit / T2 demand-side; `2026-08-29` MoS₂ floor, P1 T^μν,
P2 Ir d-parameter, P2 sub-nm floor; `2026-09-12` graphene–Ir hypothesis.
`2026-08-29` Q-69 2D coating (doped graphene-on-Ir, gate FAIL).
`2026-08-29` Q-70 oxide/nitride passivation on Ir (gate FIRES, family
closed by Ir-coat ceiling; Ir–N: no material, no data).

- `2026-08-30-q77-demand-crossing-audit.md` — **Q-77** (P1 Test 2, extended):
  the T2 demand triple (ρ_req, Δ, τ) for **13 configurations** against the
  Ford–Roman crossing ceiling |ρ_QI| = A/τ⁴ and the N8 supply floor. Nine
  T00-currency rows sit **70.38–75.80 orders above their own ceiling** and
  **32.00–34.32 above the certified floor**; the three new rows
  (warp_shell_aniso λ=2, poly Γ=1.7 @Ns=41, tov const @Ns=41) land inside the
  frozen band, so P1 Test 2 was not a family-selection artifact (G2 reproduces
  all six frozen rows to 7.93e-9 orders). **First demand number for the
  positive-energy-soliton branch, and it is not zero**: S1-A's least-violating
  configuration wants |NEC| = 1.4312e40 J/m³ over Δ = 6.945 m for
  τ = 2.317e-7 s = **32.07 orders above the NEC-currency Casimir supply**.
  **Currency rule established**: `nec_min` may not be scored against a
  Ford–Roman ceiling (FR bounds a timelike-worldline sample; no non-trivial
  null-contracted QEI exists in 4-D — Fewster & Roman 2003), enforced by gate
  G5d; nothing is converted, |T₀₀|/|NEC| spans ×42 on the D3 sweep alone.
  **New physics**: ρ ≈ (c⁴/8πG)(v²/4)/Δ² is mass-independent, so the 700 kg/m³
  ship figure and a metre-scale wall are mutually inconsistent — pinning
  700 kg/m³ at v = 0.1 forces Δ = 1.383e10 m (0.092 AU) and a **91.9-order**
  QI gap, 21 orders worse. On-disk families demand 19.4–21.7 orders more than
  700 kg/m³ ⇒ the honest T2 gap is 32–34 (portal band), not 15 (ship band).
  18 gates PASS; 12.6356 / 15.2407 / u\* untouched; F1–F4 clean.

- `2026-08-30-q76-stress-tensor.md` — **Q-76** (P1 Test 1, extended): full
  Casimir stress tensor ρ, p_∥, p_z at s = 5 / 2.5 / 1 / 0.7 nm for the flat
  Ir pair and the N8 stack (local and RECORD paths), with propagated
  numerical + ε-source bands. **The table collapses onto one number per row**
  — gap tracelessness forces ρ+p_z = (1+η)ρ and ρ+p_∥ = (3−η)ρ/2, so the
  in-plane NEC deficit is exactly the distance from the perfect-mirror limit
  and vanishes for PEC. η = 1.93–2.50 (never ≥ 3). Headline @0.7 nm: pair
  ρ = −3.96786e7 J/m³, p_z = −8.12904e7 Pa, p_∥ = +2.08059e7 Pa,
  NEC min −1.20969e8; N8 record cell ρ_cell = −u\* (dev 0.00e+00), η = 1.9288.
  New: N3b tunneling is numerically dead above 1 nm and at 0.7 nm drops η
  19 % (reshapes, not just shaves); against the frozen √3/2 traceless ceiling
  **ideal PEC is the worst-shaped source (96.23 %) and the record cell the
  best (99.67 %)** — no magnitude-vs-shape trade-off; and the exact QI
  yardstick calibration |ρ_QI(s/c)|/|ρ_PEC| = 67.5/π⁴ = 0.69296. **F3 raised
  on all 12 rows and DISCHARGED** (PEC limit, bit-exact floor, QI ×5.8–49).
  Dispatch corrected twice (inverted pressure convention; per-gap t\*).
  Script `scripts/t1_q76_stress_tensor.py` (40 gates); tests
  `foundry/tests/test_q76_stress_tensor.py` (27); artifact
  `data/artifacts/q76/t1_stress_tensor_q76.json`. Nothing superseded.
- [2026-08-30 Q-80 Feibelman-for-Ir dispatch refused](2026-08-30-q80-feibelman.md) — ruling, not analysis: the Q-80 brief anchors on a nonexistent citation ("C.J. Feibelman, PRB 3, 220 (1971)"), contradicts the frozen no-5d-d-parameter verdict (P2/Q-56), re-requests DONE work (Q-24/Q-39/Q-56), and its ξ_c ≈ 140 eV premise contradicts the frozen 7.58 eV median band weight. Closed without execution; RIG-P2 remains the open remainder; Q-81 flagged for the same 140 eV premise
- [2026-08-30 Q-81 lanthanide/actinide palette screen](2026-08-30-q81-lanthanide-palette.md) — VERDICT NEGATIVE, axis CLOSED by a bound. All 8 lanthanide metals with machine-readable primary data (Ce/Pr/Eu/Ho/Er/Tm/Yb/Lu, GOLD-group in-situ UHV films) screened via Task-A KK + full Lifshitz vs the Ir anchors: best (Tm) 0.583× Ir @5 nm, 0.555× the worst-tunneling record @0.7 nm; kill-bound envelope (full f-sum residual at 1 eV) max 0.970×; rigorous worst-on-worst corner max 0.887× (Yb). Band-median ε(i·7.58 eV) = 0.27–0.49× Ir. La/Gd closed by row-bracketing (compilation Appl. Opt. 48, 3084 (2009) exists, not machine-readable; Palik has zero lanthanides/actinides — verified); U dropped for data poverty (EUV-only windows, no 1–35 eV coverage). Script scripts/t1_lanthanide_screen.py (27 gates PASS); artifact data/artifacts/q81/t1_lanthanide_screen.json; ε(iξ) tables for Tm/Yb/Pr/Ce/Lu in data/materials/. Frozen invariants untouched.
- [2026-08-30 Q-82 hyperbolic/anisotropic Casimir engineering](2026-08-30-q82-hyperbolic-casimir.md) — VERDICT FALSIFIED, axis CLOSED BY A BOUND at the CLASS level, not by enumeration. **Hyperbolicity does not exist on the imaginary axis**: it means Re ε_∥, Re ε_⊥ have opposite signs (a real-axis property), while every passive ε(iξ) is Herglotz — real, ≥1, monotone decreasing. What survives is uniaxial anisotropy entering r_TM through Y_TM = sqrt(ε_o ε_e)/sqrt(ε_e ξ²/c² + k²), which is increasing in BOTH components ⇒ at a fixed component ceiling the admittance is maximised by the ISOTROPIC material ⇒ anisotropy is a strict loss. Riccati/transmission-line squeeze then bounds any stack by its best constituent, retardation included. **Supremum over the entire design space: +0.00014 orders @5 nm, +0.00004 @0.7 nm (gate 0.5, missed ×3600).** Best real candidate −0.0096/−0.0009 (degenerate "HMM that is really bulk Ir"); best genuinely hyperbolic Au/SiO₂ 15/5 ×8 = −0.1914/−0.2542; hBN at a rigorous two-constraint kill bound −0.1092/−0.1150, its hyperbolic bands sitting at 0.093–0.200 eV, two decades below the band centroid. Method: layer-resolved Lifshitz TMM as required (EMT invalid by 2.30/3.15 orders of Hu 2023's own criterion; EMT error measured for the first time at −10.1%/−11.3%, understating |E|). Lit: the one on-topic paper (Hu/Wu/Liu/Huang, Nanophotonics 13, 2983 (2024), gold OA) read in full — enhancement is in-band-vs-out-of-band at d=50 nm on the real axis, no metal baseline; the 2026-08-03 frozen negative survives and is stronger. Magnetic-metamaterial leg closed separately (μ→1 above THz). Band weighting independently re-derived and matches frozen forensics to the digit. Script scripts/t1_hyperbolic_screen.py (28 gates PASS); artifact data/artifacts/q82/. **Corollary for M-04: bounds the whole class "flat 1-D structuring of the gap-facing surface" — Q-51/Q-52/Q-70 are special cases; for flat geometries the T1 supply lever is a MATERIAL problem, not a STRUCTURING problem.** Frozen invariants untouched.
- [2026-09-10 P3 QEI watch](2026-09-10-p3-qei-watch.md) — **FALSIFIER DOES NOT FIRE; the dynamic/driven path stays CLOSED.** Scan 002 area (c), window 2023-01-01→2026-08-30, 32 annotated entries (30 abstracts fetched live, 1 read into the body), both scripted lanes VALID (arXiv + Semantic Scholar, all deltas 0; OpenAlex still blocked). Nothing in the window gives a τ-power < 4 for T₀₀ smeared on a timelike worldline in 4D, and nothing proves no such bound exists — the known non-existence result stays null-geodesic-only (Fewster–Roman, PRD 67, 044003 (2003)), whose own abstract states timelike-worldline averaging **does** satisfy a QI. The one genuine scaling modification is **Fewster & Thompson, CQG 40, 175008 (2023), arXiv:2301.01698** (QEIs along stationary worldlines): for a non-inertial stationary worldline the λ⁻⁴ term is joined by λ⁻² and λ⁰ pieces set by the worldline's curvature invariants, so the long-sampling bound asymptotes to −11ħa⁴/(480π²c⁷) instead of decaying — i.e. Ford–Roman with cτ → min(cτ, c²/a). Priced and dead: sustaining u\* by that route needs a = 6.0e25 m/s² (c²/a = 1.50 nm); at 1 g it buys 1.04e-92 J/m³. Inertial worldline recovers Fewster–Eveson exactly, no subleading terms. All 7 scan-001 pre-loaded ids ruled **CLOSED** (triage confirmed; 2607.28738 and 2512.22928 refined — not bounds at all), so the area-(c) carry-forward list is empty. 2 MEASUREMENT INPUT items (2509.10137 demand-side energy-density lower bound, ungraded; and the still-empty worldtube/spacetime-volume QEI slot as a verified absence). Verified absences: Fewster's own 2023–2026 publication list has exactly one QEI paper; `"quantum energy inequality" AND "time-dependent"` returns **0** on all of arXiv. 1-ns Ford–Roman bound quoted for self-containment: |ρ| ≲ 3.7178e-26 J/m³. Recommends (no file edited): re-take the C-1/C-2 baseline at `--newest 12`, add a "stationary worldline" query, add a driven-Casimir query, add an INSPIRE full-text lane. Frozen invariants (u\* 1.4559003e7 / 12.6356 / ±0.1411 / 15.24 / A 3.717796e-62) untouched; F1–F4 clean, no new F3.
- [2026-08-31 finite-temperature Ir floor (4–300 K)](2026-08-31-finite-t-floor.md) — **T is neither a lever nor a threat; the N8 T = 0 number is a realistic upper bound.** γ(T) derived from *published transport data* rather than an RRR knob (κ_Ir(300 K) = 147 W/(m·K) CRC → WF → γ = 8.191e13; ρ(295 K) = 5.2 μΩ·cm Jog & Gall, JAP 130, 115103 (2021) → γ = 8.554e13; Lorenz ratio L/L₀ = 1.044, so WF holds for Ir at 300 K to 4.4 %), Bloch–Grüneisen ρ_ideal(T), Matthiessen residual. **Key physical finding: the audit-grade optical γ = 3.39944e14 corresponds to ρ = 20.67 μΩ·cm = 3.97× bulk Ir — film-like, which is the right choice for a nm stack — so residual resistivity dominates at every T and cooling a real film 300 → 4 K drops γ by only 26 %.** Floor bracket @0.7 nm: |F| = 2.777452e-2 (film, 300 K) → 2.780095e-2 (film, 4 K) → 2.788083e-2 J/m² (γ = 0, absolute ceiling); @5 nm 4.129094e-4 → 4.134231e-4 → 4.150483e-4. **Orders of loss 4 K → 300 K: −4.131e-4 (realistic) / −1.659e-3 (worst case) @0.7 nm; −5.400e-4 / −2.243e-3 @5 nm.** **Damping beats thermal photons by 344× (0.7 nm) / 31× (5 nm)** — the Matsubara channel is ≤1.20e-6 orders @0.7 nm, ≤1.76e-5 @5 nm, with λ_T/s = 1.1e4…8.2e5. Two independent reproductions: audit-γ thermal ratios match the frozen 2026-08-26 numbers to the digit *including the 2.5–3 nm sign flip*, and the γ = 0 ceiling matches Q-68's +1.6488e-3 / +2.2241e-3 orders (gate P6). u\* finite-T bracket **by proportional scaling** (not an N8 stack re-run): 1.455974e7 (300 K film) → 1.457359e7 (4 K film) → 1.461547e7 J/m³ (γ = 0), i.e. the 12.6356-orders floor moves by **≤0.0017 orders**, 83× under the ±0.1411 ε-source band. Asymmetry priced: a 2× dirtier film costs −1.53e-3 orders, a 10× dirtier one −0.011. Honest gap: no primary κ_Ir(4/77 K) obtainable (Ho–Powell–Liley, Touloukian TPRC, White & Woods all 403) — the chain is anchored on ρ(T) and κ(T) reported as the WF *output*; flagged in §2.2. Script `scripts/finite_t_floor.py` (9 gates P0–P8, PASS, 4.5 s; 5 nm pin 4.129250e-04 J/m² to 1.5e-8); artifact `data/artifacts/finite_t/`. Cryogenics remains **cost-only**. Frozen invariants untouched; F1–F4 clean.
- [2026-08-31 engineered multilayer vs bulk Ir](2026-08-31-engineered-multilayer.md) — **scoped reproduction / corollary of Q-82: NO engineered stack beats bulk Ir.** Parametrised sweep the dispatch asked for — pairs {Au/SiO₂, Au/Si, Ir/SiO₂, Ir/Au}, N = 3/4/5 alternating layers, period Λ ∈ {2,3,5,8,12,20} nm, fill f_A ∈ {0.1…0.9}, substrates {Ir, Au}, Ir upper plate (+ Au upper for Au/SiO₂) — **1440 candidates × 2 gaps, ZERO above bulk Ir**. Best anywhere **−0.0000066 orders @0.7 nm (LOCAL) / −0.000145 @5 nm**, both `Ir/Au N=3 Λ=20 nm f=0.9` (18/2/18 nm) — a stack that *is* bulk Ir to the evanescent field; best fab-legal (≥5 nm feature) −0.0000397 / −0.0008155. Measured maximum sits **below** Q-82's design-space supremum (+0.00004 / +0.00014), as the bound requires; nothing within 3 decades of the +0.001-orders bug threshold (F3 trigger armed, never fired). ε_eff table makes the mechanism explicit: on the imaginary axis every passive ε(iξ) is Herglotz (real, ≥1, monotone decreasing), so "plasma-frequency synthesis" is just convex averaging — ε_eff/ε_Ir = 0.937 at the 7.58 eV band median for the *winning* mix. The one place mixing raises ε_eff is below the Au-beats-Ir crossing, independently reproduced at **0.6033 eV** (frozen 0.602), which is the entire source of Q-82's +1e-4 supremum and buys nothing (both metals already near-perfect mirrors there). Script `scripts/t1_engineered_multilayer.py` (**8 gates PASS**, 0.6 s check / 51 s sweep) — G6 re-derives Q-82's headline row (Ir/Si 5/5 ×8 on Ir) to its published digits −0.0096/−0.0009 through an independently written driver. Artifact `data/artifacts/engineered_multilayer/`. Two refinements of the record: G1's dispatch-requested 1e-6 tolerance is unmeetable (measured +7.77e-6, quadrature-family bias between the GL-substitution TMM and `lifshitz_ref`'s log grid, stable n = 64→200; gate set at 2e-5 and orders quoted same-machinery), and Q-82 §5 item 4's "substrate irrelevant (2e-5)" holds only for thick stacks — measured max |Δ orders| for Ir-vs-Au substrate is **0.082 @<5 nm total stack**, falling to 0.0019 at ≥20 nm. Corrected-reference note: 4.129250e-4 J/m² is the **5 nm** Q-9 record and 2.77750e-2 the **0.7 nm LOCAL** comparator (fourth repetition of the misattribution artifact); u\* / 12.6356 / ±0.1411 / 15.24 untouched. **Confirms Q-82's class-level corollary: for flat geometries the T1 supply lever is a MATERIAL problem, not a STRUCTURING problem.** F1–F4 clean.
- [2026-09-05 next-lever synthesis P1–P8](2026-09-05-next-lever-roadmap.md) — **Q-92 / VC 2026-08-31T05:01Z, due 09-05: one section per axis, BOUNDED or OPEN, with ceiling source and (if open) cost / timeline / falsifier.** Synthesis of the frozen record only, CPU-only, no solver run, no new number. **Six BOUNDED, two OPEN.** P1 demand-side SPENT and closed (Q-76: Casimir T_μν traceless, best alignment cos = 0.90, residual 44–92 % and itself NEC-violating, three structural obstructions incl. wall momentum density 34× its peak energy density; Q-77: every on-disk T2 family 70.4–75.8 orders above its own Ford–Roman ceiling and 32.0–34.3 above the supply floor, "within ~12 orders" falsifier did NOT fire) with one open sliver, S1-B `vdb_pocket` → S1-D chart 09-12, prob(<12.6) ≈ 0 by its own prereg. P2 SPENT and ADVERSE (band ×2.17 narrower to ±0.1411, central 12.6356 unmoved in band convention but +0.079 deeper signed, all four screened models 0.079–0.140 deeper — error bar, not headroom); Q-80 "Feibelman for Ir" REFUSED (fabricated anchor citation; no d-parameters exist for any 5d metal; ±0.1411 already IS the post-Feibelman band); remainders priced honestly as RIG-P2 (TD-DFT, error-bar job, not a lever, no cost of record) and the sub-0.7 nm bracket (+0.4 orders [calc], uncertified, −46 % image-force risk, granularity-limited conditional ceiling). P3 OPEN standing watch (~1 h/month, next run 09-25, Q-87 + Q-89 both 0 REOPENS, Fewster–Thompson 2023 near-miss ruled closed at a = 6.0e25 m/s²; materials leg Q-81 best 0.583× Ir, kill-bound 0.970×) with its four protocol falsifiers tabulated. P4 CLOSED (−34.7 orders at transport durations; static already saturates its own QI at ×1.44). P5 CLOSED twice (Q-82 admittance/Riccati lemma: |E_stack| ≤ best constituent, supremum +0.00014 / +0.00004, class-level for ALL flat 1-D structuring; Q-90 2880 evals zero positive rows; lateral Q-66 −0.146 and Q-78 no design > +0.1 close the roadmap's only formal void). P6 CLOSED (nonlocality a −0.4…−2.6 % penalty). P7 CLOSED (N5 T1/T2 + covariance corollary; finite-T bracket ≤0.0017 orders). P8 OPEN, UNFINANCED (four named doors, PEC cap ~1.85 orders needing 24× solid electron density). **Honest headroom table: combined < 0.5 orders against the 12.6356-order gap, most likely ~0 with negative sign risk** — consistent with and subordinate to `decisions/2026-08-30-next-lever-plan.md` (next unit of work is the bound, M-04 branch 2). 12.6356 / ±0.1411 / 15.24 / u\* untouched; F1–F4 clean.
- [2026-09-01 Q-99 topological/Dirac surface states on Ir](2026-09-01-q99-topological-ir.md) — **VERDICT NEGATIVE, falsifier CLOSED by a model-free f-sum bound, not by enumeration.** A surface state cannot add electrons: it can only redistribute the valence oscillator strength of the top Ir(111) atomic layer (9 e⁻/atom × 1.5670e19 m⁻² = 1.4103e20 e⁻/m², d₁₁₁ = 2.2164 Å). Strip that entire layer out and re-emit it as a zero-thickness undamped sheet at the outermost plane — all weight at ω→0, the *pointwise maximum* of χ_A over every causal passive placement (monotonicity of |E| in r², r in χ_A, pinned by gate G8) — and the result is **−0.0211 orders @5 nm / −0.0106 @0.7 nm (row H-A): the supremum over the whole class is NEGATIVE**, for every cone degeneracy, E_F, m\*, γ and band width at once. Removal alone costs −0.4399 @0.7 nm (H-0); the best sheet claws back only 0.4293 of it. Measured candidates are ×450 below even that bound: the only Ir surface state with hard numbers (Varykhalov PRL 108, 066804 (2012) Rashba state, E_B = 0.340 eV, α_R = 1.3–1.5 eV·Å, 2δk = 0.075 Å⁻¹ ⇒ m\* = 0.19–0.22 mₑ — independently consistent with arXiv:1205.1999's measured 0.18 mₑ) is a 2DEG with n_s = 3.12e17 m⁻² = **2.21e-3 of one atomic layer**, priced at **+0.0003 / +0.0017 orders (gate +0.05, missed ×29)**; under 1 ML graphene +0.0009; graphene-island-gated resonance +0.0008; all band-limited variants smaller. **Sheet response depends only on n_s/m\* = E_B/πħ² ⇒ independent of α_R entirely** — the literature's 1.3-vs-1.5 bracket is irrelevant and cannot be widened by better measurement. **A single non-degenerate topological Dirac cone is exactly ¼ of graphene** (σ = g e²/16ħ, g=1 vs 4; ratio 0.25 to machine precision, gate G3) ⇒ +0.0177 @0.7 nm on the impossible zero-volume arm, +0.0018 with a 3 eV band cutoff; graphene itself already closed by Q-51/Q-69. Three arms clear +0.05 and none is headroom: C-A/C-B (+0.1123/+0.0884) **double-count** an extra atomic layer; D4/D4b (+0.0689/+0.0817) are graphene (Q-51 cross-check: same sheet, +0.159 on the N8 record path vs +0.0817 on the flat half-space path — consistent, both conditional ceilings); L/B rows (to +0.2746/+0.7965) just multiply Ir's electron density. Bonus: a modified-ε skin needs **k\* = 1.226 @1 nm / 1.379 @0.3 nm** for +0.05, i.e. 22.6 % more valence electrons per volume than iridium — forbidden three ways over (Q-81 best 0.583× / kill-bound 0.970×; Q-70 ε ≤ ε_Ir family bound; Q-82 flat-structuring supremum). **Q-99 is a corollary of roadmap P8, not a new door: the surface lever is an electron-count problem and topology does not change electron count.** Note for P8's owner: on the flat |E_flat| path ×24 electron density buys +0.797 orders, not +1.85 (different accounting — P8's cap is on volumetric u — but the exchange rate is if anything worse than the headline). Literature NULL, third on this axis: **no ε(iξ)/ε(ω)/σ(ω) has ever been published for ANY Ir surface state**; no Bi/Pb/Au-on-Ir giant-Rashba ARPES; no Ir Weyl semimetal (only bulk IrO₂/IrTe₂ nodal lines); no Casimir calculation using a measured Dirac surface band. SrIrO₃/IrO₂ excluded (no optical data + fail the Ir+≤3 nm buildability floor; IrO₂ already priced by Q-70 at −0.22 @0.3 nm). One un-priced sliver flagged, NOT claimed closed: the gyrotropic/θ-term channel is outside scalar reciprocal Lifshitz (docs/t1-weyl-casimir-literature.md, 2026-07-18 — bounded to O(α) per Chern layer, and repulsive, i.e. wrong sign). Script `scripts/t1_q99_topological_ir.py` (**38 gates PASS, 1.9 s**; G0 reproduces `lifshitz_ref` **bit-for-bit**, rel. dev. exactly 0 at both gaps); artifact `data/artifacts/q99/t1_q99_topological_ir.json`. Frozen invariants (u\* 1.4559003e7 / 12.6356 / ±0.1411 / 15.24) untouched; F1–F4 clean, no F3 trigger.
- [2026-09-01 Q-101 Ir-based Heusler / half-Heusler alloys](2026-09-01-q101-heusler-ir.md) — **VERDICT NEGATIVE, falsifier CLOSED on valence-electron density, with an explicit statement of what the bound can and cannot resolve.** A Heusler is a substitutional DILUTION of iridium: it replaces 9-valence Ir atoms (14.1482 Å³, n_val = 6.3612e29 e⁻/m³, ħω_p,all = 29.616 eV) by Mn 7 / Cr 6 / V 5 / Ti 4 / Al 3 / Ga 3 on a lattice whose volume per f.u. is 2.9–4.1× a single Ir atom's. Over all 22 candidates (crystallography by me from **Materials Project + OQMD OPTIMADE**, 2026-09-01 — the researcher's `a_angstrom` fields are all null; AFLOW 500s), **max n_val/n_val,Ir = 0.846** (hypothetical quaternaries at a deliberately over-dense 13.0 Å³/atom envelope, below every measured Ir-compound volume) and **0.803 for the densest deposited structure** (Ir₂MnAl, mp-864950, a = 6.030 Å). Like-for-like (Ir's entire spectral shape, candidate f-sum, κ = 0.846): **−0.0486 @0.7 nm / −0.0381 @5 nm**. Class-typical Drude+Lorentz at iridium's OWN low-energy f-sum fraction (36.61 % below 4 eV, 16.69 % below 2 eV, read off the audit fit; valence ħω_p = 25.263 eV = 6.549 e⁻/atom, core weight 1.82× valence): **−0.0131 @0.7 nm / +0.0073 @5 nm**; the gate needs f_low ≥ 0.778 all at 1 eV = **×2.13 iridium's sub-4 eV and ×4.66 its sub-2 eV fraction**, while Heuslers run 50–500 μΩ·cm (vs Ir 4.71) with narrow damped d-bands. Honest hybrid bound B2 (Ir sublattice capped at its bulk share + non-Ir valence as undamped free gas): **every deposited-structure candidate ≤ +0.0097 @0.7 nm (Ir₂MnAl), ×5 under the gate**; the only two rows above the gate (IrRhCrSi/Ge +0.0592) are envelope-volume hypotheticals that treat **Rh — iridium's own 4d homologue — as a free-electron gas**, and drop to +0.0419/+0.0680 when Rh is capped like Ir. 18-VEC semiconductors (IrNbSn/IrZrSb/IrVSi/IrTiP) at a physical ε(0) ≤ 25: **−0.0085**. **Method finding, stated openly: the raw f-sum ceiling CANNOT resolve a 0.05-order question in either direction** — applied to iridium itself it overstates by **+0.1266 @0.7 nm / +0.1404 @5 nm**, i.e. 2.5× the gate; the best candidate ceiling is +0.0917 (calibrated: −0.0349), and a candidate would need **n_val ≥ 1.271× iridium's** to fire at equal spectral quality against a class maximum of 0.846. Counting-convention insensitivity proved three ways (rule A 0.846 / "s+d only for TMs" 0.726 / semicore-generous 1.016 — the last worth **+0.0032 orders** once iridium is recounted the same way). **Size check that settles it either way: the class's ABSOLUTE ceiling is +0.0917 orders = 0.73 % of one order against the 12.6356-order gap** — a corollary of roadmap P8, not a door. **Literature NULL, fourth consecutive on the T1 materials axis: 22 candidates, ZERO with any ε(ω)/σ(ω)/n,k/ω_p/ε_∞ — none has ever been published for ANY Ir-Heusler**, so the brief's phase (C) is empty by construction; four named candidates (IrVSi, IrTiSi, IrTiP, Ir₂VAl) have zero papers at all; the one near-miss (IrZrSb, Amzaoued *et al.*, Physica B 2026, DOI 10.1016/j.physb.2026.418428, claimed ε(ω)) is paywalled and treated as UNVERIFIED. Brief corrections: **"ω_p ≥ 9.03 eV" is Rakić-1998 GOLD** (this repo's own `t1_q97_au_damping.RAKIC_WP_EV`), Ir's fitted Drude is **8.97152 eV**; **"ε(0) = 2.60" cannot exist for a Drude metal** — the nearest real quantity is ε_Ir(iξ_c) = **2.4860** at the 5 nm closest-approach frequency 19.73 eV (2.60 is reached at 18.73 eV); **IrTiSi and IrVSi are TiNiSi-type orthorhombic Pnma, not C1b**; and the dispatch quoted both E_flat anchors correctly — first in five. Script `scripts/t1_q101_heusler_ir.py` (**49 gates PASS, 2.9 s**; G0 re-derives the 83.0033 % band weight and 7.5761 eV median independently); artifact `data/artifacts/q101/t1_q101_heusler_ir.json`. Frozen invariants (u\* 1.4559003e7 / 12.6356 / ±0.1411 / 15.24) untouched; F1–F4 clean, no F3 trigger.
- [2026-09-01 Q-103 P1 Test 1 re-run: full T_μν at 0.7/1/5/50 nm + spectral η(ξ)](2026-09-03-p1-stress-tensor.md) — **FALSIFIER DOES NOT FIRE; confirmation of P1 08-29 / Q-76, not discovery.** Q-76 rows reproduced ≤ 1.9e-5; new 50 nm row η = 2.589 (mid-crossover); η(ξ) unbounded pointwise (→ 1 + ξ/ξ_c), η(ξ→0) = 2; 141 eV = c/2s artefact (0.24 % weight). 37/37 gates.
- [2026-09-03 P1 positive-energy soliton demand audit (published literature)](2026-09-03-soliton-demand-audit.md) — **FALSIFIER DOES NOT FIRE (≥ +23.8 orders); confirmation of Q-18 / P1 Test 2 / Q-77, plus the one row Q-77 §2.1 left open — the *papers' own* numbers.** Six rows built from quoted literals: Lentz 2021 (arXiv:2006.07125; E_tot ∼ (few)×10⁻¹ M_⊙ v_s², R = 100 m, w = 1 m ⇒ **4.267e41 J/m³ @v_s=c / 4.267e39 @0.1c** [derived]), Fuchs et al. 2024 (arXiv:2405.02709; R₁=10, R₂=20 m, M = 4.49e27 kg, β_warp = 0.02 ⇒ **1.376e40** [derived] vs **1.5e40** [figread, Figs. 6–7 axis] — agree to **0.037 orders**), Fell–Heisenberg 2021 (arXiv:2104.06488 §3.4; **ρ_max = 3.2e26 kg/m³ [quoted] = 2.876e43 J/m³**, E_tot = 9.25e43 J), Helmerich et al. 2024 Lentz-inspired and Alcubierre at their published parameters (1.204e38 / **6.775e35** [derived]). **Range 6.775e35 … 2.876e43 J/m³**; positive-energy-claiming families 4.267e39 … 2.876e43 — the *same* 10³⁹–10⁴³ band as the repo's exotic optima, so the frozen verdict was not an optimizer artifact. **Key structural result: rows 1–4 publish ZERO negative T₀₀, hence NO Ford–Roman-bounded demand at all** — their |ρ_QI| columns are printed as reference scales only, never violation ratios (Q-77 §1.2 currency rule; testing a positive peak against a negative-energy ceiling is F3-adjacent). The only genuine violation is the Alcubierre control at **73.1–73.3 orders**, inside Q-77's frozen 70.4–75.8 band (external check on the machinery). **The branch does not remove the wall, it exchanges it**: a ~70-order QI wall for a **5.3–9.1-order equation-of-state wall** (matter at 10²²–10²⁶ kg/m³, 4–8 orders past a neutron-star core; Fell–Heisenberg say so themselves — "will form a black hole"). Second new item: Fuchs et al.'s stated double-precision floor 1e34 J/m³ sits **66 orders above** their own QI ceiling (3.0e-32 at τ = Δ/c) ⇒ **no Warp Factory-class computation can ever certify QI compliance**, only classical energy conditions. Bobrick–Martire 2021 **excluded with reason**: it publishes no numeric example of its Class-I shell, and its one illustration ("Earth-mass shell of 10¹⁰ m radius … 4·10⁻⁴") is internally inconsistent by 9 orders — both self-consistent repairs (6.27e37 / 7.70e19 J/m³) clear the falsifier; only the typo reading (8.54e10) would fire, stated openly so the verdict cannot be accused of survivorship. Rodal 2025 (arXiv:2512.18008) gives ratios only, not enterable. Brief corrections: N8 1.456e7 J/m³ **CONFIRMED** (dev 6.9e-5 vs u\* = 1.4559003265700039e7); the Q-77 cross-check is asserted at **5e-6, not 1e-6** (Q-77 prints 5 s.f.; measured dev 1.02e-6, |ρ_QI| = 9.291909e-31 reproduced exactly); τ = R/c is the brief's rule, not the repo's Δ/(vc) — all three carried per row. Script `scripts/t2_soliton_demand_audit.py` (**12 gates PASS, <1 s**); artifact `data/artifacts/p1/soliton_demand_audit.json`. Frozen invariants untouched; F1–F4 clean, no F3 trigger.
- [2026-09-01 Q-105 Feibelman-for-Ir(111) — DISPATCH REFUSED (ruling)](2026-09-03-p2-feibelman.md) — third dispatch of the same item (Q-24 done, Q-80 refused). No Feibelman d-parameters exist for Ir or any 5d metal (frozen P2/Q-56/Q-80, re-checked NULL 2026-09-01); "d_10, d_12, d_11" is LEED interlayer-spacing notation, not d⊥/d∥; the "rigid ±0.1 nm ⇒ ±0.4 orders" premise is stale since the 2026-08-29 P2 integration (`--rp-mode dparam` default, ±0.1411 vs ±0.3064, ×2.17 — the brief's ≥50 % goal already met); 0.7 nm E_flat with d-parameters pinned (δ_eq(M4) = +0.003385 nm). Open remainder RIG-P2. No computation, no Opus. 12.6356 / ±0.1411 / 15.24 untouched.
- [2026-09-03 Q-107 demand-side material screen](2026-09-03-q107-demand-material-screen.md) — **HYPOTHESIS FALSIFIED; the demand side has no ε(iξ) argument.** The T2 triple (ρ_req, τ, Δ) and the Ford–Roman A/τ⁴ ceiling contain no material quantity, so the brief's "demand-side QI margin gain vs Ir" is identically 0 (spread over 17 candidate ε(iξ) = 0.0, both families; 70.38 / 73.36 orders, 33.18 / 32.18 above u\*). "1–40 eV" is the supply band (Q-103) mislabelled; ħ/τ₀ ≈ 5e-8 eV. Supply priced @0.7 nm: W −0.089, Pt −0.076, Rh −0.062, Au −0.002, Re/Os bounds ≤ +0.104 (ceilings that overstate Ir by +0.127), all VCA alloys ≤ envelope +0.022, PEC +1.66. Falsifier (net ≤ 0.5) HOLDS. Script `scripts/t1_q107_demand_material_screen.py` (39/39 gates, ~2 s). Fifth NEGATIVE on the Ir supply axis.
