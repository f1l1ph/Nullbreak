---
tags: [theorist, t2, demand, qi, ford-roman, p1, f3]
type: analysis
status: complete
date: 2026-09-10
task: P1 Test 2 — demand-side vs Ford–Roman QI ceiling
scripts: scripts/t2_p1_test2_demand_ceiling.py
artifacts: data/artifacts/p1/demand_ceiling_test2.json
---

# P1 Test 2 — demand-side triples vs the Ford–Roman QI ceiling

**One-line verdict.** The pre-registered verdict **fires**, on both of its
disjuncts, for **every** metric family with data on disk: each sits
**70.4–75.8 orders above its own Ford–Roman ceiling at its own τ** (bar: ≥30)
and **32.0–34.3 orders above the N8 supply floor** (bar: ≥15). No family beats
either threshold; the nearest miss is 40.4 orders of margin on the ceiling
test and 17.0 orders on the supply test. **No supply-side lever exists in the
data we have, and the dynamic path is closed on this evidence.**

**The one thing that moved.** Two rows of the frozen Q-18 demand ledger carried
`[est]` energy densities inferred from a transferred |T00|/|NEC| ratio. Both
have **measured `t00_min` on disk** and were never estimated-because-absent —
they were estimated because the wrong file was consulted. Replacing them moves
the polytrope row **+2.706 orders** and the const-density D3 row **+2.184
orders**, both **upward in demand, i.e. worse**. The verdict is unaffected in
direction and strengthened in magnitude. The estimator's failure has a clean
mechanism (§3.2) and it is a reusable lesson, not a one-off.

F1–F4 clean. No solver ran; every number is read from, or pinned bit-exactly
against, an on-disk artifact. The QI ceiling is used only as an upper **bound**
on what a quantum field could supply — never as a source (F1) — and gate G6
asserts the direction of every comparison, because a family found *below* its
ceiling would be a bug (F3), never a discovery.

---

## 0. Verify-briefs — four corrections to the dispatch

Per the standing practice of checking relayed briefs against the frozen record
before executing them:

**0.1 — "12.64 orders" is not a demand-vs-supply ratio, and the brief's item
(3) conflates two different quantities.** The dispatch asks for "the ratio of
demand vs the N8 supply floor (12.64 orders …)". Verified against the P1
N8-stack report, `docs/qi-analysis.md` and STATE:

* **12.6356 orders = log₁₀(700·c² / u\*)** with u\* = 1.4559003 × 10⁷ J/m³.
  This is how far the **certified supply floor sits below the 700 kg/m³ ship
  target** — a property of the supply side alone. It contains no demand
  quantity at all. (Gate G3 reproduces it to 4 decimals; the companion
  buildable number is 15.2407, gate G3b.)
* **The demand-vs-supply ratio** is S1-B's ledger convention
  **Γ_ρ = log₁₀(ρ_demand / u\*)**, and for the on-disk families it is
  **32.00–34.32 orders**, not 12.64.

The number 12.64 is *correct as stated in the record* and is reproduced here;
it simply is not the quantity item (3) asks for. Both are reported below so the
two can never again be read as the same thing. **Flagged as instructed.**

**0.2 — this test has been run before, and the brief does not say so.** P1 Test
2 was executed as **Q-18** on 2026-08-27 (`scripts/t2_demand_vs_ceiling.py`,
artifact `data/t2_demand/demand_vs_ceiling.json`, report §2 of
`2026-08-27-t2-demand-side.md`). This report is therefore an **independent
re-verification with a correction**, not a first execution. Gate G2 reproduces
every row of the committed ledger from that ledger's own constants to
**dev 0.00 × 10⁰ orders**, so the arithmetic of record is confirmed before
anything is changed.

