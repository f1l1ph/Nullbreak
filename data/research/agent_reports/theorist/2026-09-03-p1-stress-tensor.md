---
tags: [theorist, t1, t2, casimir, stress-tensor, q103, f3]
type: analysis
date: 2026-09-01
status: complete
related:
  - data/research/agent_reports/theorist/2026-08-30-q76-stress-tensor.md
  - data/research/agent_reports/theorist/2026-08-29-p1-test1-tmuv.md
  - data/research/agent_reports/theorist/2026-08-29-p1-t_mu_nu-n8-stack.md
  - data/research/agent_reports/theorist/2026-08-26-lever-roadmap.md
  - scripts/t1_stress_tensor.py
  - scripts/t1_q76_stress_tensor.py
  - scripts/t1_q103_stress_tensor.py
  - data/artifacts/q103/t1_q103_stress_tensor.json
---

# Q-103 — full Casimir stress tensor, flat Ir/vacuum pair, s = 0.7 / 1 / 5 / 50 nm, frequency-resolved

**One-line verdict.** The three-component tensor is confirmed at four gaps
(37/37 gates PASS, 5.9 s): η = p_z/ρ = **2.0487 / 2.0719 / 2.2681 / 2.5891**
at 0.7 / 1 / 5 / 50 nm — the new 50 nm row climbs toward the Brown–Maclay
value 3 from below exactly as the retarded limit demands but is still
mid-crossover (E/E_PEC = 0.4353 at s = 0.36 λ_p); the frequency-resolved
decomposition shows η(ξ) is pinned at **≈ 2 (non-retarded)** across the whole
weight-carrying band at sub-nm gaps — η(7.58 eV) = 2.0215 at 0.7 nm — and only
reaches 2.71 at the brief's 141 eV, which carries **0.24 %** of the integrand.
The falsifier "p_z ≥ ρ" **does not fire** under the repo sign convention and
fires **trivially and everywhere** under the magnitude reading, where it is
Brown–Maclay textbook physics already on the record (P1 2026-08-29, Q-76):
**no halt.**

All numbers below come from
`scripts/t1_q103_stress_tensor.py` → `data/artifacts/q103/t1_q103_stress_tensor.json`
(single run, 5.9 s, 37/37 gates).

---

## 0. Verify-brief — five corrections logged before any number is used

1. **"ξ_c ≈ 141 eV (transport window)" is a known recurring brief artefact**
   (flagged in Q-80, Q-81, Q-82, Q-90, Q-100). 141 eV is nothing but the naive
   retardation crossover c/(2s) **at s = 0.7 nm** (this run: 140.95 eV, JSON
   `rows["0.7"].spectral.xi_c_c_over_2s_eV`). It is *not* where the physics
   lives. Frozen and reproduced here as gates: the Lifshitz-integrand-weighted
   **median is 7.578 eV** at 0.7 nm (frozen 7.58, dev 2.6e−4), 90 % below
   **31.22 eV** (dev 1.5e−4), 1–35 eV carries **83.00 %** (dev 3.3e−5), and
   **> 141 eV carries 0.2405 %** (frozen 0.24 %). At 5 nm the median is
   **5.429 eV** (frozen 5.43). Everything is therefore evaluated at BOTH
   141 eV and 5.43 / 7.58 eV, with the cumulative weight W(<ξ) quoted at each
   (§3).
2. **"radial pressure p_r" does not exist in this geometry.** Two parallel
   half-spaces have translational symmetry in the plane: there is no radial
   direction, only *normal* (z) and *in-plane / transverse* (∥). The brief's
   p_r **is** p_∥. Stated once; p_∥ is used throughout.
3. **P1 Test 1 is already spent.** It was executed by Q-18
   (`scripts/t1_stress_tensor.py`), published by P1 on 2026-08-29, and
   extended with error bands by Q-76 on 2026-08-30; STATE.md and the
   2026-09-05 next-lever roadmap both list P1 as SPENT. This run adds exactly
   two things: **(a)** the s = 50 nm row, and **(b)** the frequency-resolved
   anisotropy η(ξ). The 0.7 / 1 / 5 nm rows are *reproduced as gates*, not
   recomputed as if new.
