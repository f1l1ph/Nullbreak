---
tags: [theorist, t2, demand, qi, ford-roman, q77, f3]
type: analysis
status: complete
date: 2026-08-30
task: Q-77 — T2 demand triple vs Ford–Roman crossing ceiling
scripts: scripts/t2_demand_audit.py
artifacts: data/artifacts/q77/t2_demand_audit.json
---

# Q-77 — the T2 demand triple (ρ_req, Δ, τ) against the Ford–Roman crossing ceiling

**One-line verdict.** Thirteen T2 configurations now carry a full demand triple.
The nine in T00 currency sit **70.4–75.8 orders above their own Ford–Roman
ceiling** and **32.00–34.32 orders above the certified Casimir supply floor**;
the three new rows land *inside* the frozen band, so the P1 Test 2 verdict is
not an artifact of which six families were tabulated. The brief's headline ask —
*a demand-side number of record for the positive-energy-soliton branch* — is
delivered, and it is **not zero**: the least-violating configuration the S1-A
boundary hunt ever reached demands **|NEC| = 1.4312 × 10⁴⁰ J/m³ across a 6.94 m
wall for 2.32 × 10⁻⁷ s**, i.e. **32.07 orders above the NEC-currency Casimir
supply**. The one genuinely new physics statement is in §7: **the "700 kg/m³
ship target" and a metre-scale wall are mutually inconsistent inside
Alcubierre-class GR** — pinning ρ_req at 700 kg/m³ at v = 0.1 forces a wall
1.38 × 10¹⁰ m (0.092 AU) thick, and that configuration is **91.9** orders above
its QI ceiling, i.e. *worse*, not better.

F1–F4 clean. No solver ran. Every number traces to
`scripts/t2_demand_audit.py --check` (**18 gates, all PASS, ~2 s**) and the
artifact `data/artifacts/q77/t2_demand_audit.json`.

---

## 0. Verify-briefs — three corrections to the dispatch

Per standing practice, the brief was checked against the frozen record before
execution.

**0.1 — the framing "the first demand-side number of record for the
positive-energy-soliton (T2) branch" is right for one row and wrong for the
rest.** The T00-currency table is *not* first: it was executed as **Q-18**
(2026-08-27, `scripts/t2_demand_vs_ceiling.py`) and re-verified with two
corrections as **P1 Test 2** (2026-08-29,
`data/research/agent_reports/theorist/2026-09-10-p1-test2-demand-ceiling.md`).
Gate **G2 reproduces all six frozen rows to 7.9 × 10⁻⁹ orders** before anything
new is added. What *is* first is the positive-energy branch: P1 Test 2 §0.4
recorded "no positive-energy-soliton row, because there is no such family on
disk," which is true for a ρ_req = 0 soliton but leaves the branch's actual
demand number — the **bounded residual violation floor** measured by the S1-A
boundary hunt — off the ledger entirely. §4 puts it on.

**0.2 — the brief's ρ_QI is stated as a positive quantity; the repo's is
negative.** `docs/qi-analysis.md` §1.2 writes ρ_QI(τ) = −A/τ⁴ (a bound *from
below* on a negative density). The brief's ρ_QI = 3ħ/(32π²c³τ⁴) is its
magnitude. Same number, |ρ_QI| = A/τ⁴ with A = 3.717796 × 10⁻⁶² J s⁴ m⁻³;
this report uses magnitudes throughout and says so, because a sign slip here is
exactly how an F3 "compliance" bug would be manufactured.

**0.3 — τ ≈ Δ/(γv) is *not* the repo convention, and at v = 0.1 the difference
is 0.0087 orders.** `qi-analysis.md` §2.1 fixes τ₀ = Δ/(v c) (Pfenning–Ford's
own choice) and §2.2 explicitly notes the ultrarelativistic Δ/(γ v c) form is a
0.5 % correction at γ = 1.005. Both are computed here (gate G7); τ₀ is the
headline, the γ-corrected value is carried in every row of the artifact. There
is also a *geometric* reason the γ has no business being there at v = 0.1: for
Alcubierre-class metrics the lapse is unity, so an Eulerian observer's **proper**
time equals coordinate time exactly, and the crossing duration the brief asks
for is Δ/(v c) with no boost factor at all. The γ enters only through the
flat-space embedding of the wall, which is where Pfenning–Ford's
ultrarelativistic form comes from.

