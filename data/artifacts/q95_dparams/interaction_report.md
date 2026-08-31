---
tags: [t1, p2, d-parameter, lifshitz, tmm]
type: artifact-report
task: Q-95
date: 2026-08-31
status: complete
---

# Q-95 — Does the substrate change the reflection-plane offset?

**Per-interface Feibelman d-parameter boundary condition inside the Lifshitz
Airy/TMM recursion. CPU-only, no Docker, no solver. Physicist (Opus).**

Script `scripts/t1_q95_substrate_dparam.py` (`--check` 9/9 PASS, 2.7 s;
`--run --json` ~6 min). Numbers: `data/artifacts/q95_dparams/interaction.json`.

---

## 0. VERDICT

**SUBSTRATE-INDEPENDENCE HOLDS. P2's single-pair d-model is VALID. Both
falsifiers PASS by 3–190×.**

| falsifier | gate | measured (physical buried models) | measured (strict worst case) | verdict |
|---|---|---|---|---|
| **F-A** `\|δ_eff(sub=Au) − δ_eff(sub=Ir)\|` | ≤ 0.05 nm | **8.59e-3 nm** (any film); **1.25e-3 nm** for the Ir-faced record path | 1.78e-2 nm | **PASS** |
| **F-B** order impact of the d-parameter interaction on the 0.7 nm LOCAL floor | ≤ 0.1 orders | **1.44e-2 orders** (any film); **1.9e-3 orders** for the Ir-faced record path | 2.45e-2 orders | **PASS** |

Consequence for P2: **no layer-specific d-parameters are needed.** The
reflection-plane band stays a per-surface rigid-shift object as P2 assumed;
the ±0.1411-order ε-source band is untouched and is not widened by this work.
`12.6356 / ±0.1411 / 15.24 / u* UNTOUCHED; F1–F4 clean, no F3.`

STATE.md's standing gap — *"a genuinely per-interface d-parameter Fresnel BC
inside the Airy recursion was NOT implemented and is the obvious next
tightening"* — is now **closed**, and it closed in P2's favour.

---

## 1. What was actually implemented

The repo already had the mesoscopic (Feibelman) Fresnel BC for a
**vacuum|metal** interface (`t1_feibelman_ir.local_shift`, from Gonçalves
et al., *Nat. Commun.* **11**, 366 (2020) Eq. (1)). Q-95 needed it at a
**buried** interface, so Eq. (1) was generalised to two arbitrary media
(ε₁ above, ε₂ below) and expanded to first order in d. The result is again a
pure displacement of that interface's reflection plane:

```
r / r₀ = exp( 2 K₁ δ )
δ(ξ,k) = [ ε₂ k² d⊥ + ε₁ K₂² d∥ ] / [ k² (ε₁ + ε₂) + ε₁ ε₂ (ξ/c)² ]      (*)
K_j = sqrt(k² + ε_j (ξ/c)²)
```

* ε₁ = 1 reproduces `local_shift` **term by term** (gate G7, 0.00e+00).
* d⊥ = d∥ ⟹ δ ≡ d exactly, for **any** (ε₁, ε₂) — i.e. equal d's are a rigid
  geometric displacement of that interface (gate G3, 1.7e-16).
* d∥ = 0 for a charge-neutral surface (Feibelman) ⟹ δ_TE = 0 exactly: **the
  whole effect lives in TM.**