4. **Filename date.** The brief requests `2026-09-03-…`; today is 2026-09-01.
   Requested path kept, frontmatter carries the true date.
5. **The falsifier is convention-dependent** and is graded under both readings
   in §4.

---

## 1. Conventions (three lines, identical to Q-18/Q-76)

* Signature (−,+,+,+), plate normal z, gap tensor
  T^μ_ν = diag(−ρ, p_∥, p_∥, p_z); **ρ < 0 = negative energy density, p < 0 =
  TENSION, p > 0 = COMPRESSION**.
* ρ = E/(A s) is the **gap-attributed** mean density (exact only for PEC — for
  dispersive mirrors part of the interaction energy sits inside the metal);
  p_z = T_zz = −dE/ds is exact and constant across the gap; p_∥ = (ρ − p_z)/2
  follows from tracelessness of the source-free EM field, T^μ_μ = 0 (gate G7,
  satisfied to 0.0 exactly by construction).
* PEC / Brown–Maclay (1969) limit in this convention: ρ = −π²ħc/(720 s⁴),
  p_z = +3ρ, p_∥ = −ρ, so ρ + p_z = 4ρ < 0 (normal NEC violated) and
  ρ + p_∥ = 0 (transverse NEC saturated). Identities used throughout:
  ρ + p_z = (1+η)ρ, ρ + p_∥ = (3−η)ρ/2.

---

## 2. The four-gap table (flat Ir/vacuum pair, local ε of record)

J/m³ ≡ Pa. ε_Ir(iξ) = `scripts/lifshitz_ref.py::eps_ir` (Drude ħω_p =
8.9715 eV + 4 oscillators, 19/19-gate audit of 2026-08-06).

| s (nm) | E/A (J/m²) | ρ (J/m³) | p_z (Pa) | p_∥ (Pa) | η = p_z/ρ | w_∥ = p_∥/ρ | ρ+p_z | ρ+p_∥ | E/E_PEC |
|---|---|---|---|---|---|---|---|---|---|
| 0.7 | −2.77750e−2 | −3.96786e7 | −8.12904e7 | +2.08059e7 | **2.0487** | −0.5244 | −1.20969e8 | −1.88727e7 | 0.0220 |
| 1.0 | −1.332282e−2 | −1.332282e7 | −2.760407e7 | +7.14063e6 | **2.0719** | −0.5360 | −4.09269e7 | −6.18219e6 | 0.0307 |
| 5.0 | −4.129250e−4 | −8.25850e4 | −1.873107e5 | +5.23628e4 | **2.2681** | −0.6340 | −2.69896e5 | −3.02222e4 | 0.1191 |
| **50.0 (new)** | −1.50943e−6 | −3.01886e1 | −7.81626e1 | +2.39870e1 | **2.5891** | −0.7946 | −1.08351e2 | −6.20165e0 | 0.4353 |
| ± (rel, quadrature) | — | 5.3e−6 … 2.0e−5 | 5.2e−6 … 1.5e−5 | 5.1e−6 … 1.2e−5 | 1.3e−7 … 4.7e−6 | 2.5e−7 … 7.7e−6 | 5.2e−6 … 1.6e−5 | 5.6e−6 … 4.9e−5 | — |

± band = max deviation over four quadrature variants (n = 200; n = 800;
extent ξ ∈ [1e10, 1e20] rad/s, k ∈ [1e3, 1e13] 1/m; n = 800 + wide extent);
the driver is `n800+wide` on every entry, and the band grows with gap
(largest at 50 nm) because the wider grid resolves the low-ξ tail that the
50 nm row weights most. JSON: `rows["*"].band`, `variants`.

Two independent routes to p_z agree: the direct Lifshitz pressure integral vs
the central difference −dE/ds (h = 0.005 s) differ by **5.1e−5 / 5.1e−5 /
5.5e−5 / 6.6e−5** at 0.7 / 1 / 5 / 50 nm (`p_z_fd_dev`) — the residual is the
O(h²) finite-difference error, not a discrepancy in the physics.