---

## 1. Method

### 1.1 Machinery taken, not re-derived

From `docs/qi-analysis.md`, verbatim:

| quantity | value / form | source |
|---|---|---|
| QI magnitude | \|ρ_QI(τ)\| = A/τ⁴ | §1.1–1.2 |
| A = 3ħ/(32π²c³) | **3.717796 × 10⁻⁶² J s⁴ m⁻³** (gate G1, rel dev 6.3 × 10⁻⁸ from CODATA ħ; G1b recovers 3/(32π²) = 9.4988609665 × 10⁻³ to 10⁻¹²) | §1.2 |
| crossing time | τ₀ = Δ/(v c), v = 0.1 for every on-disk run | §2.1 |
| τ span | {τ₀/3, τ₀, 3τ₀} — pre-registered, ±1.9 orders | §2.2 |
| compliance wall | Δ_c = (A(v c)⁴/ρ_req)^{1/4} | §4.1 |
| self-consistent bound | Δ_max = v√(3ħG/πc³) = **1.5794 × 10⁻³⁶ m = 0.098 ℓ_P** (gate G8) | §4.2 |

Peak |T₀₀| is used for ρ_req, not the Lorentzian-sampled value; that is
conservative by < 0.3 orders (§3 preamble of qi-analysis) and immaterial
against 70.

### 1.2 The currency rule — the methodological spine of this audit

The Ford–Roman inequality bounds ⟨T_μν u^μ u^ν⟩ along a **timelike** worldline.
Only `t00_min` is that object. `nec_min` is the **null** contraction
⟨T_μν k^μ k^ν⟩, and there is **no non-trivial null-contracted quantum energy
inequality in four dimensions** (Fewster & Roman, PRD **67**, 044003 (2003) —
the 4-D null-contracted QEI is trivial; only the 2-D case survives). So:

* **Table A (T00 currency)** — gets a QI-ceiling ratio.
* **Table B (NEC currency)** — gets a demand triple and a *supply* comparison,
  and **no QI ratio at all** (gate G5d enforces this structurally).

Nothing is converted between currencies. Gate **G9** re-measures why: over the
D3 compactness sweep alone, |T₀₀|/|NEC| moves by **×42** (0.0584 → 2.4649), and
repo-wide it spans 0.0135–6.01. This is P1 Test 2's own rule — *a quantity used
as a transfer constant must be shown constant on the axis it is transferred
along* — applied to the one place where it was still tempting.

A related subtlety, recorded because it cuts the *permissive* way and was not
used: in every on-disk run `wec_min` equals `nec_min` to the last digit, i.e.
Warp Factory's worst-case timelike observer saturates the null limit at the top
of its sampled boost range. For such an observer both the density (∝ γ²) and
the inverse sampling time (∝ γ) grow, and the QI bound loosens as γ⁴ — so a
maximally-boosted observer is *less* constraining than the Eulerian one. The
static (Eulerian) observer used here is both Pfenning–Ford's choice and the
stricter one.

### 1.3 Supply references (numbers of record)

* **u\* = 1.4559003265700039 × 10⁷ J/m³** — N8 certified floor, s = 0.7 nm,
  t\* = 0.5203 nm, per cell. Pinned bit-exact to the Q-76 artifact (gate G3c).
