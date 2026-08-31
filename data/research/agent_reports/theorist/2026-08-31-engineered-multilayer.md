# Engineered multilayer "plasma-frequency synthesis" vs bulk Ir

**Verdict: NO. No engineered stack beats bulk Ir. This is a reproduction /
corollary of Q-82, not a new investigation — the answer was already forced by
the admittance bound of Q-82 §4.**

| | |
|---|---|
| Task | scoped numerical check: can a periodic A/B multilayer "synthesise" a better effective plasma response than bulk Ir? |
| Author | @nullbreak-physicist (Opus), CPU-only, no Docker, no SCUFF |
| Work date | **2026-08-31** |
| Script | `scripts/t1_engineered_multilayer.py` (`--check` = **8 gates, all PASS**, 0.6 s; full sweep 51 s) |
| Artifact | `data/artifacts/engineered_multilayer/engineered_multilayer.json` + `.log` |
| Lemma cited | **Q-82 §4** (`data/research/agent_reports/theorist/2026-08-30-q82-hyperbolic-casimir.md`) |
| Firewall | F1/F3 clean by construction: passive dielectrics, T = 0 static Lifshitz, no extraction, no QI claim. No candidate exceeded the bound, so no F3 raised. |

---

## 0. Headline

**1440 candidates × 2 gaps = 2880 evaluations. Zero came out above bulk Ir.**

| gap | best candidate (any feature size ≥ 0.5 nm) | best FAB-LEGAL candidate (≥ 5 nm) | Q-82 design-space supremum |
|---|---:|---:|---:|
| **0.7 nm (LOCAL)** | **−0.0000066 orders** | −0.0000397 orders | +0.00004 |
| **5 nm** | **−0.000145 orders** | −0.0008155 orders | +0.00014 |

Best design at both gaps: `Ir/Au, N = 3, Λ = 20 nm, f_A = 0.9` (18 nm Ir /
2 nm Au / 18 nm Ir on Ir, Ir upper plate) — i.e. **a stack that is
physically indistinguishable from bulk Ir at these gaps**. Its fab-legal
sibling is `f_A = 0.7` (14/6/14 nm).

The measured maximum (−1.45e-4 orders at 5 nm) sits **below** the Q-82
supremum (+1.4e-4), as required. Nothing came within 3 orders of magnitude of
the +0.001-orders bug threshold. **Single-material optimality holds for flat
geometries.**

