---
tags: [t1, l1a, experiment, casimir, metrology, design]
type: design-study
status: active
date: 2026-08-29
work_date: 2026-08-28
---

# PoC Casimir measurement cell for the L1a corrugation enhancement

**Question.** Design a proof-of-concept measurement that would validate or
refute the corrugation enhancement of the L1a champion geometry, on a
1 × 1 cm die.

**Session.** 2026-08-28, CPU-only, no Docker, no SCUFF-EM run. Every number
below is either (a) read from a committed repo file, (b) reproduced by
`scripts/t1_poc_cell_design.py` (7 pins PASS, ~10 s), or (c) taken from a
named publication with the page/section quoted. Artifact:
`data/artifacts/poc_cell/design.json`.

**Firewall.** η is a dimensionless ratio of two static (T = 0) Casimir
energies at the same mean separation. Nothing here extracts energy (F1),
produces thrust (F2), claims a QI violation (F3), or states a capability
timeline (F4). η is *not* an achievable |E|; the champion's own absolute
energy density is −2.084 × 10³ J/m³ = 10^3.32, i.e. **9.32 orders shallower
than the N8 supply floor (12.636)** — this experiment validates a solver and
a mechanism, not a supply lever.

---

## 0. Verify-briefs corrections (per repo precedent)

All six dispatch items were checked against the frozen record before any work
was done. Five needed correction.

**C1 — `docs/t1-l1a-design.md` does not exist.** Confirmed by directory
listing. The ground-truth sources for the champion are:

| item | file |
|---|---|
| champion params, η | `data/t1_cmaes/run-001/winner_g8.json` |
| search meta, bounds, absolute E/A, η_pfa | `data/t1_cmaes/run-001/summary.json` |
| trajectory, §3 correlations, bound-corner PFA | `docs/t1-run-001-trajectory-analysis.md` |
| run-002 (does not dethrone) | `docs/t1-run-002-analysis.md` |
| G8-FAIL adjudication | `decisions/2026-07-31-t1-23-g8-fail-ruling.md` |
| ny32 infeasibility | `data/t1_cmaes/run-001/winner_g8_ny32.json` |
| parameterization, fab bounds C1/C2 | `scripts/t1_cmaes.py` (module docstring + `PARAM_BOUNDS` comment), `foundry/src/foundry/profile_mesh.py::trapezoid` |

**C2 — the champion is PROVISIONAL, not certified; there is no certified L1a
champion.** `winner_g8.json` records `"pass": false`, `g8_dev = 0.10418`
against `g8_tol = 0.10` — a G8 mesh-ladder failure by 0.42 percentage points.
The T1-23 ruling (2026-07-31) adjudicated this **non-blocking**: η_ny16 =
84.541 (not η_ny8 = 76.564) is "the number of record, with the explicit caveat
*provisional, G8 dev = 10.42 %, not yet ny16 → ny32 confirmed*", on the
grounds that every mesh-ladder result on record has ny8 *under*estimating η.
The mandated ny32 confirm was then found **INFEASIBLE** (T1-24,
`winner_g8_ny32.json`): two attempts (12 h, then 24 h cap aborted at 2 h) never
finished assembling the first BEM block, with 262 FIPPI panel-integration
warnings — a mesh-quality pathology of this exact geometry (α = 88.73°,
r = 5.37 nm, epr4) at ny32. STATE (M-02/Q-22) confirms run-002 did not dethrone
it (best η = 62.250, −18.7 % at the same ny8 tier) and that the number of
record is unchanged. **Consequence for this design: the prediction the
experiment would test carries a ≳10 % theory uncertainty before the experiment
starts.** This is Risk R6 below and it changes the recommended target profile.

**C3 — "f ≈ 0.78" is the PFA-ceiling corner, not the champion.** Verified in
`docs/t1-run-001-trajectory-analysis.md` §4(b): a CPU-only PFA grid scan over
the full bound box maxima at `hod = 1.8, f ≈ 0.775, α = 89.5°, r = 5.0 nm`
with η_pfa ≈ 692–697; `docs/p1-c-law-grade.md` L170 reproduces 698.7. Two
reasons not to design for it: (i) it is a *PEC-scaled* PFA figure, and STATE
records that this reference is invalid — `eta_pfa = 271.92` at the champion
already **exceeds the proven closest-approach ceiling 158.35**, and "a
reference that violates a theorem is not a valid reference"; (ii) no eval in
either CMA run has ever been performed at f > 0.53. Designed for the actual
champion: **hod = 1.79415, f = 0.40734, α = 88.7255°, r = 5.3716 nm**.

**C4 — the "period ~1 mm, depth ~10 µm" spec is wrong by 4–5 orders.** The
family is defined in gap units at a fixed 50 nm gap (`run_feasibility_batch.py`
L69: `MATERIAL, GAP_NM, LOD, NY, NWAVE = "Au", 50, 1.0, 8, 2`), so

- period λ = LOD × 50 nm = **50.0 nm** (not 1 mm — off by 2 × 10⁴)
- depth h = hod × 50 nm = **89.708 nm** (not 10 µm — off by 1 × 10²)

Full derived geometry in §2. The finite-cell analysis below uses these.

**C5 — the "×1.31 enhancement (15.24 vs 12.64)" conflates three unrelated
frozen numbers**, none of which this cell measures:

| number | what it actually is | source |
|---|---|---|
| 12.64 ± 0.4 (band 12.15–13.00) | certified **central floor in log₁₀ orders** of \|u\| for the N8 Ir/vacuum stack at a 0.7 nm gap | STATE, VC T1 verdict |
| 15.24 | the **buildable** figure for the same stack (5 nm cell, ML-continuity flag fires on the record row) | STATE |
| ×1.31 | **Q-34**'s ratio of the interdigitated *fab-scale ceiling* to *buildable*: 4.73e4 / 3.615e4 J/m³ = 1.3084 | STATE Q-34 |

12.64 and 15.24 are base-10 logarithms; their quotient is not a physical ratio.
They describe a different material (Ir), a different structure (planar film
stack), and a different gap (0.7 nm) from L1a. **This cell measures neither.**

**C6 — the named literature.** Resolved in §11: "**Liu et al.**" = Liu, Xu,
Klimchitskaya, Mostepanenko & Mohideen, *Phys. Rev. B* **100**, 081406(R)
(2019) + *Phys. Rev. A* **100**, 052511 (2019) — verified, and directly
relevant (they are the current AFM precision line). "**Krishna et al.**"
**could not be verified**: three searches (author + Casimir; author + corrugated
surface; author + nanostructure 2020–2022) returned no Casimir paper by any
author of that surname. I am not guessing a substitute. The two nearest
candidates a brief might have meant are Chiu/Banishev/Mohideen's corrugated-
surface line (*Phys. Rev. A* **66**, 032113 (2002) and successors) and
Shelden *et al.* (Munday group), *Nano Lett.* (2025), "Casimir Force Control
Enabled by 3D Nanostructures". Recorded as **citation not found**.

**C7 (new, mine).** The dispatch's implied protocol — "measure a force-vs-gap
curve at 100 nm–1 µm and extrapolate down" — is **refuted with numbers** in §4
for the unscaled structure: at d ≥ 300 nm the corrugated and flat surfaces are
indistinguishable to within a few percent, and the sign of the residual is
probably *negative*. The scaling axis (§5), not the gap axis, is the one to
move along.

---

## 1. Verdict