PEC reference at the same gaps: ρ_PEC = −1.80507e9 / −4.33398e8 / −6.93436e5 /
−6.93436e1 J/m³.

**The new 50 nm row.** η = 2.5891 continues the monotone climb toward 3 and
E/E_PEC rises 0.0220 → 0.0307 → 0.1191 → 0.4353: the retarded limit is being
approached, but is **not** reached. Iridium's plasma wavelength is
λ_p = 2πc/ω_p = **138.2 nm** (skin depth c/ω_p = 22.0 nm), so s = 50 nm =
**0.36 λ_p = 2.3 skin depths** — squarely inside the crossover. A row that had
left the crossover would show E/E_PEC → 1 and η → 3; at 43 % and 2.59 the
50 nm pair is still a *finite-conductivity* Casimir gap, and the leading
correction is the usual −(perturbative) expansion in c/(ω_p s).

---

## 3. Frequency-resolved anisotropy η(ξ)

Definition (JSON `rows[*].spectral`, script `spectra()`): the Lifshitz double
integral is left undone in ξ, giving densities per unit **ln ξ** such that
∫ dlnξ ρ(ξ) = ρ and ∫ dlnξ p_z(ξ) = p_z **exactly** (gate G5: deviation
≤ 4.4e−16, i.e. machine precision — same quadrature, one fewer trapezoid).
η(ξ) ≡ p_z(ξ)/ρ(ξ) = −dln|E(ξ)|/dln s at fixed ξ: the *local power law* of the
frequency-resolved energy. W(<ξ) is the cumulative weight of the **energy**
integrand (the frozen band-weight definition of record,
`t1_hyperbolic_screen.py::band_weighting`); "transport band" ≡ the
**5 %–95 % weight interval** of that same cumulative.

| s (nm) | median ξ (eV) | 5–95 % band (eV) | η(median) | η(5.43 eV) | η(7.58 eV) | η(141 eV) | W(<5.43) | W(<7.58) | W(<141) | η range in band | c/2s (eV) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.7 | 7.578 | 0.563 – 45.7 | 2.0215 | 2.0146 | 2.0215 | 2.7086 | 0.3957 | 0.5001 | 0.99760 | 2.001 – 2.182 | 140.95 |
| 1.0 | 7.377 | 0.551 – 43.0 | 2.0337 | 2.0235 | 2.0348 | 3.0652 | 0.4031 | 0.5089 | 0.99839 | 2.001 – 2.269 | 98.67 |
| 5.0 | 5.429 | 0.424 – 25.7 | 2.1472 | 2.1472 | 2.2269 | 8.3667 | 0.5001 | 0.6188 | 0.99999 | 1.991 – 2.910 | 19.73 |
| 50.0 | 1.544 | 0.139 – 5.93 | 2.3074 | 4.0570 | 5.0932 | 72.4837 | 0.9346 | 0.9796 | 1.00000 | 1.850 – 4.280 | 1.97 |

Gate G6 (frozen band weighting reproduced): median 7.578 vs 7.58 eV
(dev 2.6e−4), q90 31.225 vs 31.22 eV (1.5e−4), fraction 1–35 eV 0.83003 vs
0.830, fraction > 141 eV 0.002405 vs 0.0024 — all PASS at 1 % or better, with
no adjustment to grid or definition. Using the **pressure** integrand instead
of the energy integrand as the weight shifts the median only slightly
(W_p(<7.58 eV) = 0.4902 at 0.7 nm vs W_E = 0.5001), so the band-weight
verdict is not an artefact of weighting by energy.