**0.3 — the demand triples are not in `docs/qi-analysis.md` §3–4.** The brief
points there for "existing T2 demand triples". §3–4 of that document contains
**two** families (lentz_smoothed champion, gen_alcubierre) and the compliance-
wall inversion. The **six-family** triple table lives in Q-18's report §2 and
its JSON artifact. What §3–4 *does* provide, and what is used here verbatim, is
the τ-span protocol {τ₀/3, τ₀, 3τ₀} (§2.2) and the compliance-wall inversion
Δ_c = (A(vc)⁴/|T₀₀|)^{1/4} (§4.1). **The constant A is taken from §1.2, not
§3–4** — see §1.1 below.

**0.4 — there is no positive-energy-soliton row, because there is no such
family on disk.** Stated explicitly as instructed. Every T2 configuration
logged in `data/t2_search/` has ρ_min < 0 and violates NEC/WEC; that includes
the Lentz-derived families (the repo's R3 result reproduces Helmerich et al.
2024 *contra* Lentz's positive-energy claim). A "demand triple" for a genuinely
zero-violation soliton would have ρ_req = 0 and is therefore **not
representable in this table at all** — the ratio to any supply floor is
undefined, not large. **No number is fabricated for that row.** The open
question it represents (S1-A/S1-B/S1-C3) is untouched by this report.

---

## 1. Method

### 1.1 The QI machinery (taken, not re-derived)

From `docs/qi-analysis.md` **§1.1–§1.2** — the Ford–Roman (1995) Lorentzian-
sampled quantum inequality for a massless minimally-coupled scalar in 4-D
Minkowski, in the SI form of §1.2:

$$
|\rho_{\rm QI}(\tau)| \;=\; \frac{A}{\tau^{4}},
\qquad
A \;\equiv\; \frac{3\hbar}{32\pi^{2}c^{3}}
\;=\; 3.717796\times10^{-62}\ \mathrm{J\,s^{4}\,m^{-3}} .
$$

**Section cited for A: `docs/qi-analysis.md` §1.2** (its printed value
3.7178 × 10⁻⁶²; gate G1 reproduces it to rel. dev 1.0 × 10⁻⁶ from CODATA-2018
ħ and the exact c, and gate G1b recovers the dimensionless coefficient
3/(32π²) = 9.4988609665 × 10⁻³ to 10⁻¹²). No new coefficient is introduced. The
Q-18 script's A = 3.7176 × 10⁻⁶² differs in the 5th digit only because it used
a rounded ħ; the difference is 1 × 10⁻⁶ orders and is carried nowhere.

**Sampling time.** τ₀ = Δ/(v·c) with v = 0.1 for every on-disk run — the
Pfenning–Ford choice, `qi-analysis.md` §2.1. The relativistic correction is
γ = 1.005 at v = 0.1 and is neglected (§2.2). The bound is reported over
**{τ₀/3, τ₀, 3τ₀}** exactly as §2.2 pre-registers, so the verdict cannot be an
artifact of the τ choice: the ratio scales as τ⁴, so the span is ±1.9 orders.

### 1.2 The demand triple

Per the brief: (ρ_req, τ, Δ) where ρ_req is the **peak Eulerian |T₀₀|** the
metric demands, Δ is the family's wall/gradient thickness, τ = Δ/(v c). Using
the *peak* rather than the Lorentzian-sampled density is conservative in the
correct direction by < 0.3 orders (`qi-analysis.md` §3 preamble) — immaterial
against 70.

### 1.3 The two supply reference numbers

* **u\* = 1.4559003 × 10⁷ J/m³** — N8 certified floor (s = 0.7 nm,
  t\* = 0.520 nm, record path: SRM + worst-variant tunneling). Confirmed
  identical in the P1 N8-stack report (`2026-08-29-p1-t_mu_nu-n8-stack.md`,
  per-cell ρ = −1.4559 × 10⁷ = −u\*) and in STATE.
* **u_b = 3.6144 × 10⁴ J/m³** — N8 buildable (5/5 nm).

Γ_ρ = log₁₀(ρ_req/u\*) is the S1-B ledger convention, reproduced here.

### 1.4 Gate battery

`python scripts/t2_p1_test2_demand_ceiling.py --check` — **13 gates, all
PASS, ~2 s**: G1/G1b the QI constant; G2 bit-exact reproduction of the frozen
Q-18 ledger from its own constants (dev 0.00 × 10⁰); G3/G3b the 12.6356 /
15.2407 supply-target distances; **G4 five on-disk `t00_min` pins, max abs dev
0.00 × 10⁰ J/m³**; G5 the two corrected rows, asserting the correction is
**upward in demand**; G6a–G6e the F3 direction gates plus the robustness floor;
G7 exact τ⁻⁴ scaling; G8 the self-consistent PF wall bound Δ_max(v = 0.1) =
1.579 × 10⁻³⁶ m reproducing `qi-analysis.md` §4.2.

---

## 2. Provenance — which families have on-disk data

| family | ρ_req source (on disk) | Δ source | grid | ρ_req measured? |
|---|---|---|---|---|
| lentz_smoothed champion | `data/t2_search/td_s3_candidate.json` → `champ_static.t00_min` | Gaussian smoothing width smoothS = 0.424 m | Ns = 25 | **yes** |
| gen_alcubierre best | **no JSON** — `docs/qi-analysis.md` §1.4 authorized container eval (Ns = 25, Nt = 1 static) | tanh full width 4/σ, σ = 0.953 m⁻¹ | Ns = 25 | logged-in-doc only |
| gen_alcubierre util-opt | `data/t2_search/qi_winners_eval.json` → `gen_alcubierre_utilopt.33.t00_min` | **[est]** family-class 4/σ | Ns = 33 | **yes** |
| warp_shell_tov best | `qi_winners_eval.json` → `warp_shell_tov.33.t00_min` | Rthick = 5.386 m (util30-seed4) | Ns = 33 | **yes** |
| warp_shell_poly eos-floor | `data/t2_search/poly_gamma_rsf/tiebreak_ns33.json` Γ = 1.7, rsf = 0.88 → `t00_min` | Rthick = 5.0 m (R1 = 6 m) | Ns = 33 | **yes (NEW)** |
| warp_shell const-density D3 | `data/t2_search/compactness_sweep.json` rsf = 0.88 → `t00_min` | Rthick = 5.0 m (R1 = 6 m) | Ns = 21 | **yes (NEW)** |
| **positive-energy soliton** | **none — no such configuration exists on disk** (§0.4) | — | — | **n/a** |

Two families with on-disk runs are **excluded from the main table for lack of a
ρ currency**: `family-natario-util-seed1` (40 ok evals, best NEC_min
−7.392 × 10⁴¹ J/m³) and `family-modified_time-util-seed1` (40 ok evals, best
NEC_min −5.044 × 10⁴¹) log `nec_min` but **not** `t00_min`. Rather than
manufacture a T₀₀ for them by transfer — the exact move this report is
correcting — they are reported as NEC-only and left out. For orientation only:
against the P1-T1 NEC-currency supply |ρ+p_z| = 1.2097 × 10⁸ J/m³ (flat Ir pair
at 0.7 nm) those two sit at **33.79** and **33.62** orders, i.e. inside the
band of the families that are tabulated.

**Caveat on the one non-JSON row.** `gen_alcubierre best`'s ρ_req = 2.2010 ×
10³⁹ J/m³ exists only as a number in `docs/qi-analysis.md` §1.4 (one authorized
container eval; its `evals.jsonl` logged only `nec_min`). It is carried because
it is the number of record and because §1.4 sanity-checks it against the
closed-form wall density, but it is the **one row in this table that cannot be
re-derived from a file**. Flagged rather than dropped; dropping it changes no
verdict — the file-backed `gen_alcubierre util-opt` row is the same
configuration class and lands 0.05 orders away (Γ_ρ 32.23 vs 32.18).

---

## 3. The correction — two `[est]` rows had measured data all along

### 3.1 What Q-18 did, and what is on disk

Q-18 §2 states: *"[est] rows: the polytrope/const-D3 runs logged only NEC_min;
their T00 is estimated with the TOV family's measured T00/NEC ratio (0.01644)."*

**That premise is false for both rows.** Both artifacts log `t00_min`
explicitly, in the same records as `nec_min`:

| row | Q-18 `[est]` ρ | on-disk `t00_min` | file | shift |
|---|---|---|---|---|
| warp_shell_poly eos-floor | 6.03 × 10³⁸ | **3.0619 × 10⁴¹** | `poly_gamma_rsf/tiebreak_ns33.json` (Γ = 1.7, rsf = 0.88) | **+2.706 orders** |
| warp_shell const-density D3 | 1.02 × 10³⁹ | **1.5580 × 10⁴¹** | `compactness_sweep.json` (rsf = 0.88) | **+2.184 orders** |

Both corrections are **upward in demand** (gate G5 asserts the sign). Nothing
in the record gets better; the two rows that looked easiest were the two that
had been estimated with a bad transfer, and they are in fact the **hardest**
families in the table.

Cross-checks that this is the right identification, not a mislabelled row:
`compactness_sweep.json` is confirmed as the D3 constant-density TOV shell map
(R1 = 6 m, Rthick = 5 m, Ns = 21, v = 0.1) by `diary/2026-07-11-compactness-map.md`
and `docs/adr-003-synthesis.md` §D3, and its rsf = 0.88 `nec_min` = −6.3209 ×
10⁴⁰ reproduces the −6.321 × 10⁴⁰ printed in `docs/poly-gamma-rsf-sweep.md`'s
const-D3 column. (Q-18 quoted −6.2 × 10⁴⁰ for that row, which is the
*extrapolated saturation floor* of the sweep, not the rsf = 0.88 datum — a
0.008-order difference, noted for completeness.)

### 3.2 Why the estimator failed — and the transferable rule

The estimator assumed |T₀₀|/|NEC_min| ≈ 0.01644 is a family constant. Measured
on disk it is **not a constant at all; it tracks compactness**, and over the D3
sweep it moves by a factor of 42:

| rsf | 0.10 | 0.20 | 0.35 | 0.50 | 0.65 | 0.80 | **0.88** |
|---|---|---|---|---|---|---|---|
| \|T₀₀\|/\|NEC\| | 0.058 | 0.142 | 0.332 | 0.638 | 1.127 | 1.885 | **2.465** |

Across every on-disk configuration the ratio spans **0.0135 (gen_alcubierre
qi-winner, Ns = 33) → 6.01 (polytrope Γ = 1.7 rsf = 0.88, Ns = 33)** — a factor
of **444**. The transfer was made *from* a low-compactness TOV optimum (ratio
0.0165) *to* two shells sitting essentially at the Buchdahl wall (ratio 2.47),
and log₁₀(2.465/0.01654) = 2.17 accounts for the const-D3 shift almost exactly.

The mechanism is the one already in the record: |NEC_min| is
**momentum-dominated** (T⁰ⁱ ∝ v while T⁰⁰ ∝ v²; ratio ≈ 37 at v = 0.1,
`qi-analysis.md` §1.4, independently reproduced as 33.95 by P1 Test 1's own
Einstein-tensor code). That ratio is a property of the *shift vector profile*,
so it is not portable between a diffuse shell and a near-Buchdahl one, where
compression drives |T₀₀| up while the NEC floor saturates.

**Rule, in the house style:** *a quantity used as a transfer constant must be
shown constant on the axis it is transferred along.* Same species as P1's
"a caveat written down but not propagated into the headline is still a bug" and
P2's "a documented trap that still catches the next person is a missing guard."
The guard here is gate G4: every `measured` flag is a bit-exact pin to a file,
so an `[est]` row cannot be introduced without the pin failing.

---

## 4. The table

A = 3.717796 × 10⁻⁶² J s⁴ m⁻³ (`qi-analysis.md` §1.2) · v = 0.1 c ·
u\* = 1.4559003 × 10⁷ J/m³ · **N8 floor sits 12.6356 orders below the
700 kg/m³ ship target — a supply-side number, not a ratio in this table (§0.1).**

### 4.1 Demand triple, ceiling, and the two ratios

| family | **ρ_req (J/m³)** | **Δ (m)** | **τ₀ (s)** | \|ρ_QI(τ₀)\| (J/m³) | orders above ceiling τ₀/3 · **τ₀** · 3τ₀ | **Γ_ρ vs u\*** | Γ_ρ vs u_b |
|---|---|---|---|---|---|---|---|
| lentz_smoothed champion | 2.2105 × 10⁴⁰ | 0.424 | 1.414 × 10⁻⁸ | 9.292 × 10⁻³¹ | 68.5 · **70.4** · 72.3 | **33.18** | 35.79 |
| gen_alcubierre best | 2.2010 × 10³⁹ | 4.197 | 1.400 × 10⁻⁷ | 9.679 × 10⁻³⁵ | 71.4 · **73.4** · 75.3 | **32.18** | 34.78 |
| gen_alcubierre util-opt | 2.4451 × 10³⁹ | 4.197 | 1.400 × 10⁻⁷ | 9.679 × 10⁻³⁵ | 71.5 · **73.4** · 75.3 | **32.23** | 34.83 |
| warp_shell_tov best | 1.4628 × 10³⁹ | 5.386 | 1.797 × 10⁻⁷ | 3.569 × 10⁻³⁵ | 71.7 · **73.6** · 75.5 | **32.00** | 34.61 |
| warp_shell_poly eos-floor *(corrected)* | 3.0619 × 10⁴¹ | 5.000 | 1.668 × 10⁻⁷ | 4.805 × 10⁻³⁵ | 73.9 · **75.8** · 77.7 | **34.32** | 36.93 |
| warp_shell const-density D3 *(corrected)* | 1.5580 × 10⁴¹ | 5.000 | 1.668 × 10⁻⁷ | 4.805 × 10⁻³⁵ | 73.6 · **75.5** · 77.4 | **34.03** | 36.63 |

Range over all six families: **70.4–75.8 orders above the ceiling at their own
τ₀** (68.5–77.7 over the whole defensible τ span), **32.00–34.32 orders above
the certified supply floor**, **34.61–36.93 above the buildable point**.

### 4.2 Compliance-wall inversion (`qi-analysis.md` §4.1)

Holding each family's density fixed, the wall thickness at which the QI would
permit it:

| family | Δ_c (m) | actual Δ / Δ_c |
|---|---|---|
| lentz_smoothed champion | 1.080 × 10⁻¹⁸ | 3.93 × 10¹⁷ |
| gen_alcubierre best | 1.922 × 10⁻¹⁸ | 2.18 × 10¹⁸ |
| gen_alcubierre util-opt | 1.872 × 10⁻¹⁸ | 2.24 × 10¹⁸ |
| warp_shell_tov best | 2.129 × 10⁻¹⁸ | 2.53 × 10¹⁸ |
| warp_shell_poly eos-floor | 5.596 × 10⁻¹⁹ | 8.93 × 10¹⁸ |
| warp_shell const-density D3 | 6.626 × 10⁻¹⁹ | 7.55 × 10¹⁸ |

Every family's wall is **17–19 orders too thick**. The self-consistent bound
(§4.2 of qi-analysis, where the density is *not* held fixed) is harsher still
and family-independent: **Δ_max(v = 0.1) = 1.579 × 10⁻³⁶ m ≈ 0.098 ℓ_P** (gate
G8).

### 4.3 Robustness floor — the least-demanding thing on disk

To make sure the verdict is not an artifact of which optimum each family is
represented by, all **119** logged `t00_min` values under `data/t2_search/`
were scanned. The five smallest (deduplicated; ranks 1–4 are the same four
evals mirrored in `qi_winners_eval.json` and
`boundary/poly_mshell_ext/nec_boundary_vs_bulk.json`):

| rank | \|T₀₀,min\| (J/m³) | **Γ_ρ vs u\*** | source |
|---|---|---|---|
| 1 | 3.6560 × 10³⁸ | **31.40** | `qi_winners_eval.json` → `gen_alcubierre/25` |
| 2 | 4.1108 × 10³⁸ | 31.45 | `qi_winners_eval.json` → `gen_alcubierre/33` |
| 3 | 1.3687 × 10³⁹ | 31.97 | `qi_winners_eval.json` → `warp_shell_tov/25` |
| 4 | 1.4628 × 10³⁹ | 32.00 | `qi_winners_eval.json` → `warp_shell_tov/33` |
| 5 | 2.1993 × 10³⁹ | 32.18 | `qi_winners_eval.json` → `gen_alcubierre_utilopt/25` |

**The single least-demanding negative-energy configuration anywhere in the repo
sits 31.40 orders above the certified supply floor** — 16.40 orders above the
pre-registered 15-order bar. (Ranks 1–2 come from the **D2 qi-objective** run
whose *conclusions* were withdrawn in 2026-07-11 because the "~4 orders" gain
was a Δ-proxy grid artifact at sub-dx walls. The logged T₀₀ values themselves
are used here only as a *lower bound on demand*, which is the conservative
direction; their Δ is not trustworthy, so no ceiling ratio is quoted for them.)

### 4.4 Sensitivity of the corrected rows

The polytrope row is the one with the largest resolution drift, so both
resolutions are given: Ns = 21 gives |T₀₀| = 8.9323 × 10⁴⁰ (**Γ_ρ = 33.79**),
Ns = 33 gives 3.0619 × 10⁴¹ (**Γ_ρ = 34.32**). Per the repo's standing
convention (absolute magnitudes drift upward with Ns; quote paired ratios, not
floor values) the headline uses the resolution-vetted Ns = 33 tiebreak; the
Ns = 21 alternative changes the verdict by 0.5 orders against a 19-order
margin. **Even the discarded Q-18 `[est]` value (Γ_ρ = 31.62) clears the bar.**

---

## 5. The pre-registered verdict

### 5.1 Stated verbatim, as instructed

> **if every family sits ≥30 orders above its QI ceiling at its own τ OR ≥15
> orders above the N8 floor, then no lever exists on the supply side and the
> dynamic path is closed.**

### 5.2 Evaluation

| family | orders above ceiling at own τ₀ | ≥30? | Γ_ρ vs N8 floor | ≥15? |
|---|---|---|---|---|
| lentz_smoothed champion | 70.4 | **YES** (+40.4) | 33.18 | **YES** (+18.2) |
| gen_alcubierre best | 73.4 | **YES** (+43.4) | 32.18 | **YES** (+17.2) |
| gen_alcubierre util-opt | 73.4 | **YES** (+43.4) | 32.23 | **YES** (+17.2) |
| warp_shell_tov best | 73.6 | **YES** (+43.6) | 32.00 | **YES** (+17.0) |
| warp_shell_poly eos-floor | 75.8 | **YES** (+45.8) | 34.32 | **YES** (+19.3) |
| warp_shell const-density D3 | 75.5 | **YES** (+45.5) | 34.03 | **YES** (+19.0) |
| *robustness floor (best on disk)* | — (Δ untrustworthy) | — | 31.40 | **YES** (+16.4) |

**VERDICT: FIRES.** The condition is an OR, and **both disjuncts are satisfied
by every family independently**. The verdict's conclusion therefore stands as
written: **on the evidence on disk, no lever exists on the supply side, and the
dynamic path is closed.**

**No family beats the threshold.** To beat it a family would have to be
simultaneously < 30 orders above its ceiling **and** < 15 orders above the
supply floor. The nearest approach is warp_shell_tov at +17.0 orders of margin
on the easier test — and the two rows that *appeared* nearest in the frozen
ledger (poly at 31.6, D3 at 31.8) moved **away** from the bar once their
measured densities were used. There is nothing here to flag as a finding in the
hypothesis's favour, and nothing was explained away: the only correction made
in this report is one that makes the numbers worse.

### 5.3 What the verdict does and does not license

Three honest limits on how far this conclusion travels — the pre-registered
statement is worth reading narrowly:

1. **The threshold is a low bar and passing it is not surprising.** 30 orders on
   an OR against measured margins of 40–46 is not a close call; this test was
   never going to be decided at the margin. Its value is that it was written
   down in advance and that the corrections found while evaluating it went the
   *unfavourable* way. If it had come out at 28 orders, that would have been
   the story.
2. **"The dynamic path is closed" is closed *on this evidence*, which is the
   static-supply ledger.** This report compares a *demand* density to a *static
   T = 0 Casimir supply*. The one genuinely dynamic supply channel — dynamical
   Casimir / squeezed-vacuum production — is not evaluated here, and the frozen
   record already prices it as a loser by other arguments (Q-18's coherence and
   driven-redistribution reports). The formally correct statement is: **no
   configuration in the demand ledger comes within tens of orders of any supply
   number this project has certified.**
3. **It says nothing about the zero-violation branch.** A soliton that needs
   ρ_req = 0 is not made harder by any number in this table, because every
   number here is a ratio whose numerator is a *negative* energy demand. That
   branch (S1-A / S1-B / S1-C3) is where the remaining T2 uncertainty lives and
   is untouched — see §0.4.

---

## 6. Known limits and caveats

**L1 — the Pfenning–Ford heuristic is load-bearing and it is heuristic.**
T₀₀ here is a *classical Einstein-tensor source* computed on a grid, not a
quantum expectation value ⟨T̂₀₀⟩, which is what the QI actually bounds.
Identifying the two is the standard PF device (`qi-analysis.md` §1.3) and it is
flagged, not hidden. Inherited verbatim from Q-18 and P1-T1 (caveat C3).

**L2 — Δ is a gradient scale good to a factor ~2**, and it enters the ceiling
as Δ⁴. The reported τ span {τ₀/3, τ₀, 3τ₀} covers ±1.9 orders and therefore
already absorbs a factor-3 ambiguity in Δ. For `gen_alcubierre util-opt` the Δ
is an explicit `[est]` family-class value; for the TOV/poly/D3 shells Δ = Rthick,
which Q-18 notes is generous (using dx instead subtracts ~3 orders of
violation — still ≥ 68).

**L3 — grid resolution.** Rows are quoted at the resolution of their source
artifact (Ns = 21, 25 or 33). Absolute magnitudes in this repo drift upward
with Ns (+11–18 % typical, ×3.4 for the poly row between Ns = 21 and 33) and
the standing convention is to quote paired ratios rather than floor values.
Against a 19-order margin this is immaterial; it is stated because the drift is
systematically in the *demand-increasing* direction, so the tabulated numbers
are, if anything, still optimistic.

**L4 — the "supply floor meets the ceiling at cτ ≈ 3 × the gap" number is a
structural diagnostic, not a saturation claim.** Gate G6c reports
τ_eq = (A/u\*)^{1/4} = 7.1087 × 10⁻¹⁸ s, i.e. cτ_eq = 2.131 nm = 3.04 × the
0.7 nm gap — reproducing Q-18's structural constant. This is **not** a statement
that the static Casimir floor saturates a Ford–Roman bound: the FR inequality
constrains worldline-sampled densities in the *Minkowski* vacuum, whereas a
static Casimir configuration has a different ground state and is governed by
difference inequalities (Ford–Roman 1995; Fewster). Quoting the coincidence as
a near-violation would be exactly the F3 error this project guards against.

**L5 — one row is not file-backed** (`gen_alcubierre best`, §2). It is retained
as the number of record with the gap flagged.

**L6 — Natário and modified_time are excluded** for lack of a logged T₀₀ (§2).
Their NEC-currency positions are inside the tabulated band, but no T₀₀ was
manufactured for them.

**L7 — no frozen number was edited.** Central 12.6356 / buildable 15.2407
untouched; `data/t2_demand/demand_vs_ceiling.json` and both committed
`data/artifacts/p1/tmunu_*.json` verified byte-unchanged by `git status`; the
new artifact is written to a fresh path and the script hard-refuses to write
any of the four known artifact filenames from this pathway (the Q-39 argparse
trap, now guarded structurally).

---

## 7. Reproduce

```
source /home/filip/nullbreak/.venv/bin/activate
python scripts/t2_p1_test2_demand_ceiling.py --check        # 13 gates, ~2 s
python scripts/t2_p1_test2_demand_ceiling.py --all --json   # tables + artifact
```

Artifact: `data/artifacts/p1/demand_ceiling_test2.json`.
Script: `scripts/t2_p1_test2_demand_ceiling.py`.

---

## 8. F1–F4 audit

* **F1 (vacuum energy extraction)** — nothing extracted. u\* is a static T = 0
  bound energy density quoted as such; the QI ceiling is an upper bound on what
  a field could supply, never a source.
* **F2 (reactionless thrust)** — no thrust claim. The momentum discussion (§3.2)
  is a *negative*: T⁰ⁱ is why the transferred ratio failed.
* **F3 (QI-violating results are bugs)** — exercised as gates G6a/G6b/G6d/G6e:
  every family is asserted *above* its ceiling and *above* the supply floor, and
  the run would fail if any were not. The one number that looks like a
  saturation (L4) is diagnosed rather than quoted. Both corrections found in
  this report move demand **up**; no number moved in the favourable direction.
* **F4 (portal-by-year)** — no timeline stated or implied.

---

## References

* **L. H. Ford & T. A. Roman**, Phys. Rev. D **51**, 4277 (1995), gr-qc/9410043
  — the Lorentzian-sampled QI, coefficient 3/(32π²).
* **M. J. Pfenning & L. H. Ford**, Class. Quantum Grav. **14**, 1743 (1997),
  gr-qc/9702026 — QI applied to Alcubierre; τ ≤ Δ/v_s; Planck-thin wall.
* **C. J. Fewster & S. P. Eveson**, Phys. Rev. D **58**, 084010 (1998) —
  arbitrary smooth sampling functions (the O(1) prefactor is not load-bearing).
* **M. Alcubierre**, Class. Quantum Grav. **11**, L73 (1994).
* **E. Lentz**, CQG **38**, 075015 (2021); **A. Bobrick & G. Martire**, CQG
  **38**, 105009 (2021) — the positive-energy soliton claims; **Helmerich et
  al.** (Warp Factory, CQG 2024) and this repo's R3 find both violate NEC/WEC.
* Internal: `docs/qi-analysis.md` §1.2 (A), §2.2 (τ span), §4.1–4.2
  (compliance wall); Q-18 `2026-08-27-t2-demand-side.md` §2 and
  `data/t2_demand/demand_vs_ceiling.json`; P1 Test 1
  `2026-08-29-p1-test1-tmuv.md`; P1 N8-stack `2026-08-29-p1-t_mu_nu-n8-stack.md`
  (u\* and the 12.636 orders); N8 `2026-08-06-floor-volumetric.md`;
  `docs/poly-gamma-rsf-sweep.md`, `docs/adr-003-synthesis.md` §D3 and
  `diary/2026-07-11-compactness-map.md` (the D3 const-density identification).

---

*Prepared under the F1–F4 firewall. CPU-only, no Docker, no solver run. Every
number traces to `scripts/t2_p1_test2_demand_ceiling.py` (13 gates PASS) and
the artifact `data/artifacts/p1/demand_ceiling_test2.json`.*