**(a) A 1 × 1 cm parallel-plate cell at the design gap is not merely hard, it
is infeasible by 2–4 orders of magnitude, and it is not the geometry to use at
any scale.** For the *corrugated* cell the near-field exponent is set by the
closest-approach distance s_min, not by the mean gap. Holding the plate-averaged
force to 1 % requires the gap to be uniform to ±6.35 % of s_min = **±0.354 nm at
the design point**; across 1 cm that is a tilt of 3.5 × 10⁻⁸ rad = **0.0073
arcsec**, on top of a surface figure requirement of the same 0.35 nm over
1 cm (≈ λ/1800 at 633 nm). Even at the ×8-scaled cell of §5 the requirement is
2.6 nm over 1 cm = 0.054 arcsec. No optical flat, no wafer, and no tilt stage
is within two orders of that. Klimchitskaya & Mostepanenko's review states the
same conclusion historically: on Lamoreaux's centimetre-size surfaces "the
presence of the so-called patch potentials and surface imperfections … prevents
from reaching the highly precise results". **Recommendation: sphere–plate,
with the 1 × 1 cm die used as a carrier for µm-scale patterned fields (§6).**
This is a deliberate deviation from the brief and it is stated plainly.

**(b) The design point itself (Au, 50 nm mean gap, 50 nm pitch, 89.7 nm deep,
s_min = 5.146 nm) is NOT MEASURABLE with today's technique.** Four independent
blockers, any one of which is disqualifying:

1. **Separation.** s_min = 5.15 nm is 4× below the smallest separation at
   which a Casimir force has ever been measured (Ederth 2000: 20–100 nm,
   template-stripped Au, crossed cylinders).
2. **Roughness.** At s_min = 5.15 nm, a PFA-level roughness correction is
   +1.1 % at 0.3 nm rms, **+4.4 % at 0.6 nm**, **+12.2 % at 1.0 nm**,
   **+49 % at 2.0 nm**. Best Au anywhere is 0.4 nm rms (template-stripped,
   flat only); Intravaia et al. measure **1.0 nm rms** on sputtered
   nanostructured Au and **1.5 nm** on electroplated lines, with ~10 nm
   thickness variation across a structure.
3. **Metrology.** η at the design point moves **−29 %/+52 % for ∓2 nm of
   groove depth** and **+46 %/−26 % for ∓1 nm of distance-zero error**;
   +10 nm of extra depth makes the surfaces touch. Sub-ångström control of a
   90 nm etch and of the absolute distance zero is required. Nothing does that.
4. **Fabrication.** The structure is an Au ridge **18.4 nm wide and 89.7 nm
   tall** (aspect 4.88) on a 50 nm pitch. The best demonstrated Au grating of
   this class (Intravaia et al. 2013) is 90–200 nm wide, 200–500 nm tall, on a
   250–800 nm pitch — a factor ≈5 coarser in every lateral dimension.

**(c) A geometrically scaled cell IS measurable with effort, and it tests the
physics that matters.** Scaling all lengths by S = 8 (400 nm pitch, 717.7 nm
deep, 147 nm ridges, 43 nm fillets, 400 nm mean gap, s_min = 41.2 nm) puts
every requirement inside or just past demonstrated capability, and the
hypothesis under test — the **beyond-PFA diffraction factor g** — is a 50–90 %
effect, not a 1 % effect. **Statistics is not the limit anywhere**: a
MEMS torsional oscillator (23 fN/√Hz thermal noise) sees the S = 8 corrugated
signal at SNR ≈ 2.5 × 10⁴ in one second. Systematics — geometry metrology and
the distance zero — are the whole game (§10).

**(d) Overall grade: MEASURABLE WITH EFFORT, for a scaled proxy of the
champion; NOT MEASURABLE for the champion itself.** The scaled experiment
validates (i) SCUFF-EM's beyond-PFA prediction for the trapezoid family, and
(ii) the mechanism that all downstream L1a numbers rest on. It does *not*
validate η = 84.541 at the 50 nm coordinate, because the material response is
not scale-invariant (§5).

---

## 2. The champion, in physical units

Read from `data/t1_cmaes/run-001/winner_g8.json`; geometry derived through
`foundry.profile_mesh.trapezoid` at `GAP_NM = 50`, `LOD = 1.0`.

| quantity | value |
|---|---|
| material / mean gap d / period λ | Au / 50.000 nm / **50.000 nm** (λ/d = 1) |
| groove depth h (peak-to-valley) | **89.708 nm** (h/d = 1.79415) |
| ridge top flat | **18.371 nm** |
| trench bottom flat | **27.637 nm** |
| sidewall angle α / wall run | 88.7255° / 1.996 nm |
| corner fillet r (all 4 corners) | **5.3716 nm** |
| closest approach s_min = d − h/2 | **5.14614 nm** (C1 floor is 5 nm) |
| farthest approach s_max = d + h/2 | 94.854 nm |
| ridge aspect ratio h / top | **4.883** |
| mean surface height ⟨z⟩ | −8.312 nm (below the mid-plane) |