**Physics.** (i) η(ξ) is a *pointwise power law*, and its low-frequency limit
is the **non-retarded** value **2**: at ξ = 0.01 eV the run gives η = 2.0000
(0.7 nm), 2.0000 (1 nm), 1.9988 (5 nm) — E(ξ) ∝ s⁻² when κ ≈ k, i.e. whenever
ξ ≪ c/2s. That is why the totals sit near 2 at sub-nm gaps: essentially the
whole weight-carrying band is below the retardation crossover
(W(<141 eV) = 0.9976 at 0.7 nm). (ii) In the opposite tail, ξ ≫ c/2s, the
gap factor e^{−2κs} with κ ≥ ξ/c makes E(ξ) ∝ s⁻¹e^{−2ξs/c}, so
**η(ξ) → 1 + 2ξs/c = 1 + ξ/ξ_c** — an *exponential*, not a power law. The run
confirms the closed form: at 50 nm, 1 + 141/1.97 = 72.6 vs measured 72.48; at
5 nm, 1 + 141/19.73 = 8.15 vs 8.37. So η(ξ) is **not** bounded by 3 pointwise;
3 is the value of the *ξ-integrated* ratio in the retarded PEC limit, and it
is approached from below because the finite-ε mirrors leak weight into the
non-retarded ξ ≪ ξ_c region where η(ξ) = 2. (iii) The 50 nm row is nearer 3
precisely because its crossover ξ_c = 1.97 eV sits *below* the band median
(1.54 eV is comparable to it, and 93 % of the weight is below 5.43 eV where
η(ξ) is already 4.06): retardation is doing real work there, whereas at 0.7 nm
ξ_c = 141 eV lies far above the band and retardation is essentially switched
off. Note the corollary for the demand side: **at 50 nm part of the transport
band already has η(ξ) > 3** (band max 4.28) even though the integrated η is
2.59 — the anisotropy is a weighted average of very different local regimes,
which is the only handle a spectral-engineering lever could ever grab.

---

## 4. Falsifier grading — "if p_z ≥ ρ anywhere in the transport band"

**Reading A — literal, in the repo sign convention.** ρ < 0 and p_z < 0 with
η = p_z/ρ > 1 at every gap ⇒ p_z = ηρ is *more negative* than ρ, i.e.
**p_z < ρ everywhere**: −8.129e7 < −3.968e7 at 0.7 nm, −78.16 < −30.19 at
50 nm. Pointwise in ξ the same holds, since η(ξ) ≥ 1.850 > 1 over the entire
5–95 % band at every gap. **The falsifier never fires.**

**Reading B — magnitude, |p_z| ≥ |ρ| ⇔ η ≥ 1.** True at **every** gap and at
**every** ξ in the transport band (min η(ξ) = 1.850, at 50 nm). It is also
true for the ideal mirror, where η = 3 exactly (Brown & Maclay 1969). So under
this reading the falsifier fires universally — including for textbook PEC
plates — which means it carries no information about the Ir pair.

**Ruling (repo practice: "Claude decides judgment calls").** *No halt.* The
statement the falsifier was reaching for — "the Casimir stress architecture is
fundamentally different from what metric design assumes" — is **already on the
frozen record and was established twice**: the 2026-08-29 P1 report showed the
Casimir gap tensor is traceless with tension in-plane replaced by
*compression* in-plane and tension along the normal, i.e. the **opposite** sign
pattern to the Alcubierre thin wall (which wants tangential tension + normal
compression), with best-orientation shape overlap capped at cos θ_max = √3/2
for **any** traceless tensor; Q-76 quantified it as η ∈ [1.93, 2.50] with
(3−η)/2 controlling the transverse NEC deficit. This run adds a fourth gap and
the spectral decomposition and finds nothing that contradicts either. It is
**confirmation, not discovery**, and P1 stays SPENT. Halting the task on a
convention-dependent inequality that is satisfied by the textbook PEC vacuum
would be a false alarm.

The one genuinely new structural fact for the demand side: the anisotropy is
*not* a material constant but a **weighted average over ξ** of a local
exponent that runs from 2 (ξ ≪ c/2s) to 1 + ξ/ξ_c (ξ ≫ c/2s). Moving η toward
the traceless shape optimum η* = 5/3 of record therefore requires shifting
band weight *below* the crossover — the opposite direction from every
high-frequency ("141 eV") intervention the recent briefs have proposed. That
is a note for the lever roadmap, not a lever: η is already 2.05 at 0.7 nm and
the traceless shape ceiling √3/2 is unmoved by any η.