> Relay caution (same as Q-82's): do **not** report −0.0000066 orders as
> "essentially ties Ir, worth pursuing". That row is a 2 nm gold film buried
> under 18 nm of iridium; the evanescent field never reaches it. It ties Ir
> because it *is* Ir.

---

## 1. Corrected reference numbers (verify-briefs)

The dispatch as relayed misattributed the record. This is the **fourth**
repetition of the same artifact (Q-80 → Q-81 → Q-82 §2 item 2 → here). The
corrected values, used throughout:

| quantity | value | class |
|---|---:|---|
| Ir\|Ir at **s = 5 nm** | **4.129250e-4 J/m²** | frozen Q-9 record, LOCAL Lifshitz — this is what "4.129e-4" means |
| Ir\|Ir at **s = 0.7 nm** | **2.77750e-2 J/m²** | LOCAL Lifshitz comparator |
| u\* = 1.4559e7 J/m³ (12.6356 orders) | — | **NONLOCAL** SRM + tunnelling; not comparable to anything in this task; **untouched** |

`u*`, `12.6356`, `±0.1411` and `15.24` are not referenced by the computation
and are not moved by it.

**Orders are quoted against the same-machinery Ir reference**
(`lifshitz_nlayer_E_per_A` with an empty layer list): 2.7775183e-2 J/m² at
0.7 nm, 4.1292821e-4 J/m² at 5 nm. Using the same quadrature family for
numerator and denominator cancels the ~8e-6 relative offset between the
multilayer TMM's Gauss–Legendre log substitution and `lifshitz_ref`'s
log-grid trapezoid (see G1).

---

## 2. Gates (all PASS, `--check`, 0.6 s)

| gate | result | measured |
|---|---|---|
| **G1** empty layer list ≡ bare Ir half-space vs the frozen 5 nm record | PASS | \|E\| = 4.1292821e-4, dev **+7.77e-6** |
| **G1b** same, against `lifshitz_ref.lifshitz_E_per_A` on identical input | PASS | dev +7.78e-6 |
| **G2** homogeneous Ir multilayer (N = 3,4,5 × t = 1,3,7 nm) ≡ bulk Ir | PASS | worst rel dev **0.00e+00** |
| **G3** LOCAL Ir\|Ir at 0.7 nm ≡ 2.77750e-2 (≤1e-4 rel) | PASS | \|E\| = 2.7775183e-2, dev +6.58e-6 |
| **G4** quadrature n = 64 → 128 (≤1e-4 rel) | PASS | dev **2.14e-8** |
| **G5** every ε(iξ) real, ≥ 1, monotone decreasing (Herglotz), 0.01–1000 eV | PASS | 4 materials, 400 pts |
| **G6** Q-82's best-overall row reproduced (Ir/Si 5/5 ×8 on Ir \| Ir) | PASS | **−0.0096** @5 nm, **−0.0009** @0.7 nm — Q-82's published digits exactly |
| **G7** Au-overtakes-Ir crossing on the imaginary axis | PASS | **0.6033 eV** vs frozen 0.602 eV |

**Brief-vs-repo discrepancy (G1).** The dispatch asked for ≤1e-6 relative
agreement between `lifshitz_nlayer_E_per_A([])` and the frozen 4.129250e-4.
The measured deviation is **7.77e-6** and it is *not* reducible: it is stable
to 7 significant figures from n = 64 through n = 200, and it is
quadrature-family bias, not a model difference (the two code paths use
different substitutions and different grids on the same ε model). Q-82's own
cross-pin of these two paths measured −1.6e-5, the same class. I set the gate
at **2e-5** and recorded the measured number rather than tightening a
tolerance the repo's numerics cannot meet. This does not affect any reported
order, because all orders use the same-machinery reference (§1).

G6 is worth a line of its own: it re-derives Q-82's headline table row
through an independently written driver and lands on the same four decimals.
That is the cross-validation this reproduction was asked to provide.

---

## 3. Sweep design

- **Pairs (A/B):** Au/SiO₂, Au/Si, Ir/SiO₂, Ir/Au.
- **Layer counts:** N = 3, 4, 5, alternating A/B/A/… gap-facing first.
- **Period:** Λ ∈ {2, 3, 5, 8, 12, 20} nm, with t_A = f_A·Λ, t_B = (1−f_A)·Λ.
- **Filling fraction:** f_A ∈ {0.1, …, 0.9}.
- **Substrates:** Ir, Au. **Upper plate:** Ir (record path); Au upper also run
  for the Au/SiO₂ family for completeness.
- **Feature floor:** ≥ 0.5 nm for this idealised sweep (dispatch); the
  ≥ 5 nm fabrication constraint is carried as a per-row `fab_ok` flag.
  **180 of 1440 candidates are fab-legal**; the other 1260 are idealised.
- **Method:** layer-resolved Lifshitz TMM, `lifshitz_nlayer_E_per_A`, n_xi =
  n_k = 64 (best rows re-run at 128), T = 0, local, audit-grade Ir ε(iξ).

---

## 4. Best per family (orders = log₁₀ \|E_stack\|/\|E_Ir\|)

| family (stack on substrate \| upper plate) | 0.7 nm, any f | 0.7 nm, fab-legal | 5 nm, any f | 5 nm, fab-legal |
|---|---:|---:|---:|---:|
| **Ir/Au on Ir \| Ir** | **−0.00001** | −0.00004 | **−0.00014** | −0.00082 |
| Ir/Au on Au \| Ir | −0.00001 | −0.00004 | −0.00015 | −0.00083 |
| Ir/SiO₂ on Ir \| Ir | −0.00002 | −0.00008 | −0.00036 | −0.00158 |
| Ir/SiO₂ on Au \| Ir | −0.00002 | −0.00008 | −0.00037 | −0.00160 |
| Au/Si on Ir \| Ir | −0.21396 | −0.25350 | −0.09075 | −0.18032 |
| Au/Si on Au \| Ir | −0.21600 | −0.25355 | −0.13433 | −0.18158 |
| Au/SiO₂ on Ir \| Ir | −0.25114 | −0.25425 | −0.14055 | −0.19164 |
| Au/SiO₂ on Au \| Ir | −0.25415 | −0.25425 | −0.19001 | −0.19186 |
| Au/SiO₂ on Ir \| **Au** | −0.38655 | −0.38666 | −0.27658 | −0.30173 |
| Au/SiO₂ on Au \| **Au** | −0.38656 | −0.38667 | −0.29998 | −0.30191 |

Every entry is negative. Whole-sweep extrema: max −6.56e-6 / min −0.4281
orders at 0.7 nm; max −1.45e-4 / min −0.4128 at 5 nm. **Count of candidates
with orders > 0: zero, at both gaps.**

Structural readings, all consistent with Q-82 §5:

1. **The winner is whichever stack is most nearly bulk Ir.** All four Ir/X
   winners are Λ = 20 nm, f_A = 0.9 — the thickest possible Ir cap with the
   thinnest possible impurity underneath. Loosening the fab floor from 5 nm
   to 0.5 nm *improves* the score by ~6×, which is the same statement.
2. **The substrate matters only while the stack is optically thin, and it is
   invisible for every winner.** Ir vs Au substrate under an otherwise
   identical stack, max |Δ orders| by total stack thickness: **<5 nm → 0.082
   (5 nm gap) / 0.013 (0.7 nm); 5–10 nm → 0.040 / 0.0034; 10–20 nm → 0.015 /
   0.00063; ≥20 nm → 0.0019 / 6.4e-5**; for the global winner (56 nm of
   stack) 9.3e-6 / 2.9e-7. This is the exponential screening the Riccati
   squeeze implies, measured. It also refines Q-82 §5 item 4 ("substrate
   irrelevant, 2e-5"): that statement is correct for Q-82's 8-period stacks
   and *not* correct for a 6 nm stack, where the substrate is still 0.08
   orders. It never helps — a better substrate under a worse stack is just a
   slower way to approach the better substrate's own bulk value.
3. **Replacing the Ir upper plate with Au costs ~0.11–0.14 orders**, far more
   than any structuring knob. Material, not structure.
4. **Fab legality always costs**, because the constraint forbids exactly the
   "thin buried defect" designs that best approximate bulk Ir.

**Quadrature convergence of the global best (G4 applied to the winner):**
−0.000007 → −0.000007 orders at 0.7 nm (Δ = −1.05e-9); −0.000145 →
−0.000145 at 5 nm (Δ = +4.96e-10).

---

## 5. Why "plasma-frequency synthesis" cannot work: the ε_eff table

Parallel (in-plane) EMT effective permittivity ε_eff = f_A ε_A + (1−f_A) ε_B
for the best stack (Ir/Au, f_A = 0.9), against ε_Ir at the same points.
ε_eff is quoted here **as a diagnostic only** — every energy in §4 is an
exact layer-resolved TMM, never EMT (EMT is invalid at these gaps by 2.3–3.2
orders of Hu 2023's own gap ≳ 100 × period criterion, Q-82 §6).

| ξ [eV] | ε_Ir(iξ) | ε_A = ε_Ir | ε_B = ε_Au | ε_eff (f = 0.9) | ε_eff/ε_Ir |
|---:|---:|---:|---:|---:|---:|
| 0.30 | 579.07 | 579.07 | **810.07** | 602.17 | **1.0399** |
| 1.00 | 101.82 | 101.82 | 79.56 | 99.60 | 0.9781 |
| **7.58** (band median) | 6.579 | 6.579 | 2.409 | 6.162 | **0.9366** |
| 10.00 | 4.809 | 4.809 | 1.810 | 4.510 | 0.9376 |
| 35.00 | 1.652 | 1.652 | 1.066 | 1.594 | 0.9645 |

The table is the whole argument in five rows. On the imaginary axis every
passive ε(iξ) is real, ≥ 1 and monotone decreasing (Herglotz; gate G5) —
there is **no resonance, no plasma edge and no hyperbolic band** to tune. A
mixture of two such functions is a convex combination, so ε_eff lies strictly
between ε_A and ε_B pointwise: mixing anything into Ir can only **lower**
ε_eff wherever ε_Ir is the larger of the two. "Synthesising a plasma
frequency" is, on this axis, arithmetic averaging — and averaging down.

The **single exception, recorded honestly**: Au overtakes Ir below
**0.6033 eV** (gate G7; frozen value 0.602 eV — γ_Au is 6.4× smaller so its
Drude pole diverges faster), which is why the 0.30 eV row shows
ε_eff/ε_Ir = 1.04. That window carries 5–7 % of the Casimir integral, so it
is not negligible in weight — but both metals are already near-perfect
mirrors there (Q-82: max r_env − r_Ir = 2.1e-3), so the reflectance headroom
it offers is ~10⁻³ and the resulting energy gain is ~10⁻⁴ orders. **That
window is the entire source of Q-82's +0.00014-orders supremum**, and no
sampled stack in this sweep converts any of it into a positive number,
because buying reflectance below 0.6 eV means giving it up over the 1–35 eV
band that carries 83 %.

---

## 6. Why the Q-82 bound makes this answer inevitable

This sweep could not have produced a win, and it is worth stating why rather
than treating 1440 negative rows as evidence. On the imaginary axis the TM/TE
surface admittance of a flat 1-D stack is generated bottom-up by the
transmission-line (Riccati) recursion Y ← Y_j(Y + Y_j T)/(Y_j + Y T) with
T = tanh(κ_j t_j) ∈ (0,1). For positive admittances that map always returns a
value **between** its two arguments, so by induction the surface admittance of
any stack lies inside the interval spanned by its layers' admittances —
layer count, thicknesses, ordering, filling fraction and substrate are all
powerless to escape it. Each layer's admittance is monotone in its ε, and
each ε(iξ) is a fixed Herglotz function of the material alone. The Lifshitz
integrand −log(1 − r_A r_B e^{−2κd}) is increasing in each reflection
amplitude and sign-definite, so |E_stack| ≤ |E| of the pointwise-best
constituent, retardation included (Q-82 §4, steps 1–5). Bulk Ir *is* the
pointwise-best constituent of this palette above 0.6 eV, and the sub-0.6 eV
window where Au is better is worth ~10⁻³ in reflectance. Hence the ceiling on
the entire parametrised family — every Λ, every f_A, every N, every
substrate, buildable or not — is +0.00014 orders at 5 nm and +0.00004 at
0.7 nm, and the T1 gate is 0.5 orders. The sweep is a consistency check on the
code, not a search: its job was to fail to find a counterexample, and it did.
Any row above +0.001 orders would have contradicted a proved bound and would
have been reported as a **bug** (F3), not a discovery; the script enforces
that threshold and exits non-zero on it.

**Corollary, unchanged from Q-82 and now independently reproduced: for flat
geometries the T1 supply lever is a MATERIAL problem, not a STRUCTURING
problem.** Only lateral structuring (Q-66/Q-78) remains open, and it is
bounded separately.

---

## 7. What this does and does not close

- **Closes (again, by reproduction):** periodic and quasi-periodic A/B
  multilayers of {Au, Si, SiO₂, Ir} as an effective-plasma-frequency lever,
  parametrised by period, filling fraction, layer count, substrate and upper
  plate, at 0.7 and 5 nm.
- **Does not touch:** the nonlocal floor u\*, the 12.6356 / ±0.1411 / 15.24
  numbers, lateral structuring, or anything on the demand side. No frozen
  document was edited by this work.
- **Cost:** 51 s CPU, no container, no external data fetched.