* **u_b = 3.6144 × 10⁴ J/m³** — N8 buildable (5/5 nm).
* **NEC-currency supply**, from Q-76 (2026-08-30): flat Ir half-space pair at
  0.7 nm, |ρ + p_z| = **1.20968998697 × 10⁸ J/m³** (gate G3d); N8 record stack
  per cell, |ρ + p_z| = **6.35112 × 10⁷ J/m³**. Both quoted; the pair number is
  used for continuity with P1 Test 2, the cell number is the like-for-like stack
  figure.
* **Ship figure** 700 kg/m³ = 6.29129 × 10¹⁹ J/m³; the floor sits 12.6356
  orders below it, buildable 15.2407 (gates G3/G3b). **Neither is a demand/supply
  ratio** — that repeated confusion is re-flagged, not re-litigated.

### 1.4 Gate battery

`python scripts/t2_demand_audit.py --check` — **18 gates, all PASS, ~2 s**:
G1/G1b the QI constant; **G2 reproduction of all six frozen P1 Test 2 rows to
7.93 × 10⁻⁹ orders**; G3/G3b/G3c/G3d the four supply anchors (two pinned
bit-exact to the Q-76 artifact); **G4 nine on-disk demand pins**; G5a–G5d the F3
direction gates plus the currency firewall; G6 exact τ⁻⁴ scaling (81.000000);
G7 the γ correction ≤ 0.0087 orders; G8 the self-consistent Planck-scale wall;
G9 the non-constancy of |T₀₀|/|NEC|; G10/G10b the S1-A floor positivity and
lever span.

---

## 2. Table A — T00 currency, the QI-comparable ledger

A = 3.717796 × 10⁻⁶² J s⁴ m⁻³ · v = 0.1 c · τ₀ = Δ/(v c) ·
u\* = 1.4559003 × 10⁷ J/m³. Gap columns are log₁₀ ratios.

| family | ρ_req (J/m³) | Δ (m) | τ₀ (s) | \|ρ_QI(τ₀)\| (J/m³) | **demand/QI gap** | **demand/N8 gap** |
|---|---|---|---|---|---|---|
| lentz_smoothed champion | 2.2105 × 10⁴⁰ | 0.424 | 1.414 × 10⁻⁸ | 9.2919 × 10⁻³¹ | **70.38** | **33.18** |
| gen_alcubierre best | 2.2010 × 10³⁹ | 4.197 | 1.400 × 10⁻⁷ | 9.6786 × 10⁻³⁵ | **73.36** | **32.18** |
| gen_alcubierre util-opt | 2.4451 × 10³⁹ | 4.197 | 1.400 × 10⁻⁷ | 9.6786 × 10⁻³⁵ | **73.40** | **32.23** |
| warp_shell_tov best | 1.4628 × 10³⁹ | 5.386 | 1.797 × 10⁻⁷ | 3.5686 × 10⁻³⁵ | **73.61** | **32.00** |
| warp_shell_poly eos-floor | 3.0619 × 10⁴¹ | 5.000 | 1.668 × 10⁻⁷ | 4.8049 × 10⁻³⁵ | **75.80** | **34.32** |
| warp_shell const-density D3 | 1.5580 × 10⁴¹ | 5.000 | 1.668 × 10⁻⁷ | 4.8049 × 10⁻³⁵ | **75.51** | **34.03** |
| **warp_shell_aniso λ = 2** *(new)* | 2.0609 × 10⁴⁰ | 5.000 | 1.668 × 10⁻⁷ | 4.8049 × 10⁻³⁵ | **74.63** | **33.15** |
| **warp_shell_poly Γ = 1.7 @ Ns = 41** *(new)* | 1.7246 × 10⁴¹ | 5.000 | 1.668 × 10⁻⁷ | 4.8049 × 10⁻³⁵ | **75.56** | **34.07** |
| **warp_shell_tov const @ Ns = 41** *(new)* | 2.1696 × 10⁴¹ | 5.000 | 1.668 × 10⁻⁷ | 4.8049 × 10⁻³⁵ | **75.65** | **34.17** |