---

## 5. F1–F4 check

* **F1 (vacuum energy extraction)** — none. Every number is a static T = 0
  *equilibrium* stress tensor; no cycle, no work extracted.
* **F2 (reactionless thrust)** — none. p_z is the ordinary Casimir attraction
  between two plates; momentum is conserved between the two mirrors.
* **F3 (QI-violating result)** — no QI claim is made here. ρ + p_z < 0 and
  ρ + p_∥ < 0 are Brown–Maclay textbook NEC violations of a static Casimir
  gap, bounded by the quantum *interest*/QEI machinery treated in Q-76 §5 and
  `docs/qi-analysis.md`; nothing in this run touches those bounds.
* **F4 (portal-by-year marketing)** — none.
* **Frozen invariants: UNTOUCHED.** 12.6356 orders, ±0.1411, 15.24 — this run
  neither recomputes nor perturbs them; the N8 stack was not evaluated at all.

---

## 6. Reproduce

```
source .venv/bin/activate
python scripts/t1_q103_stress_tensor.py \
    --json data/artifacts/q103/t1_q103_stress_tensor.json
```

Runtime **5.9 s** (script-reported; 7.0 s wall including interpreter start),
single core, no Docker. Gate summary — **37/37 PASS**:

| gate | what | worst dev |
|---|---|---|
| G1 (×2) | PEC ρ at 50 and 5 nm, ε = 1e8 vs −π²ħc/720s⁴ | 1.9e−3 (tol 5e−3) |
| G2 (×2) | PEC p_z at 50 and 5 nm vs −π²ħc/240s⁴ | 1.9e−3 (tol 5e−3) |
| G3a/b (×6) | Q-76 frozen E/A and ρ at 0.7 / 1 / 5 nm | 1.5e−6 (tol 1e−5) |
| G3c/d (×6) | Q-76 frozen p_z and η at 0.7 / 1 / 5 nm | 1.9e−5 (tol 5e−5) |
| G4 (×4) | direct pressure integral vs −dE/ds | 6.6e−5 (tol 5e−4) |
| G5 (×8) | spectral ∫dlnξ vs direct totals (ρ and p_z) | 4.4e−16 (tol 1e−4) |
| G6 (×5) | frozen band weighting: median 0.7/5 nm, q90, >141 eV, 1–35 eV | 2.7e−4 |
| G7 (×4) | tracelessness −ρ + 2p_∥ + p_z = 0 | 0.0 |

---

## 7. References

* E. M. Lifshitz, *Sov. Phys. JETP* **2**, 73 (1956) — the dispersive-mirror
  force between half-spaces.
* I. E. Dzyaloshinskii, E. M. Lifshitz & L. P. Pitaevskii, *Adv. Phys.* **10**,
  165 (1961) — general theory of van der Waals forces; the imaginary-frequency
  formulation used here.
* L. S. Brown & G. J. Maclay, *Phys. Rev.* **184**, 1272 (1969) — the ideal
  parallel-plate vacuum stress tensor (traceless, uniaxial); source of the
  η = 3 reference limit.
* Repo: `scripts/lifshitz_ref.py` (ε_Ir of record), `scripts/t1_stress_tensor.py`
  (Q-18, first p_z/p_∥), `scripts/t1_q76_stress_tensor.py` (Q-76, error bands
  and the sign convention of record), `scripts/t1_q103_stress_tensor.py` (this
  run), `data/artifacts/q103/t1_q103_stress_tensor.json`,
  `data/research/agent_reports/theorist/2026-08-29-p1-test1-tmuv.md`,
  `…/2026-08-29-p1-t_mu_nu-n8-stack.md`, `…/2026-08-30-q76-stress-tensor.md`,
  `…/2026-08-26-lever-roadmap.md` §9 P1 and §1.