Because equal d's *are* a geometric displacement, the consistent way to insert
(*) into the Airy recursion (unitarity-safe, and exactly reducing to the
repo's flat-pair result) is **scheme A**: displace every interface j by its own
(ξ,k)-dependent δ_j (positive = toward the gap) and let the thicknesses follow:

```
s_eff   = s   − δ_up − δ_0
t_j^eff = t_j + δ_{j−1} − δ_j
```

Local Fresnel coefficients are unchanged; the propagation exponents carry the
shifts. For a bare half-space pair this is algebraically identical to
`t1_feibelman_ir.E_flat_dpar` (gate G2, 1.3e-16), and its energy-matched
equivalent rigid shift reproduces P2's δ_eq(M4) to **9 significant figures**
(gate G2b: +0.003384998 nm vs the frozen +0.003384998 nm).

### d⊥ curves — repo-native, no fabricated literature values

Both materials go through the **same** inversion the repo already uses
(Q-39 pin R3, `t1_q39_dparam_palette.dperp_srm_ir`): d⊥(iξ) is extracted from
the repo's own nonlocal specular-reflection-model (SRM + hydrodynamic Drude)
r_TM by inverting r/r₀ = exp(2k δ_TM) in the non-retarded window. This is the
**M4_srm_tabeps** family. Ir: audit-grade ω_p/γ/ε_b. Au: repo Drude
ω_p = 1.37e16, γ = 5.32e13, ε_b = 1, β = √(3/5) v_F.
**No published d-parameters were used — none exist for any 5d metal (Q-80
refusal stands).**

| ξ (eV) | d⊥,Ir (Å) | d⊥,Au (Å) |
|---|---|---|
| 1.00 | −0.06653 | −0.78667 |
| 5.00 | −0.04497 | −0.69755 |
| **7.58** (band median) | **−0.03825** | **−0.61238** |
| 10.00 | −0.03285 | −0.53615 |
| 20.00 | −0.02032 | −0.32819 |
| 35.00 | −0.01238 | −0.19846 |

Ir reproduces the frozen Q-39 curve (−0.0665 Å at 1 eV → −0.0124 Å at 35 eV).

### The buried interface is SCANNED, not asserted

Nothing in the literature or this repo fixes d⊥ at a buried metal|metal
interface. Five models are carried and the spread is reported as a **bound**:

| tag | buried d⊥ | reading |
|---|---|---|
| `B0` | 0 | no density discontinuity |
| `Bfilm` | the film material's free-surface curve | "d is a bulk property" |
| `Bdiff` | d_film − d_substrate | matched-jellium; → 0 for Ir\|Ir |
| `Bbound±` | ±0.08423 nm flat | Q-39's material-independent bound, strict worst case |

`B0/Bfilm/Bdiff` are labelled "physical"; `Bbound±` is a deliberate
over-charge (it is 2.2× the largest free-surface δ_eff in the whole table).

---

## 2. The (a)/(b) split — read this before quoting any number

Two different things change when the substrate under a 0.52 nm Ir film goes
Ir → Au. They must not be added together or confused.

### (a) The LOCAL substrate effect — d = 0, already known, NOT a Q-95 result

| t (nm) | Ir\|Ir | Ir\|Au | Au\|Ir | Au\|Au |
|---|---|---|---|---|
| 0.5203 (t*) | 2.777502e-2 (+0) | 2.426334e-2 (**−0.05870**) | 1.955435e-2 (−0.15241) | 1.547189e-2 (−0.25411) |
| 2.0 | 2.777502e-2 (+0) | 2.718451e-2 (−0.00933) | 1.621855e-2 (−0.23364) | 1.547189e-2 (−0.25411) |
| 5.0 | 2.777502e-2 (+0) | 2.768870e-2 (−0.00135) | 1.559838e-2 (−0.25057) | 1.547189e-2 (−0.25411) |

J/m², upper plate bulk Ir, orders vs Ir|Ir in brackets. This is **Q-82 §5 /
Q-90 territory** and is quoted here only for the split. It reproduces the
frozen statement independently: Q-82's *"substrate irrelevant (2e-5)"* holds
for stacks ≥ 20 nm — gate G5 measures exactly **2.73e-5** at 20 nm — and
degrades to *"up to 0.082 orders at < 5 nm total"*; the measured −0.0587
orders at t* = 0.52 nm sits inside that bracket. **No new claim here.**

### (b) The non-local / d-parameter interaction proper — the Q-95 result

δ_eff, nm per surface, energy-matched single-surface equivalent rigid shift
(d applied to the lower stack only; **+ = plane recedes INTO the metal =
|E| DOWN = floor WORSE**):

| t (nm) | buried | Ir\|Ir | Ir\|Au | Au\|Ir | Au\|Au |
|---|---|---|---|---|---|
| 0.5203 | B0 | +0.003394 | +0.003676 | +0.048008 | +0.056599 |
| 0.5203 | Bfilm | +0.003394 | +0.003613 | +0.052309 | +0.056599 |
| 0.5203 | Bdiff | +0.003394 | +0.004643 | +0.052048 | +0.056599 |
| 0.5203 | Bbound+ | +0.003394 | +0.006049 | +0.038793 | +0.056599 |
| 0.5203 | Bbound− | +0.003394 | +0.001496 | +0.056315 | +0.056599 |
| 2.0 | B0 | +0.003394 | +0.003415 | +0.055657 | +0.056599 |
| 2.0 | Bdiff | +0.003394 | +0.003489 | +0.056124 | +0.056599 |
| 5.0 | B0 | +0.003394 | +0.003395 | +0.056511 | +0.056599 |
| 5.0 | Bdiff | +0.003394 | +0.003401 | +0.056556 | +0.056599 |

Full 15-row table (3 thicknesses × 5 buried models × 4 geometries) in the JSON.

**Substrate differences (gap-facing film held FIXED — this is the falsifier):**

| t (nm) | buried | Ir\|Au vs Ir\|Ir | Au\|Ir vs Au\|Au |
|---|---|---|---|
| 0.5203 | B0 | 2.83e-4 nm / 6.2e-4 ord | 8.59e-3 nm / 1.44e-2 ord |
| 0.5203 | Bdiff | **1.25e-3 nm / 1.9e-3 ord** | 4.55e-3 nm / 1.01e-2 ord |
| 0.5203 | Bbound+ | 2.66e-3 nm / 3.8e-3 ord | 1.78e-2 nm / 2.45e-2 ord |
| 2.0 | B0 | 2.14e-5 nm / 8.9e-5 ord | 9.42e-4 nm / 3.2e-3 ord |
| 5.0 | B0 | 1.66e-6 nm / 1.3e-5 ord | 8.74e-5 nm / 5.7e-4 ord |

**Thickness trend: monotone collapse, ~2 decades per 4.5 nm of film**
(Ir-faced, B0: 2.8e-4 → 2.1e-5 → 1.7e-6 nm at t = 0.52 / 2 / 5 nm). Exactly
what the exp(−2κ_film t) screening of the buried interface requires, and the
same mechanism as the local (a) effect. **A d-parameter is a surface object;
the substrate only reaches it through the film's evanescent transparency, and
that transparency is already the thing (a) measures.**

### Order impact on the 0.7 nm LOCAL floor

* P2's d-parameter correction itself (flat Ir pair, both surfaces, M4):
  2.777502e-2 → 2.723262e-2 J/m², **−0.00857 orders**. *(frozen, unchanged)*
* Q-95's per-interface refinement changes that by **≤ 0.0019 orders** when the
  substrate under the record t* = 0.52 nm Ir film is swapped Ir → Au
  (≤ 0.0038 orders under the strict Q-39-bound over-charge).
* Over the entire scan, including the Au-faced arm: **≤ 0.0245 orders.**

All ≪ the 0.1-order gate, and 6–74× under the ±0.1411 ε-source band that
already dominates. **P2 does not need layer-specific d's.**

---

## 3. MATERIAL control — the number that is NOT a substrate effect

δ_eff(Au free surface) = **+0.056599 nm** vs δ_eff(Ir free surface) =
**+0.003394 nm** — a factor **16.7**, difference **0.0532 nm**.

Taken literally, the queue's falsifier text compares Au-on-Ir with Ir-on-Ir;
that comparison gives 0.045–0.053 nm and would appear to graze the 0.05 nm
gate. **It must not be read as substrate coupling.** Au|Ir and Ir|Ir have
*different gap-facing metals*, so the difference is a material property of the
free surface, not an effect of what lies beneath. The `Au|Au` control was
added for exactly this reason, and once the film is held fixed the substrate
effect collapses to ≤ 8.6e-3 nm. See §6.

Two honest caveats on the material control itself:

1. **It is largely a model artefact of the ε-split, not an established fact.**
   Ir and Au have nearly identical Drude plasma frequencies in the repo models
   (1.36301e16 vs 1.37e16 rad/s, 0.5 % apart), so their free-electron
   densities are effectively equal. What differs is the **bound-electron
   background**: Ir carries ε_b,static = 76.0 (four interband oscillators),
   Au's repo model carries ε_b = 1. In the SRM the longitudinal term is
   screened by ε_b, so Ir's extracted |d⊥| comes out ~12× smaller. A future Au
   model with interband oscillators would shrink this gap. Do not relay
   "Ir's reflection plane is 17× stiffer than Au's" as physics.
2. Both curves are **M4 = SRM on tabulated ε**, which its own Q-39 provenance
   labels a **LOWER bound on |d⊥|** (no surface density profile). δ_eff(Au) =
   0.0566 nm nonetheless sits inside the Q-39 material-independent bound
   0.08423 nm, as it must.

---

## 4. Gates (`--check`, 9/9 PASS, 2.7 s)

| gate | assertion | measured |
|---|---|---|
| G0 | empty stack @ 0.7 nm ≡ frozen LOCAL 2.77750e-2 J/m² | rel dev **0.00e+00** |
| G1 | homogeneous Ir film on Ir ≡ bulk, all t | **0.00e+00** |
| G2 | per-interface BC on a bare pair ≡ `E_flat_dpar` | 1.32e-16 |
| G2b | its δ_eq ≡ P2 record δ_eq(M4) = +0.003385 nm | +0.003384998 vs +0.003384998 |
| G3 | d⊥ = d∥ = c at every interface ≡ geometric displacement | 1.69e-16 |
| G4 | quadrature 400 → 600 nodes/axis | 8.28e-10 |
| G5 | 20 nm Ir on Au ≡ bulk Ir (reproduces Q-82 §5's 2e-5) | 2.73e-5 local / 2.75e-5 d-param |
| G6 | β = 0 ⟹ d⊥ ≡ 0, both materials | 0.0 |
| G7 | `iface_shift(ε₁=1)` ≡ `local_shift` | 0.00e+00 |

**Validity of the gradient expansion**, measured on the worst case (Au free
surface, whose |d⊥| is the largest in the study): spectral-weight-averaged
k|d⊥| = **0.095**, i.e. 5.3× inside the repo's own K_MAX = 0.5 mask;
over-unity clamp weight fraction **exactly 0.0** (never active).

**P2 flat-pair → stack transfer, measured:** δ_eq (two-surface energy match,
P2's convention) = +0.0033850 nm vs this script's one-surface δ_eff(Ir|Ir) =
+0.0033935 nm — difference **8.5e-6 nm = 0.25 %**, inside P2 pin P10's 0.96 %
allowance.

---

## 5. Known limits

1. **First order in d.** Scheme A is exact for d⊥ = d∥ and O(d²) otherwise.
   Residual bounded by the k|d⊥| = 0.095 figure above.
2. **The buried d⊥ is bounded, not known.** No DFT/jellium calculation of a
   buried Ir|Au d-parameter exists; the five-model scan is the honest answer.
   The verdict does not depend on which is chosen — every model passes both
   gates with ≥ 2.8× margin.
3. **P10 was not re-run.** This validates flat-pair → *coated-stack* transfer.
   The flat-pair → **N8 periodic Ir/vacuum stack** transfer is still P2's
   0.96 % pin P10, untouched here.
4. **d∥ = 0 throughout** (charge neutrality). A non-neutral surface would move
   TE as well; no repo model supplies d∥ ≠ 0.
5. **T = 0.** Finite-T is bounded separately at ≤ 0.0017 orders (2026-08-31
   finite-T report) and does not interact with this at any relevant order.
6. **Closed-form Lifshitz/TMM, no SCUFF-EM.** Nothing here is a claimed
   geometric optimum, so the "re-verify optima with SCUFF-EM" rule is not
   engaged; the numbers are systematics on an existing record.
7. Au's ε model has no interband oscillators — see §3 caveat 1.

---

## 6. Brief-vs-repo discrepancies (logged, per repo convention)

1. **The queue falsifier as written compares the wrong pair.** "Au-on-Ir"
   vs "Ir-on-Ir" is a **material** comparison (different gap-facing metals),
   not a substrate comparison, and read literally it would have reported
   0.045–0.053 nm — a false FAIL of a substrate-coupling test. The `Au|Au`
   control was added so each film is compared on its own two substrates.
   Both readings are reported; the substrate reading is the verdict.
2. The dispatch quotes the record SRM shift as **+0.0031266 nm**
   (`srm_shift_nm(0.7)`) alongside δ_eq(M4) = **+0.003385 nm**. These are two
   *different objects* — an SRM energy-matched rigid shift vs a d-parameter
   energy-matched rigid shift — not a discrepancy; this work pins against the
   latter (G2b), which is the P2 object.
3. Confirmed correct in the dispatch, against the recurring repo artefact:
   the 0.7 nm **LOCAL** comparator is **2.77750e-2 J/m²** (4.129250e-4 J/m²
   is the 5 nm record). G0 reproduces it at 0.00e+00.

---

## 7. One-line consequence for the roadmap

P2 stays **CLOSED and ADVERSE at ±0.1411 orders**; Q-95 removes the last
named structural doubt about it (layer-specific d's) at a cost of ≤ 0.002
orders on the record path. **No headroom. Not a lever.** The reflection-plane
axis is now bounded from two independent directions — amplitude (Q-39's
0.08423 nm material-independent bound) and structure (this work).