**Range: 70.38–75.80 orders above the QI ceiling; 32.00–34.32 above the
certified supply floor.** The three new rows change neither endpoint — they land
at 33.15, 34.07, 34.17, strictly inside the frozen band. That is the point of
adding them: the frozen verdict was not an artifact of family selection.

### 2.1 Coverage — the three families the brief names that are *not* here

* **S1-B `vdb_pocket`** — implemented (`ignition/metrics/families.py:552`) but
  **never run**; the S1-B campaign is scheduled 08-28 → 09-05. There is no
  ρ_req and no τ on disk. This is the same gap Q-38 recorded in its own
  dispatch corrections; `warp_shell_tov` is the substituted family class there
  and here. **No number is invented for it.**
* **Lentz 2021 positive-energy soliton** — the repo's R3 reproduces Helmerich
  et al. (2024) and finds it violates NEC/WEC, so it does not enter as a
  positive-energy row; its optimized descendant `lentz_smoothed` is row 1 of
  Table A, in the exotic ledger where it belongs.
* **Bobrick–Martire 2021** — the `warp_shell_*` families *are* the
  BM-class subluminal shells (TOV / polytropic / constant-density /
  anisotropic), and they occupy six of the nine Table A rows. There is no
  separate "BM soliton" configuration with a zero demand on disk.

Compliance-wall inversion (§4.1 of qi-analysis) for the new rows: Δ_c =
1.099 × 10⁻¹⁸ m (aniso), 6.460 × 10⁻¹⁹ m (poly Ns41), 6.100 × 10⁻¹⁹ m (tov
Ns41) — walls **4.6 × 10¹⁸ … 8.2 × 10¹⁸** times too thick, again inside the
frozen 17–19-order band.

---

## 3. Table B — NEC currency: the positive-energy branch gets its number

**No QI ratio is quoted in this table** (§1.2). The τ and |ρ_QI(τ₀)| columns are
printed as *reference scales only*, so the reader can see the duration each
configuration would have to sustain, without a cross-currency ratio being
implied.

| family | \|NEC\|_req (J/m³) | Δ (m) | τ₀ (s) | ref. \|ρ_QI(τ₀)\| | **demand/NEC-supply gap (pair)** | (N8 cell) |
|---|---|---|---|---|---|---|
| **S1-A warp_shell_poly best floor** *(new)* | **1.4312 × 10⁴⁰** | 6.945 | 2.317 × 10⁻⁷ | 1.291 × 10⁻³⁵ | **32.07** | 32.35 |
| **S1-A warp_shell_tov best floor** *(new)* | 4.1912 × 10⁴⁰ | 5.988 | 1.997 × 10⁻⁷ | 2.336 × 10⁻³⁵ | **32.54** | 32.82 |
| natario (NEC-only) *(new)* | 7.3917 × 10⁴¹ | 4.001 | 1.335 × 10⁻⁷ | 1.171 × 10⁻³⁴ | 33.79 | 34.07 |
| modified_time (NEC-only) *(new)* | 5.0444 × 10⁴¹ | 4.416 | 1.473 × 10⁻⁷ | 7.900 × 10⁻³⁵ | 33.62 | 33.90 |

Δ sources: S1-A rows use the optimizer's own `Rthick` output
(`Rthick_p = 6.9447 m` at Γ = 2.229 seed 1; `Rthick_t = 5.988 m` at
M_shell = 2 × 10²⁷ kg seed 2); natário and modified_time use the family-class
tanh full width 4/σ with the σ of the quoted eval. Natário/modified_time are
quoted at their **most-negative** logged `nec_min`, the convention P1 Test 2
used; their *least*-violating logged evals are 3.37 × 10⁴⁰ and 3.68 × 10⁴⁰,
1.34 and 1.14 orders lower respectively — still 32.4/32.5-order-class.

### 3.1 If a T00 for the S1-A rows is wanted, it is a bracket, not a number

Held to the currency rule, the honest statement is an interval. Using the
**full repo-measured range** of |T₀₀|/|NEC| (0.0135–6.01) — a bracket, not a
transfer of a constant:

| row | implied T₀₀ range (J/m³) | implied demand/QI gap | implied demand/N8 gap |
|---|---|---|---|
| S1-A poly | 1.93 × 10³⁸ … 8.60 × 10⁴⁰ | 73.18 … 75.82 | 31.12 … 33.77 |
| S1-A tov | 5.66 × 10³⁸ … 2.52 × 10⁴¹ | 73.38 … 76.03 | 31.59 … 34.24 |

Even the most permissive end of the bracket is **+43 orders clear** of the
30-order closure bar and **+16 orders** clear of the 15-order supply bar. The
bracket is reported because its *width* is the honest content; the interval is
not a result and no point inside it is quoted as one.

---

## 4. What the positive-energy-soliton branch's number actually means

The S1-A boundary hunt (2026-08-25) asked the branch's defining question — *can
a structural lever drive the peak violation to zero at nonzero transport?* — on
the two strongest known levers, TOV shell mass and polytropic Γ. It could not.
The measured floors, now carried as demand triples:

* **warp_shell_poly / Γ**: U-shaped, minimum **1.4312 × 10⁴⁰ J/m³ at Γ ≈ 2.23**;
  the whole Γ ∈ [1.5, 6.0] ladder moves the floor by **0.316 orders** (gate G10b).
* **warp_shell_tov / M_shell**: monotone-decreasing, minimum
  **4.1912 × 10⁴⁰ J/m³ at M = 2 × 10²⁷ kg** (top of the ladder), total response
  0.28 orders, and flattening.

So the branch's demand-side number of record is **1.4312 × 10⁴⁰ J/m³ over a
6.94 m wall for 232 ns** — 40.16 orders above zero, 32.07 orders above the
NEC-currency Casimir supply. **A ρ_req = 0 soliton remains unrepresentable in
this table** (the ratio to any supply would be undefined, not small) and none
has been produced; what has been produced is the *bound*, and the bound now has
a wall thickness and a duration attached to it for the first time.

Read against the rest of the branch's record — R3 finds Lentz 2021 violates
NEC/WEC on our own pipeline, S1-C3 falsified the Fell–Heisenberg positive-energy
claim on CPU, and Q-45's literature scan opened no new window — this is the
fourth independent negative, and the first one carrying a duration.

---

## 5. Sensitivity — how much does the answer depend on τ?

|ρ_QI| ∝ τ⁻⁴, so the gap scales as τ⁴ and **a factor f in τ moves the gap by
4·log₁₀ f orders**. The pre-registered span costs ±1.91 orders:

| family | τ₀/3 | **τ₀** | 3τ₀ | Δ/(γvc) |
|---|---|---|---|---|
| lentz_smoothed champion | 68.47 | **70.38** | 72.28 | 70.37 |
| warp_shell_aniso λ = 2 | 72.72 | **74.63** | 76.54 | 74.62 |
| warp_shell_poly Γ=1.7 Ns=41 | 73.65 | **75.56** | 77.46 | 75.55 |
| warp_shell_tov const Ns=41 | 73.75 | **75.65** | 77.56 | 75.65 |

Three further probes of the τ (equivalently Δ) choice, all of which leave the
verdict intact:

1. **γ correction (the brief's τ = Δ/(γv)):** −0.0087 orders, uniformly (G7).
   Two decimal places below the τ-span uncertainty.
2. **Grid-measured Δ instead of a parameter.** `ignition/driver.py` (lines
   124–127) logs a geometry-agnostic wall proxy Δ_proxy = n_half·dx³/(4πr_min²).
   Evaluated on `qi_winners_eval.json`: gen_alcubierre 1.403 m (Ns = 25) /
   1.196 m (Ns = 33) — **resolved**, and using it instead of 4/σ = 4.197 m
   subtracts **1.90 orders**, leaving 71.5. For lentz_smoothed (0.043/0.051 m)
   and warp_shell_tov (0.253/0.356 m) the proxy is **sub-dx and therefore
   unresolved** — flagged, not used; this is the same grid artifact that voided
   the 2026-07-11 D2 "~4 orders" claim.
3. **Resolution.** The two new Ns = 41 rows are the highest-resolution T₀₀ on
   disk. Against their Ns = 21 counterparts in the same file the demand rises
   (+0.40 and +0.25 orders), confirming the standing convention that absolute
   magnitudes drift **upward** with Ns — the tabulated numbers are, if anything,
   optimistic.

To erase even the smallest gap in Table A (70.38 orders) by shortening τ alone
would need τ smaller by 10^17.6, i.e. a wall 4 × 10¹⁷ times thinner — which is
precisely the compliance-wall statement of §2, restated.

---

## 6. Caveats

**C1 — the Pfenning–Ford heuristic is load-bearing and it is heuristic.** T₀₀
here is a classical Einstein-tensor source on a grid, not ⟨T̂₀₀⟩, which is what
the QI bounds. Identifying them is the standard PF device
(`qi-analysis.md` §1.3). Inherited from Q-18 / P1 Test 2 / Q-76.

**C2 — τ definition.** τ₀ = Δ/(v c), the *static Eulerian observer's* crossing
time, which for unit-lapse Alcubierre-class metrics is also their proper time
(§0.3). Reported over {τ₀/3, τ₀, 3τ₀} plus the γ-corrected value. Wall-frame
sampling is not used, and no boosted-observer sampling is used, because both are
weaker constraints (§1.2).

**C3 — Δ is a gradient scale good to a factor ~2** and enters as Δ⁴. Covered by
the τ span; the one row whose Δ is an explicit `[est]` (gen_alcubierre util-opt)
is marked as such, and the two Δ_proxy families are flagged sub-dx.

**C4 — one row is not file-backed.** `gen_alcubierre best` exists only as a
number in `qi-analysis.md` §1.4 (one authorized container eval). Retained as the
number of record with the gap flagged; dropping it changes nothing (the
file-backed util-opt row of the same class sits 0.05 orders away).

**C5 — currency.** Table B is null-contracted and is not compared to a
timelike-worldline bound. §3.1's bracket is a bracket.

**C6 — the aniso row is Ns = 17**, the coarsest grid in the ledger, and its λ
sweep is only 5 points (λ ∈ {0, 0.5, 1, 2, 5}); |T₀₀| moves by 0.23 orders
across it, with the minimum at λ = 2 (the anisotropy lever *does* reduce the
Eulerian energy demand slightly while raising |NEC| slightly — a 0.2-order
trade, not a lever).

**C7 — nothing frozen was edited.** 12.6356 / 15.2407 / u\* / the P1 Test 2
artifact are untouched; the new artifact is written to a fresh path
(`data/artifacts/q77/`).

---

## 7. Verdict — what this says for T2 against the ~15-order ship target

**The 15-order figure is a supply-side statement about a nominal target, and no
T2 metric on disk actually asks for that target.** The project's ship figure —
700 kg/m³ = 6.291 × 10¹⁹ J/m³, with the certified Casimir floor 12.64 orders
below it and the buildable point 15.24 below — sets the *ship* framing. But
every metric family measured here demands **19.4 to 21.7 orders more than that**
(2.2 × 10⁴⁰ J/m³ ≈ 2.5 × 10²³ kg/m³ for the champion), which is why the honest
demand/supply gap is **32.00–34.32 orders**, sitting squarely in the ~30-order
"portal" band of Filip's 2026-08-19 ruling rather than the 15-order "ship" band.
And this is *structural*, not a bad choice of optimum: in Alcubierre-class GR the
wall density is fixed by the geometry, ρ ≈ (c⁴/8πG)(v²/4)/Δ², independently of
how massive the ship is — so it cannot be lowered by shrinking the payload.
Demanding ρ_req = 700 kg/m³ at v = 0.1 forces **Δ = 1.383 × 10¹⁰ m ≈ 0.092 AU**,
whose crossing time is 461 s and whose QI gap is **91.9 orders — 21 orders
worse** than the metre-scale walls, because the QI punishes duration as τ⁴. The
two ends of the T2 story therefore do not meet: thin walls are QI-forbidden by
~70 orders, thick walls are QI-forbidden by ~92, and the 700 kg/m³ figure lives
only at the thick end. **The consequence for the T2 branch is that its remaining
value is not as a route to a buildable ship but as a bound-generator**: the
positive-energy branch now has a measured floor (1.43 × 10⁴⁰ J/m³ over 6.9 m for
232 ns, §4) with a 0.3-order lever response, four independent negatives against
it, and no configuration anywhere on disk within 31 orders of any supply number
this project has certified. Nothing here shortens the ship gap; what it does is
tell you honestly which gap you are standing in front of.

---

## 8. F1–F4 audit

* **F1** — nothing extracted. u\* and the Q-76 NEC numbers are static T = 0
  bound energy densities quoted as such; the QI ceiling is an upper bound on
  what a field could supply, never a source.
* **F2** — no thrust claim. The momentum density appears only as the reason the
  NEC and T00 currencies are not interconvertible (§1.2).
* **F3** — exercised as gates G5a/G5b/G5c: every family is asserted *above* its
  ceiling (at the most-forgiving τ₀/3) and *above* the supply floor; the run
  fails if any is not. G5d structurally forbids scoring a null-contracted
  quantity against a timelike-worldline bound, which is the most likely way a
  spurious "compliance" would have entered. No margin improved in this report;
  the only movements found (Ns = 41 resolution rows) go the unfavourable way.
* **F4** — no timeline stated or implied.

---

## References

* **L. H. Ford & T. A. Roman**, Phys. Rev. D **51**, 4277 (1995), gr-qc/9410043
  — Lorentzian-sampled QI, coefficient 3/(32π²).
* **M. J. Pfenning & L. H. Ford**, Class. Quantum Grav. **14**, 1743 (1997),
  gr-qc/9702026 — QI applied to Alcubierre; τ ≤ Δ/v_s; Planck-thin wall.
* **C. J. Fewster & T. A. Roman**, "Null energy conditions in quantum field
  theory," Phys. Rev. D **67**, 044003 (2003), gr-qc/0209036 — no non-trivial
  null-contracted QEI in 4-D. *This is the citation behind the currency rule.*
* **C. J. Fewster & S. P. Eveson**, Phys. Rev. D **58**, 084010 (1998) —
  arbitrary smooth sampling functions; the O(1) prefactor is not load-bearing.
* **M. Alcubierre**, Class. Quantum Grav. **11**, L73 (1994).
* **E. Lentz**, CQG **38**, 075015 (2021); **A. Bobrick & G. Martire**, CQG
  **38**, 105009 (2021); **Helmerich et al.** (Warp Factory, CQG 2024) and this
  repo's R3, which find NEC/WEC violated.
* Internal: `docs/qi-analysis.md` §§1.2, 2.1–2.2, 4.1–4.2;
  `2026-09-10-p1-test2-demand-ceiling.md` (frozen ledger, reproduced by G2);
  `2026-08-30-q76-stress-tensor.md` (u\*, ρ + p_z supply pins);
  `2026-08-25-s1a-boundary-hunt.md` and `2026-08-26-s1a-continuation.md`
  (the S1-A floors); `ignition/driver.py` (the Δ proxy).

---

## 9. Reproduce

```
source /home/filip/nullbreak/.venv/bin/activate
python scripts/t2_demand_audit.py --check   # 18 gates, ~2 s, CPU-only
python scripts/t2_demand_audit.py --all     # both tables + artifact
```

Artifact: `data/artifacts/q77/t2_demand_audit.json`.
Script: `scripts/t2_demand_audit.py`.

*Prepared under the F1–F4 firewall. CPU-only, no Docker, no solver, no network.*