Convention that matters for the experiment: **d is measured to the corrugation
mid-plane**, not to the ridge tops. The ridge tops sit at d − h/2 = 5.146 nm
and the trench floors at d + h/2 = 94.854 nm. This is the C1 constraint's own
convention (`t1_cmaes.py`: "hod upper bound 1.8 = hod_max(50 nm): min local gap
d − h/2 ≥ 5 nm").

### What the number of record decomposes into

Reproduced by `t1_poc_cell_design.py --check` (pins P1–P4, all PASS):

| factor | value | meaning |
|---|---|---|
| η_pfa (PEC-scaled) | 271.9204 | `summary.json::eta_pfa_profile`, bit-exact — **invalid as a reference** (exceeds the 158.35 ceiling) |
| dispersion factor | 0.18285 | real-Au vs PEC at the closest-approach frequency |
| **η_PFA, material-aware** | **49.7217** | ∫ over the profile of the *Au* Lifshitz energy |
| **diffraction factor g** | **1.70028** | 84.5408 / 49.7217 — the beyond-PFA physics |
| **η measured (SCUFF, ny16)** | **84.5408** | provisional, G8 dev 10.42 %, ny32 infeasible |
| η_max (closest-approach bound) | 158.3473 | Kenneth–Klich / envelope corollary, `t1_closest_approach_bound.py` |
| \|E/A\| | 1.0419 × 10⁻⁴ J/m² | = 84.5408 × 1.23245 × 10⁻⁶ |
| \|u\| = \|E/A\|/d | 2.0838 × 10³ J/m³ = **10^3.319** | |

**g = 1.700 is the claim under test.** It is the only part of η that is
genuinely a prediction of the solver rather than of the Lifshitz formula plus
a shape integral. Everything else in the chain (the flat-Au reference, the PFA
sum) is textbook and independently reproducible on a laptop.

---

## 3. The observable — stated precisely

The cell must measure a **ratio of a corrugated field to a flat field on the
same die, with the same probe, at the same separation**, as a function of
separation. Three inequivalent ratios exist and the brief did not distinguish
them; SCUFF's η is the *first*:

| observable | equals | design-point PFA value |
|---|---|---|
| η_E — plane-plane **energy** ratio | what SCUFF computes; what "η" means everywhere in this repo | 49.72 (PFA) → 84.54 (measured) |
| η_F — plane-plane **pressure** ratio | −(d/dd) of the above | **399.05 (PFA)** |
| sphere-plate **force** ratio | = η_E exactly, since F_sph(d) = 2πR·E_pp(d) | 49.72 (PFA) |
| sphere-plate **force-gradient** ratio | = η_F exactly, since ∂F_sph/∂d = −2πR·P_pp(d) | 399.05 (PFA) |

So:

- **A sphere-plate *static force* measurement returns η_E directly** — the
  exact quantity SCUFF reports. This is the primary observable.
- **A sphere-plate *frequency-shift* (force-gradient) measurement returns
  η_F** — the plane-plane pressure ratio. This is the Decca/Intravaia
  observable, P(z) = −(1/2πR)·∂F/∂z, and it is ≈8× larger than η_E at the
  design point (which is why it is the sensitive channel, and also why it is
  ≈8× more sensitive to a distance error).
- A parallel-plate/mesa force also returns η_F.

**Primary reported quantity: g(d) ≡ P_measured(d) / P_PFA(as-built geometry, d),**
i.e. Intravaia's Fig. 3 observable. Reason: η itself depends steeply on the
as-built depth and on the distance zero (§9), whereas both numerator and
denominator of g carry the same leading f·E(s_min) factor, so a common error in
s_min largely divides out. **Caveat, stated up front: this cancellation is not
exact and is not proved here.** The pre-registration must compute ∂ln g/∂h and
∂ln g/∂d₀ with SCUFF (three extra rows) before the run; if it turns out that
g is as depth-sensitive as η, the experiment's precision claim drops to the
raw-η budget of §10.

**Validate / refute bands** (S = 8 cell, at the design coordinate d = λ):

| outcome | reading |
|---|---|
| g(d) = 1.00 ± 0.10 | **REFUTES** the beyond-PFA enhancement: additivity is sufficient; SCUFF's g = 1.70 is a solver artifact. Kills the L1a "shape lever" story. |
| g(d) = 1.5–1.9 | **VALIDATES** the mechanism at the pre-registered level |
| g(d) > 2.2 | anomaly — check first against η_max(S=8) = 359.3; a measured η above that violates a *theorem* (Kenneth & Klich; `t1_closest_approach_bound.py`) and is a bug, not a discovery (static analogue of the F3 convention) |
| g(d) < 0.8 | **REFUTES**, and lands in Intravaia's unexplained reduction regime (Risk R1) |

The exact centre of the H1 band must be re-frozen by a SCUFF run at the
*scaled* coordinate before any hardware is made — g is a function of the
coordinate, not a universal constant (§5).

---

## 4. Why "measure at 100 nm–1 µm and extrapolate down" fails

The dispatch proposed measuring the champion structure over 100 nm–1 µm. The
enhancement does not survive to those separations. Fixed structure
(λ = 50 nm, h = 89.7 nm), varying the mean gap:

| d (nm) | s_min (nm) | η_E (PFA) | η_F (PFA) | η_max (bound) | \|P_flat\| (Pa) |
|---:|---:|---:|---:|---:|---:|
| 50 | 5.15 | **49.72** | **399.05** | 158.35 | 58.86 |
| 55 | 10.15 | 15.93 | 73.82 | 46.89 | 42.90 |
| 60 | 15.15 | 8.54 | 29.37 | 24.06 | 32.10 |
| 70 | 25.15 | 4.24 | 10.31 | 11.21 | 19.14 |
| 100 | 55.15 | 1.88 | 2.95 | 4.34 | 5.68 |
| 200 | 155.15 | 1.12 | 1.26 | 1.97 | 0.494 |
| 300 | 255.15 | 1.03 | 1.08 | 1.56 | 0.112 |
| 500 | 455.15 | 0.99 | 1.00 | 1.31 | 0.0165 |
| 1000 | 955.15 | 0.986 | 0.985 | 1.14 | 0.00114 |

**η_E falls by a factor of 26 between d = 50 and d = 100 nm.** By 300 nm the
PFA prediction is within 3 % of unity, and the *true* answer is probably a few
percent *below* unity: modelling the grating in its large-gap limit as a
homogeneous effective layer of thickness h on bulk Au (repo TMM,
`lifshitz_multilayer.lifshitz_nlayer_E_per_A`, upper half-space Au) gives

| d (nm) | s to ridge tops | Maxwell-Garnett | Wiener bracket | PFA |
|---:|---:|---:|---:|---:|
| 200 | 155 | 1.027 | [0.81, 1.78] | 1.122 |
| 300 | 255 | 0.935 | [0.81, 1.45] | 1.029 |
| 500 | 455 | 0.919 | [0.86, 1.24] | 0.993 |
| 1000 | 955 | 0.943 | [0.92, 1.11] | 0.986 |

(the Wiener bracket is wide at 200 nm because s/λ = 3.1 is outside EMA
validity; it tightens as s/λ grows). This is exactly the sign Intravaia et al.
measured for deep Au gratings at large separation.

**Conclusion.** A 100 nm–1 µm force-vs-gap curve on the *unscaled* champion
would be a measurement of a few-percent *reduction*, carrying no information
about a claimed ×84.5 *enhancement* at 50 nm. Any agreement or disagreement at
those separations would be uninformative about g. **Reject that protocol.**

---

## 5. The viable design: geometrically scaled cells

Scale every length of the profile — period, depth, ridge, fillet — *and* the
mean gap by the same factor S. This is the only axis that reduces every
difficulty simultaneously (separation ↑ S, roughness fraction ↓ S, metrology
tolerances ↑ S, lithographic CD ↑ S) while holding the dimensionless geometry
(λ/d = 1, h/d = 1.794, f, α, r/d) exactly fixed — i.e. holding the *diffraction*
physics fixed.

| S | pitch (nm) | depth (nm) | ridge (nm) | trench (nm) | fillet (nm) | s_min (nm) | η_E (PFA) | η_F (PFA) | η_max | \|P_corr\| (Pa) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 50 | 89.7 | 18.4 | 27.6 | 5.4 | 5.15 | 49.7 | 399 | 158 | 2.35e4 |
| 2 | 100 | 179.4 | 36.7 | 55.3 | 10.7 | 10.29 | 62.0 | 487 | 199 | 2766 |
| 4 | 200 | 358.8 | 73.5 | 110.5 | 21.5 | 20.58 | 81.3 | 627 | 262 | 309 |
| **8** | **400** | **717.7** | **147.0** | **221.1** | **43.0** | **41.17** | **110.6** | **852** | **359** | **32.6** |
| 10 | 500 | 897.1 | 183.7 | 276.4 | 53.7 | 51.46 | 122.1 | 947 | 398 | 15.6 |
| 20 | 1000 | 1794.2 | 367.4 | 552.7 | 107.4 | 102.92 | 162.1 | 1304 | 533 | 1.49 |

**Scaling is not exact, and that is a feature, not a bug.** Casimir energy is
scale-invariant only for perfect conductors. Real Au becomes *more* reflective
in the relevant band as separations grow (the local exponent of |E_flat| at
s_min rises 2.096 → 2.355 from S = 1 to S = 8), so η_PFA rises with S. **A
scaled cell does not measure η = 84.5; it measures a different, larger η at its
own coordinate.** What transfers is the *dimensionless* diffraction factor
g(λ/d, h/d, f, α, r/d; material), and even that carries a residual material
dependence. The honest claim for this experiment is therefore:

> The scaled cell tests whether SCUFF-EM's beyond-PFA prediction for the L1a
> trapezoid family is correct, at a coordinate one can actually build. It does
> not directly measure the 50 nm champion. The 50 nm number then rests on
> (validated solver) × (separately validated Au ε(iξ)) — which is a much
> stronger position than the current SCUFF-only, unvalidated, G8-failed one.

**Recommended primary: S = 8.** Rationale:

- **Fabrication.** 400 nm pitch, 147 nm ridges, 718 nm deep = aspect 4.88.
  Intravaia et al. built Au gratings at 300 nm pitch / 130 nm wide / 480 nm
  tall (aspect 3.7) by e-beam lithography into a ZEP520 mould followed by AuCN
  electroplating, and 100 nm wide / 380 nm tall (aspect 4:1) by conformal Au
  sputtering onto an HSQ mould with 9.5:1 aspect. S = 8 is one modest step past
  the published state of the art; S = 4 (73 nm ridges) is below their smallest
  demonstrated width and is *not* recommended as the primary.
- **Separation.** s_min = 41.2 nm — comfortably inside the measured range of
  every AFM/MEMS Casimir experiment since 1998.
- **Roughness.** At 1.0 nm rms (Intravaia's measured sputtered-Au value) the
  correction at s_min is **+0.23 %**; at 1.5 nm, +0.52 %. Negligible.
- **Metrology.** ±2 nm depth → ±5.2 %/5.6 % in η; ±1 nm distance zero →
  ∓4.6 %. Both are within demonstrated capability (§9).
- **Forces.** With a R = 150 µm sphere: F_corr = 0.567 nN, ∂F/∂z = 0.0307 N/m;
  flat control F = 5.13 pN, ∂F/∂z = 3.6 × 10⁻⁵ N/m. Both far above noise (§8).

### 5a. Strongly recommended variant: build the S = 8 cell in silicon, not gold

Three of the four fabrication risks (§12 R3, R5, R7) are *gold* problems, not
geometry problems: noble metals cannot be dry-etched cleanly, conformal Au
rounds the corners past what the profile can represent, and sidewall Au is only
~1.5 skin depths thick. All three vanish if the corrugation is etched directly
into **doped single-crystal silicon**, which is in the T1 palette
(`{Au, Si, SiO₂}`) and whose ε(iξ) is the *best-audited* model this repo owns —
`lifshitz_ref.eps_si`, a 4-oscillator Ninham–Parsegian fit to the KK transform
of primary measured data (Franta 2017 + Henke 1993), validated on four
independent physical constraints (f-sum n_eff = 14.20 vs Z = 14; valence
plasmon 16.60 vs 16.7 eV; KK closure on ε(0) to 0.02 %) — versus `eps_au`,
which STATE records as *not* audited to that standard (§12 R5).

And the precedent is exact: **Chan et al. 2008 measured a 400 nm-period,
≈1 µm-deep Si trench array against an Au sphere** — the same pitch and within
1.4× the depth of the S = 8 cell. Deep-RIE also gives near-vertical sidewalls
and sharp corners natively, which is what the profile's r ≤ ~0.15 d fillet cap
demands.

Costs of the substitution, stated honestly: (i) it is a different coordinate
again — Si's lower ε(iξ) gives a *smaller* absolute η than Au (STATE:
Si/Au = 0.686 at 50 nm; Si overtakes Au only below d\* = 12.6 nm), so the cell
must be re-predicted from scratch with SCUFF; (ii) with an Au sphere it is a
*dissimilar* pair, so the Kenneth–Klich closest-approach bound in its
same-material form does not apply as an F3-style gate and an asymmetric bound
must be derived or the gate dropped; (iii) it validates the solver and the
diffraction mechanism, but says nothing directly about the Au champion's
material factor. **Recommendation: fabricate both — Si fields for a low-risk
first light, Au fields on the same die for the material-faithful measurement.**
The layout of §6 already has the field budget for it.

**Secondary: S = 4** (200 nm pitch), as a *period-scaling* control — the
beyond-PFA factor's dependence on λ/s_min is the sharpest discriminator against
"it's just additivity plus a distance offset", and Intravaia found the
short-separation enhancement grows as the period shrinks at fixed filling
factor. If the fab can only reach 90 nm ridge widths, S = 4 becomes a
partially-relaxed variant (see §12 R3).

---

## 6. Cell layout on a 1 × 1 cm die, and geometry choice

**Geometry: sphere–plate, dynamic (frequency-shift) detection, with a static
force channel as cross-check.** Reasons, in order of force:

1. **No parallelism requirement at all.** A sphere has no tilt degree of
   freedom that couples at first order. Intravaia state it plainly: "The use of
   a sphere instead of another planar surface avoids the problem of keeping the
   two objects parallel".
2. **Snap-in.** The Casimir stiffness of a 100 × 100 µm mesa at the S = 8
   coordinate is **24.9 N/m**, and 1.33 × 10⁵ N/m at the design point — far
   above the effective stiffness of any Casimir transducer (Decca's torsional
   oscillator is ~1 N/m referred to the sphere). A mesa cell would snap in. The
   same cell probed by a R = 150 µm sphere has k_Casimir = **0.031 N/m** —
   stable against any cantilever softer than ~0.3 N/m by the usual ×10 margin.
3. **Direct access to η_E.** F_sph = 2πR·E_pp exactly under PFA-in-the-sphere,
   whose error is O(d/R) ≈ 3 × 10⁻³ at d = 400 nm, R = 150 µm; Decca's error
   analysis conservatively charges the full z/R.

**Die layout (1 × 1 cm, ≈40 fields).** This is where the 1 cm die earns its
keep — not as one big plate, but as a field array that lets one apparatus
measure the ratio *and* its systematic derivatives without breaking vacuum:

| field class | count | contents |
|---|---|---|
| A — champion, S = 8 | 6 | 100 × 100 µm patterned fields, nominal geometry |
| B — flat controls | 6 | unpatterned Au pads, ≥100 × 100 µm, interleaved with A (Intravaia's layout: gratings "limited by two uniform films used for calibration and reference") |
| C — depth ladder | 4 | S = 8 geometry at h × {0.90, 0.95, 1.05, 1.10} — measures ∂η/∂h *in situ* instead of trusting cross-section TEM |
| D — CD ladder | 4 | ridge CD ± {5, 15} nm |
| E — period scaling | 4 | S = 4 and S = 12 at the same λ/d, h/d |
| F — large-period control | 3 | λ/d = 8 at the same h/d — sits in Intravaia's *reduction* regime, so the known open anomaly (R1) is measured on the same die with the same probe |
| G — metrology coupons | 6 | sacrificial fields for cross-section TEM/SEM and AFM after the run |

Fields must be ≥100 µm across: Intravaia found finite-size effects vanish only
once the sphere centre is ≥10 µm from a field edge.

**Sphere.** R = 150–300 µm sapphire or fused-silica, 1 nm Cr + ≥200 nm Au
(≥200 nm is optically thick: the repo's own T1-28 n-layer TMM finds an
Au(100 nm)/SiO₂ stack reproduces bulk Au to 2 × 10⁻⁵ at both 5 and 50 nm gaps).
Form error must be ≲5 % of s_min = **2.1 nm** over the contributing footprint,
which is small: the region within which the local separation grows by 10 % of
s_min has radius 1.11 µm (R = 150 µm) to 1.57 µm (R = 300 µm) — i.e. only
**5.6 to 7.9 grating periods across**. That is few enough that the result
depends weakly on the lateral registration of the sphere against the grating.
**Mitigation (mandatory): scan the sphere laterally over ≥1 full period in
≥8 steps at each z and average.** As a bonus this measures the lateral Casimir
force, which for a deep grating is itself a strong non-additivity signature
(Chiu/Banishev/Mohideen line).

---

## 7. Expected forces and force gradients

`t1_poc_cell_design.py`, PFA-level, Au from `lifshitz_ref.eps_au`. Flat-Au
anchor: |E/A|(50 nm) = 1.23245 × 10⁻⁶ J/m² (= the frozen S2 target row),
|E/A|(5 nm) = 2.0729 × 10⁻⁴ J/m² (= the frozen Au ceiling).

**S = 8 cell, R = 150 µm sphere, vs separation:**

| d (nm) | s_min (nm) | η_E | η_F | F_corr (N) | F_flat (N) | ∂F/∂z corr (N/m) | ∂F/∂z flat (N/m) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 400 | 41.2 | 110.6 | 852 | 5.67e−10 | 5.13e−12 | 3.07e−2 | 3.61e−5 |
| 440 | 81.2 | 30.3 | 138 | 1.19e−10 | 3.92e−12 | 3.48e−3 | 2.52e−5 |
| 500 | 141.2 | 11.3 | 35.1 | 3.07e−11 | 2.72e−12 | 5.45e−4 | 1.55e−5 |
| 600 | 241.2 | 4.82 | 10.9 | 7.79e−12 | 1.62e−12 | 8.39e−5 | 7.74e−6 |
| 800 | 441.2 | 2.27 | 3.73 | 1.60e−12 | 7.06e−13 | 9.54e−6 | 2.56e−6 |
| 1200 | 841.2 | 1.37 | 1.74 | 2.97e−13 | 2.16e−13 | 9.19e−7 | 5.28e−7 |

**Candidate transducers and their thermal force noise** √(4k_BTk/ω₀Q) at 300 K:

| transducer | k | f₀ | Q | noise | SNR on F_corr(400 nm) in 1 s |
|---|---|---|---|---|---|
| MEMS torsional oscillator (Decca/Intravaia class) | ~1.4 N/m referred to sphere | 713 Hz | 10⁴ | **23 fN/√Hz** | 2.5 × 10⁴ |
| soft AFM cantilever (Mohideen class) | 0.01 N/m | 10 kHz | 3 × 10⁴ | **0.30 fN/√Hz** | 1.9 × 10⁶ |
| stiff AFM cantilever | 1 N/m | 70 kHz | 3 × 10⁴ | 1.1 fN/√Hz | 5 × 10⁵ |
| torsion balance (Lamoreaux/Sushkov class) | — | — | — | pN-class, but only usable at ≳0.6 µm | not applicable here |

Even the *flat control* — the smallest signal in the experiment at 5.13 pN —
reaches 0.044 % statistical precision in 100 s on the MEMS oscillator.
**Integration time is a non-issue; a full 30-point ρ(d) curve with 45
repetitions (Intravaia's protocol) is a few days of unattended running.**
Ruling: **use the MEMS torsional oscillator** — not for sensitivity (the soft
cantilever wins by 80×) but because it is the only transducer with a published
sub-percent absolute-force error budget and a demonstrated grating-compatible
electrostatic calibration.

**Mechanics (no failure modes found).** Normal stress on the ridge top facet
is 112 Pa at S = 8 (79.5 kPa at the design point) — six orders below Au's yield
strength and three below the Euler-buckling stress of the ridge (681 MPa,
scale-invariant since the slenderness 4.88 is). Lateral Casimir attraction
between adjacent ridges across the trench is 0.34 Pa at S = 8 (409 Pa at
S = 1): no collapse or stiction risk from the Casimir force itself. For the
record, a hypothetical 1 × 1 cm parallel-plate cell at the design point would
carry **2.35 N of attractive force (23.5 kPa ≈ 0.23 atm)** — another reason
that geometry is not on the table.

---

## 8. Background subtraction

### 8.1 Residual and patch potentials

Electrostatic pressure ε₀V²/2d² versus Casimir pressure:

| S | d (nm) | \|P_flat\| (Pa) | \|P_corr\| (Pa) | V for 1 % of *flat* | V for 1 % of *corrugated* |
|---:|---:|---:|---:|---:|---:|
| 1 | 50 | 58.86 | 2.35e4 | 18.2 mV | ~85 mV |
| 4 | 200 | 0.494 | 309 | 6.68 mV | ~31 mV |
| 8 | 400 | 0.0383 | 32.6 | **3.72 mV** | **~17 mV** |

The corrugated column uses the fact that corrugation enhances the
electrostatic pressure only as (d/s_min)² (capacitance ∝ 1/s) while it enhances
the Casimir pressure as (d/s_min)^{p+1} with p + 1 = 3.355 — a net relative
suppression of the electrostatic background by (d/s_min)^{p−1} = **×21.8**, i.e.
a **×4.7 relaxation of the voltage tolerance on the corrugated field**.
**So the flat control, not the corrugated cell, sets the electrostatic
requirement.** Nulling to ≲1 mV is routine (Decca, Intravaia, Mohideen all do
better).

**Procedure.** (i) Apply V between sphere and field, sweep, fit the parabola,
extract V₀(z) and the capacitance gradient; (ii) verify V₀ is z-independent and
field-independent — Intravaia explicitly "checked that V₀ is independent of
position when the sphere is either on top of the pad or above the
nanostructured surface"; (iii) subtract the residual electrostatic term.

**How corrugation complicates this — three ways, all manageable:**

1. **The capacitance is not the parallel-plate one.** ∂C/∂z for a deep grating
   must be computed for the *as-built* profile. Intravaia solved this with a
   2-D COMSOL FEM (translational symmetry along the grooves, two periods,
   mesh-deformation parametric sweep, numerical error < 2 × 10⁻³) and found
   grating-based and pad-based calibrations "experimentally indistinguishable".
   **This turns a systematic into an asset**: the electrostatic C(z) of a deep
   grating is a strong, independent function of h, f and α, so fitting it
   *measures the as-built profile in situ* — a second, independent handle on
   the dominant geometric systematic of §9.
2. **Different facets, different work functions.** Ridge tops, sidewalls and
   trench floors are different crystallography and different deposition
   history, so the patch structure acquires a *deterministic* component at the
   grating period rather than being a stationary random field. It shows up as
   a lateral-position-dependent V₀ — detectable by the same lateral scan that
   §6 already mandates for registration averaging. If V₀ modulates at the
   grating period, the patch model must be upgraded before the ratio is
   quoted.
3. **Sidewall Au thickness.** In a conformal-deposition process the sidewalls
   receive ~0.25 of the nominal thickness (Intravaia's measured conformality),
   so a 130 nm nominal deposit leaves ~32 nm on a sidewall — only ~1.5 skin
   depths at these frequencies (c/ω_p ≈ 22 nm for Au). Thin sidewalls are
   partially transparent and change both the electrostatics and the Casimir
   result. **Requirement: ≥100 nm Au everywhere, verified by cross-section.**

### 8.2 Thermal drift

The measurement is a *ratio between two fields*, so a z-drift between the
corrugated and flat measurement maps straight into the ratio: at S = 8,
**1 nm of drift = 4.6 % of η**. Requirements: (i) interleave corrugated and
flat fields on a timescale short compared to the drift time constant
(lateral translation, not z-retraction); (ii) carry a common absolute
reference — Intravaia's single-mode fibre interferometer achieved δD = 0.25 nm
rms, dominated by closed-loop feedback stability, with positioner repeatability
< 0.2 nm; (iii) temperature-stabilise the chamber and record it, because a
1 ppm/K expansion over a 1 cm stack is 10 nm/K.

### 8.3 Vibration and vacuum

Intravaia's numbers are the specification to copy: P = 2.6 × 10⁻⁵ Pa,
active vibration isolation on an optical table, passive magnetic damping,
vibration amplitude **< 10 pm over 10–1000 Hz** at the sample. At 10 pm the
induced η error is 5 × 10⁻⁴ — negligible. Vacuum is required not for gas
damping alone but for hydrocarbon-contamination control: Liu et al. (2019)
found UV + Ar-ion cleaning of chamber and test bodies necessary to "eliminate
the role of electrostatic patches".

### 8.4 Roughness

PFA-level correction at the closest-approach facet, ½p(p+1)(σ/s_min)²:

| σ_rms | S = 1 (s_min 5.15 nm) | S = 4 (20.6 nm) | S = 8 (41.2 nm) |
|---:|---:|---:|---:|
| 0.3 nm | +1.10 % | +0.078 % | +0.021 % |
| 0.6 nm | +4.41 % | +0.31 % | +0.084 % |
| 1.0 nm | +12.2 % | +0.87 % | +0.23 % |
| 1.5 nm | +27.6 % | +1.95 % | +0.52 % |
| 2.0 nm | +49.0 % | +3.46 % | +0.93 % |

At S = 8 with Intravaia's measured 1.0–1.5 nm rms, roughness is a
**sub-percent** correction. At the design point it is a first-order systematic
that on its own would prevent a 10 % measurement.

---

## 9. Precision requirement and discrimination

**What must be resolved.** H0 (pure additivity / PFA): g = 1.00. H1 (SCUFF
beyond-PFA): g ≈ 1.5–1.9 (the design-point value is 1.700; the exact H1 centre
for the S = 8 coordinate must be re-frozen with SCUFF pre-run). **The
separation between the hypotheses is 50–90 % of the signal.** With statistical
precision of order 10⁻³ (§7), a ≥5σ discrimination needs only that the *total*
systematic on g be held below ≈10–15 %.

**State of the art in fractional precision** — this is the yardstick, and the
experiment does not need to reach it:

| experiment | geometry | separations | total experimental error |
|---|---|---|---|
| Decca et al., PRD **75**, 077101 (2007) | Au sphere R = 151.3 µm / Au plate, MEMS torsional oscillator, frequency shift → P(z) = −(1/2πR)∂F/∂z | 160–750 nm | **0.19 % at 160 nm, rising to 9.0 % at 750 nm** (95 % conf.) |
| Liu et al., PRB **100**, 081406(R) / PRA **100**, 052511 (2019) | Au sphere/plate, dynamic AFM, UV + Ar-ion cleaning, soft cantilever | 250–1300 nm | 6× reduction in systematic vs prior AFM work; excludes Drude to 1100 nm |
| Intravaia et al., NComms **4**, 2515 (2013) | Au sphere R = 151.7 µm / Au **grating**, MEMS | 200–1000 nm | few-% error bars (variance of mean over 45 repetitions); theory error < 2 % |
| Chan et al., PRL **101**, 030401 (2008) | Au sphere / Si trench array, MEMS | 150–500 nm | deviations up to 20 % from PAA/PFA resolved |
| Mohideen & Roy, PRL **81**, 4549 (1998); Harris et al., PRA **62**, 052109 (2000) | Au sphere/plate, AFM | 100–900 nm | ~1 % statistical at closest separation |
| Ederth, PRA **62**, 062104 (2000) | template-stripped Au, crossed cylinders, 0.4 nm rms | **20–100 nm** (the record short separation) | "good agreement", not sub-percent |
| Bressi et al., PRL **88**, 041804 (2002) | true parallel plates (cantilever) | 0.5–3 µm | 15 % |
| Lamoreaux, PRL **78**, 5 (1997) | torsion pendulum, cm-scale plate | 0.6–6 µm | ~5 % |
| Sushkov et al., Nat. Phys. **7**, 230 (2011) | Au sphere/plate, torsion balance | 0.7–7 µm | thermal-force regime |

Two things follow. (i) At d ≈ 400 nm, the achievable statistical + apparatus
error is ~1–3 %, five times better than needed to resolve a 70 % effect.
(ii) **Nobody has ever measured a Casimir force below 20 nm**, which is the
independent confirmation of §1(b).

**The real budget is geometric.** With errors added in quadrature at S = 8, a
±10 % determination of η requires simultaneously:

| knob | tolerance for ~5 % each | as a fraction of the feature |
|---|---|---|
| groove depth h | **±2 nm** (of 717.7 nm) | 0.28 % |
| distance zero d₀ | **±1.1 nm** | — |
| ridge CD | ±6 nm (of 147.0 nm) | 4 % |
| sidewall angle α | ±0.55° (of 88.73°) | ±6.9 nm of run over the wall |

All four are at or just past routine. **±3 % on η is not achievable**;
±10–15 % is. That is why the primary reported quantity is g and not η (§3) —
and why the pre-registration must prove that g is less geometry-sensitive
than η before the claim is made.

---

## 10. Fab-tolerance sensitivity

Material-aware PFA, `t1_poc_cell_design.py`, errors quoted in each cell's own
nanometres. (PFA is used because it is analytic and because the *sensitivities*
— unlike the absolute η — are dominated by the near-contact facet, which PFA
handles correctly. The absolute values carry the g = 1.70 factor on top.)

| knob | δ | Δη at S = 1 (design point) | Δη at S = 8 (400 nm pitch) |
|---|---|---:|---:|
| depth h | −5 nm | **−54.3 %** | −12.3 % |
| | −2 nm | −29.5 % | −5.2 % |
| | +2 nm | **+52.2 %** | +5.6 % |
| | +5 nm | +259.7 % | +14.9 % |
| | +10 nm | **surfaces touch** | +33.0 % |
| ridge CD | −5 nm | −31.8 % | −4.1 % |
| | +10 nm | +63.6 % | +8.1 % |
| | −10 nm | *fillet no longer fits* | −8.1 % |
| sidewall α | −0.5° | −4.2 % | −4.4 % |
| | −1° | −8.4 % | −8.7 % |
| | −2° | −16.9 % | −17.5 % |
| | −4° | −34.0 % | −35.2 % |
| fillet r | nominal | 5.372 nm | 43.0 nm |
| | +1.6 nm / +17 nm | −9.7 % | −14.1 % (at r = 60 nm) |
| | ≥10 nm / ≥80 nm | **geometrically infeasible** | **geometrically infeasible** |
| distance zero d₀ | +1 nm | −26.3 % | −4.6 % |
| | +2 nm | −42.9 % | −8.8 % |
| | −5 nm | **surfaces touch** | +28.6 % |

**Which tolerance dominates the risk:**

1. **Groove depth — by a wide margin, and consistent with the run's own
   statistics.** `docs/t1-run-001-trajectory-analysis.md` §3 finds hod is "the
   dominant driver by a wide margin", r(hod, log η) = **0.955** versus 0.479
   for α, −0.205 for f and 0.112 for r, with the champion at 98.7 % of the hod
   bound. The physical reason is now explicit: η is a near-contact quantity and
   depth error moves s_min at half rate, so ∂ln η/∂h = +0.160 nm⁻¹ at S = 1
   and +0.0234 nm⁻¹ at S = 8. Note the *asymmetry*: depth errors are
   catastrophic in one direction (touch) and merely expensive in the other.
2. **Distance zero — the same sensitivity in disguise**, ∂ln η/∂d₀ =
   −0.319 nm⁻¹ at S = 1, −0.0469 nm⁻¹ at S = 8, i.e. exactly ×2 the depth
   sensitivity, since d₀ moves s_min at full rate. Depth and distance-zero
   errors are *degenerate* in η and can only be separated by an independent
   geometric measurement (cross-section TEM, or the electrostatic C(z) fit of
   §8.1).
3. **Sidewall angle — scale-invariant, and therefore the one that scaling does
   not help.** Δη/η for a given Δα is essentially the same at S = 1 and S = 8
   (−8.4 % vs −8.7 % per degree) because α is a dimensionless parameter. At
   α = 88.73° the wall run is only 1.996 nm (16.0 nm at S = 8), so a 1°
   deviation is a 2.2 nm (17.7 nm) change in run — well inside normal DRIE/RIE
   sidewall variation. **This is the tolerance that scaling cannot buy off, and
   it is the one to specify hardest to the fab.**
4. **Ridge CD — benign at S = 8** (±4.1 % for ±5 nm) and second-order at S = 1
   (±31.8 % for ±5 nm) only because 5 nm is 27 % of an 18.4 nm ridge. Note
   that the run's own correlation for f is weakly *negative* (−0.205) while
   this PFA sensitivity is positive; the correlation is a search-trajectory
   statistic contaminated by the low-hod exploration phase (the analysis
   document flags exactly this), whereas the sensitivity here is a local
   derivative at the champion. Do not read the two as contradicting.
5. **Fillet radius — a hard geometric wall, and a fab-process constraint that
   was not obvious.** `_fillet_chain`'s tangent-offset condition caps r at
   ≈0.15 gap units for this (hod, f, α): r = 10 nm at S = 1 (80 nm at S = 8)
   already **fails to fit**. So the profile cannot absorb the corner rounding
   a thick conformal deposition would impose — Intravaia's 130 nm conformal Au
   sputter would round the ridge top to ≈130 nm radius at S = 8, which this
   profile *cannot represent at all*. **Consequence: the S = 8 cell must be
   made by a mould/electroplating route (which inherits the mould's corner
   sharpness), not by conformal deposition onto a template.** Within the
   feasible window the sensitivity is mild: 43 → 60 nm costs 14.1 %.

---

## 11. Literature anchors used

- **Lamoreaux**, PRL **78**, 5 (1997) — torsion pendulum, 0.6–6 µm, ~5 %;
  cm-scale plate. Cited here for the negative lesson: Klimchitskaya &
  Mostepanenko's 2023 review (arXiv:2310.14026) states that patch potentials
  and surface imperfections on centimetre-size surfaces *prevent* high
  precision. This is the literature basis for §1(a).
- **Mohideen & Roy**, PRL **81**, 4549 (1998); **Harris, Chen & Mohideen**,
  PRA **62**, 052109 (2000) — AFM sphere-plate, Au, ~1 % statistical at the
  closest separation.
- **Ederth**, PRA **62**, 062104 (2000) — template-stripped Au, ≤0.4 nm rms,
  crossed cylinders, **20–100 nm**. The record short separation; the anchor
  for "5 nm has never been done".
- **Bressi, Carugno, Onofrio & Ruoso**, PRL **88**, 041804 (2002) — the only
  true parallel-plate Casimir measurement, 0.5–3 µm, 15 %.
- **Decca, López, Fischbach, Klimchitskaya, Krause & Mostepanenko**, PRD **75**,
  077101 (2007), arXiv:hep-ph/0703290 (full text read) — MEMS torsional
  oscillator, sphere R = 151.3 ± 0.2 µm, ω₀/2π = 713.25 Hz; observable
  P(z) = −(1/2πR)∂F/∂z; **total experimental relative error 0.19 % at
  z = 160 nm to 9.0 % at z = 750 nm** at 95 % confidence. The precision
  yardstick and the source of the recommended observable.
- **Sushkov, Kim, Dalvit & Lamoreaux**, Nat. Phys. **7**, 230 (2011) — torsion
  balance, Au, 0.7–7 µm, thermal Casimir. Out of range for this cell; listed
  because the brief named it.
- **Liu, Xu, Klimchitskaya, Mostepanenko & Mohideen**, PRB **100**, 081406(R)
  (2019) and PRA **100**, 052511 (2019) — the "Liu et al." of the brief.
  Upgraded dynamic AFM, UV + Ar-ion cleaning of chamber and test bodies to
  eliminate patch electrostatics, 6× systematic reduction from a softer
  cantilever, 250–1300 nm. Cited in §8.3 for the cleaning protocol.
- **Chan, Bao, Zou, Cirelli, Klemens, Mansfield & Pai**, PRL **101**, 030401
  (2008) — Au sphere vs **Si nanoscale trench arrays**, MEMS, 150–500 nm;
  deviations **up to 20 %** from the pairwise-additive/PFA formulism.
  Direction, stated carefully because two frozen repo statements look like
  they disagree and do not: Intravaia et al. characterise this result as
  "the patterning of periodic nanoscale trenches into a silicon substrate
  makes the Casimir force per unit area **more attractive** than the
  corresponding PFA prediction" — the same sign our g = 1.700 predicts —
  while `docs/s2-benchmark.md` Table D records "deviation is **smaller** than
  the perfect-conductor prediction". Both hold: the measured excess over PFA
  is in the enhancement direction but is *less* than an idealised PEC
  calculation would give. Table D's overall verdict ("every nanostructuring
  paper found reports a reduction … no same-material shallow-corrugation
  enhancement measurement") is about ratios to a *same-gap flat baseline*, not
  about the sign of the PFA deviation, and stands.
  **Geometry note that matters a lot here:** Table D records Chan's sample as
  **period 400 nm, depth ≈1 µm** — within a factor 1.4 in depth of the S = 8
  cell recommended in §5 (400 nm period, 718 nm deep). The recommended cell is
  therefore *literally a demonstrated etch* in silicon. See §5a.
- **Intravaia, Koev, Jung, Talin, Davids, Decca, Aksyuk, Dalvit & López**,
  Nat. Commun. **4**, 2515 (2013), arXiv:1202.6356 (full text read) — **the
  single most relevant paper.** Au lamellar gratings, w = 90–200 nm,
  p = 250–800 nm, h = 200–500 nm, 50 × 50 µm fields flanked by flat Au pads for
  calibration; Au sphere R = 151.7 ± 0.2 µm on a MEMS torsional oscillator;
  200–1000 nm; 17 gratings, 45 repetitions each; roughness 1.0 nm (sputtered) /
  1.5 nm (electroplated); fibre interferometer δD = 0.25 nm rms; vacuum
  2.6 × 10⁻⁵ Pa; vibration < 10 pm (10–1000 Hz); COMSOL FEM electrostatic
  calibration over the grating itself, numerical error < 2 × 10⁻³. **Result:
  at short separations the measured equivalent pressure exceeds the PFA
  prediction (as ours does); at large separations it falls more than 2× BELOW
  both PFA and an exact modal-scattering calculation, and this is unexplained.**
  The crossover separation is "roughly proportional to the period".
- **Chiu, Klimchitskaya, Marachevsky, Mostepanenko & Mohideen** (and the
  earlier **Chen, Mohideen, Klimchitskaya & Mostepanenko**, PRA **66**, 032113
  (2002)) — lateral Casimir force between corrugated Au surfaces; 3.2 × 10⁻¹³ N
  amplitude at 221 nm with 24 % relative error; asymmetric lateral force in the
  non-additive regime; angular dependence, PRB **89**, 235436 (2014). Cited for
  the lateral-scan channel of §6.
- **Wang, Tang, Ng & Chan**, Nat. Commun. **12**, 600 (2021) — interpenetrated
  rectangular gratings. Already adjudicated in this repo (T1-08,
  `docs/s2-xu-chan-2021.md`): the "ρ = 473 vs PFA" figure is a denominator
  artifact. Listed so it is not re-litigated.
- **Shelden et al.** (Munday group), *Nano Lett.* (2025), "Casimir Force
  Control Enabled by 3D Nanostructures" — force-gradient measurements against
  pillars, hollow cylinders and pillar arrays; ×10 suppression for a single
  pillar; both enhancement and suppression reported. Newest entry in the
  nanostructured-Casimir line; abstract-level only, primary not read.

**Field-level observation that matters for us:** every published
nanostructured-Casimir measurement of a *metal* grating (Intravaia) is in the
*reduction* direction at the separations measured, and the one *enhancement*
result is on doped **silicon** at d < period (Chan). `docs/s2-benchmark.md`
already records "no published enhancement-direction figure found". This cell
would be the first metal-grating measurement deliberately placed at
d/period ≈ 0.10, i.e. deep inside the enhancement regime.

---

## 12. Risks, ranked

**R1 — Intravaia's unexplained large-separation anomaly (severity: high;
likelihood: certain to be encountered).** For deep Au lamellar gratings against
an Au sphere — our exact system class — the measured equivalent pressure at
large separation falls **more than 2× below an exact scattering calculation**,
and the authors state plainly that the discrepancy is not understood and that
a full sphere-grating computation "remains an open problem". If our S = 8 cell
disagrees with SCUFF, the result is *ambiguous*: it could be a SCUFF error or
the same open anomaly. **Mitigations:** (i) place the primary measurement at
d/period ≈ 0.10, which is the *short*-separation regime where Intravaia found
PFA and exact theory both agree with data, and 7× shorter in d/p than their
shortest point; (ii) include the F-class large-period fields (§6) so the
anomaly is reproduced on the same die with the same probe, converting it from a
confound into a measured, subtractable apparatus/theory signature; (iii)
pre-register the anomaly as a named suspect with its own decision rule, so a
lone miss attributes to it rather than being diagnosed post hoc (the Q-33
pre-registration precedent).

**R2 — geometry metrology dominates the η budget (severity: high).** Depth and
distance-zero are degenerate and jointly set ~±7 % at S = 8 even under good
control. **Mitigations:** the C/D ladder fields measure ∂η/∂h and ∂η/∂CD in
situ; the electrostatic C(z) fit measures the as-built profile independently;
cross-section TEM on the G coupons; report g rather than η.

**R3 — fabrication (severity: high; the schedule driver).** 400 nm pitch,
147 nm ridges, 718 nm deep, α = 88.73° ± 0.55°, r = 43 nm and *not more than
~75 nm*. This is one step past Intravaia's best (300/130/480), and the fillet
cap **rules out conformal deposition onto a template** (§10.5). **Mitigation:**
mould + AuCN electroplating (their high-aspect ZEP520 route); if the fab cannot
hold α, relax the *design target* to a shallower, meshable, wider-fillet
trapezoid and pre-register SCUFF's prediction for *that* profile — the physics
under test (g > 1) does not require the champion's exact corner.

**R4 — the prediction itself is provisional (severity: high, and internal).**
The number to be tested is η_ny16 = 84.541 with G8 dev 10.42 % (FAIL) and an
**INFEASIBLE** ny32 confirm caused by a mesh pathology at α = 88.73° / r = 5.37
gap-units. The pathology is expressed in *gap units*, so it is **scale-invariant
and will reappear at S = 8**. Testing a ±10 % prediction with a ±10 %
experiment is not worth doing. **Mitigation (this is the single most important
recommendation in this report): before any hardware, re-run L1a at a nearby
profile chosen for meshability — larger fillet, α relaxed by 1–2° — verify its
own ny8→ny16→ny32 ladder, and make *that* the experimental target.** Cost is
solver time, not money, and it is on the critical path.

**R5 — the Au dielectric model (severity: medium).** `lifshitz_ref.eps_au` is a
bare Drude model (ω_p = 1.37 × 10¹⁶ rad/s, γ = 5.32 × 10¹³) with no interband
term; STATE records explicitly that "`eps_au` and `eps_sio2` have NOT been
audited" to the standard applied to Si and Ir. The relevant frequency at
s_min = 5.15 nm is ξ_c = c/2s ≈ 2.9 × 10¹⁶ rad/s ≈ 19 eV, far above Au's
interband threshold. Intravaia checked exactly this and found a
Drude-Lorentz interband model gives "a plane-grating pressure a few percent
stronger". **Mitigation:** promote Au to a KK-transformed measured-data model
(the `t1_kk_core` / `t1_au_eps_ixi` machinery already exists in the working
tree, currently untracked) before freezing any prediction. Also carries the
standing ±8 %/+9 % reflection-plane systematic, which STATE notes "does NOT
cancel in the η ratio".

**R6 — sphere-grating registration (severity: medium).** Only 5.6–7.9 grating
periods sit inside the 10 %-of-s_min footprint at S = 8. **Mitigation:** the
mandatory lateral scan-and-average of §6, plus the largest sphere the
transducer will take (R = 300 µm doubles the sampled periods and the force).

**R7 — sidewall Au opacity (severity: medium).** ≥100 nm Au required
everywhere; conformal processes deliver ~0.25× nominal on sidewalls, and 32 nm
is only ~1.5 skin depths. **Mitigation:** electroplating (solid Au throughout)
removes this risk entirely — a second, independent reason to prefer the mould
route.

**R8 — patch potentials with a period-correlated component (severity: low-
medium).** Suppressed ×21.8 relative to the flat control by the corrugation
itself; the binding case is the flat control at V₀ ≲ 3.7 mV for 1 %, which is
routine. **Mitigation:** Liu et al.'s UV + Ar-ion cleaning; V₀ mapped versus
lateral position within a period.

**R9 — snap-in on any mesa geometry (severity: low, because avoided by
design).** k_Casimir = 24.9 N/m for a 100 µm mesa at S = 8, 1.33 × 10⁵ N/m at
the design point. **Mitigation:** don't use a mesa. Sphere-plate at R = 150 µm
gives 0.031 N/m.

**R10 — thermal drift between interleaved fields (severity: low).** 1 nm of
relative drift = 4.6 % of η at S = 8. **Mitigation:** lateral interleaving on a
short cycle plus a common interferometric reference (δD = 0.25 nm demonstrated).

---

## 13. What must happen before hardware (pre-registration checklist)

1. **Fix the target profile (R4).** Choose a meshable neighbour of the champion
   and drive its full ny8 → ny16 → ny32 G8 ladder to PASS. Without this there
   is no prediction worth testing.
2. **Upgrade Au ε(iξ) (R5)** and re-run the target profile.
3. **Freeze, in a pre-registration document, before any fabrication:**
   g(d) at ≥6 separations for the S = 8 cell and for the S = 4 and F-class
   control fields; the H0/H1 bands of §3; ∂ln g/∂h, ∂ln g/∂d₀, ∂ln g/∂α from
   SCUFF (three rows) — this is the claim in §3 that g is less
   geometry-sensitive than η, and it must be *demonstrated*, not assumed;
   the named-suspect list (R1, R2) with its attribution rule.
4. **Cost the fab** against two vendors on the mould/electroplating route and
   pin the achievable α tolerance in writing before committing to a target.
5. **Confirm apparatus access.** This experiment is not buildable in-house; it
   is a collaboration with one of the three groups that own the technique
   (Decca/IUPUI; Mohideen/UC Riverside; Munday/UC Davis) or the NIST-CNST /
   Argonne-CNM chain that made Intravaia's samples.

---

## 14. Provenance

| number | source |
|---|---|
| champion params, η_ny16 = 84.54078, g8_dev = 0.10418, pass = false | `data/t1_cmaes/run-001/winner_g8.json` |
| η_pfa_profile = 271.92002, E/A = −9.4361e−5 J/m² (ny8), bounds | `data/t1_cmaes/run-001/summary.json` |
| ny32 INFEASIBLE, FIPPI pathology, panel cap | `data/t1_cmaes/run-001/winner_g8_ny32.json` |
| G8-FAIL adjudication, "provisional not certified" | `decisions/2026-07-31-t1-23-g8-fail-ruling.md` |
| hod correlation r = 0.955, bound-corner η_pfa ≈ 692–697 at f ≈ 0.775 | `docs/t1-run-001-trajectory-analysis.md` §3, §4(b) |
| run-002 does not dethrone (η = 62.2497, −18.7 %) | `docs/t1-run-002-analysis.md` §0 |
| η_max = 158.35, dispersion 0.183 × diffraction 1.700, ±8 %/+9 % reflection-plane systematic, `eps_au` unaudited | STATE.md (T1-26 / T1-27 / envelope-corollary entries) |
| 12.64 ± 0.4 / 15.24 / Q-34 ×1.31 (4.73e4 vs 3.615e4 J/m³) | STATE.md (VC T1 verdict; Q-34) |
| \|E_flat\|(5 nm) = 2.073e−4, \|E_flat\|(50 nm) = 1.233e−6 J/m² | STATE.md; `docs/s2-benchmark.md` |
| Au(100 nm)/SiO₂ ≡ bulk Au to 2e−5 | STATE.md (T1-28 n-layer TMM) |
| all geometry, PFA, EMA, tilt, electrostatic, roughness, mechanics, tolerance and force tables | `scripts/t1_poc_cell_design.py` → `data/artifacts/poc_cell/design.json` (`--check`: 7 pins PASS, ~10 s; `--json`: ~27 s) |

**Reproduce:**

```
source .venv/bin/activate
python scripts/t1_poc_cell_design.py --check
python scripts/t1_poc_cell_design.py --json data/artifacts/poc_cell/design.json
```

**Method scope.** Everything computed here is exact flat-plate Lifshitz plus
material-aware PFA. PFA is used for *sensitivities and sizing*, never as a
result: the one beyond-PFA number in this document (g = 1.700) is the frozen
SCUFF measurement divided by the PFA integral, and the report's whole purpose
is to design a test of it. No SCUFF-EM run was performed or requested. Where a
PFA number is quoted as an absolute expectation (e.g. F = 0.567 nN at S = 8),
the true value is expected to be larger by roughly the same g factor — that is
the claim, not an input.
