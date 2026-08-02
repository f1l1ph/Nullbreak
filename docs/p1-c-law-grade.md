# P1 c-law prediction grade — T1-15 vs run-001 deep evals

**Date:** 2026-07-24
**Source:** `data/t1_cmaes/run-001/evals.jsonl` (snapshot at 94 lines, 61 unique successful evals)
**Frozen P1 prediction (T1-15):** c-law → η≈150 [129,174] at trapezoid ceiling (η_pfa=697), ~2.5× champion at time

---

## 1. Deep evals extracted (η_pfa > 50)

11 unique successful evals with η_pfa_profile > 50, sorted by η_pfa:

| n | η | η_pfa | η/η_pfa | hod | f | α° | r_nm |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 22 | 26.06 | 53.80 | 0.4843 | 1.6441 | 0.5280 | 84.33 | 7.5770 |
| 32 | 28.47 | 61.32 | 0.4643 | 1.6273 | 0.5063 | 87.90 | 5.8537 |
| 12 | 28.11 | 74.73 | 0.3761 | 1.7338 | 0.2932 | 87.82 | 5.0918 |
| 23 | 32.05 | 76.54 | 0.4187 | 1.7112 | 0.3490 | 88.80 | 6.7189 |
| 36 | 39.35 | 100.64 | 0.3910 | 1.7314 | 0.3922 | 87.73 | 6.6420 |
| 0 | 36.72 | 105.82 | 0.3470 | 1.7686 | 0.3899 | 84.05 | 5.0747 |
| 29 | 39.18 | 108.44 | 0.3613 | 1.7594 | 0.4430 | 83.12 | 5.4204 |
| 9 | 41.56 | 117.39 | 0.3540 | 1.7683 | 0.3573 | 86.77 | 6.2506 |
| 34 | 46.28 | 150.93 | 0.3067 | 1.7827 | 0.4026 | 84.99 | 5.3255 |
| 31 | 60.03 | 195.85 | 0.3065 | 1.7796 | 0.3673 | 88.81 | 5.3706 |
| **39** | **69.34** | **274.90** | **0.2522** | 1.7996 | 0.3654 | 89.30 | 5.0153 |

---

## 2. c-law scaling analysis

### Power-law fit (η = a · η_pfa^b)

Using log-log regression on the 11 deep eval points:

- **a = 2.103, b = 0.624**
- η/η_pfa ratio decays as η_pfa^(-0.376) — η grows slower than η_pfa

### Extrapolations from fit

| η_pfa | η (fit) | η/η_pfa |
|------:|--------:|--------:|
| 200 | 56.0 | 0.280 |
| 274.9 | 69.3 | 0.252 |
| 300 | 74.0 | 0.247 |
| 400 | 88.5 | 0.221 |
| 500 | 101.7 | 0.203 |
| 600 | 114.0 | 0.190 |
| **697** | **125.2** | **0.180** |
| 800 | 136.4 | 0.171 |
| 1000 | 156.8 | 0.157 |

---

## 3. Grade

### Verdict: **C+ — Optimistic; off by ~17% at the point estimate, but plausible mechanism**

| Metric | Value |
|--------|-------|
| **Predicted η at η_pfa=697** | 150 [129,174] |
| **Best-fit extrapolation** | **125.2** |
| **Absolute error (point estimate)** | **−24.8 (−16.5%)** |
| **Inside CI [129,174]?** | **No** — 125.2 < 129 (just below lower bound) |
| **Max observed η** | 69.34 (at η_pfa=274.9) |

### What the data shows

1. **η grows sub-linearly with η_pfa** (exponent b≈0.62). The η/η_pfa ratio drops from ~0.48 at η_pfa=54 to ~0.25 at η_pfa=275, following η_pfa^(-0.38). This decay is the key mechanism the c-law prediction underestimated.

2. **The c-law prediction used a ~×7 PFA multiplier** (697/≈100) but assumed near-linear η scaling — the data shows the ratio decays, so ×7 in η_pfa only gives ~×4.8 in η (125/26 ≈ 4.8).

3. **The champion at T1-15's writing** was probably η≈60 (n=31, η=60.03 at η_pfa=195.85). The predicted ~2.5× lift to 150 would require η_pfa≈697, but 697/196 ≈ 3.55× in η_pfa for only 2.5× in η — which the observed b=0.62 exponent actually reproduces *reasonably well* (3.55^0.62 ≈ 2.2×, giving η≈132). The prediction was slightly more optimistic than the power law suggests.

4. **The champion has since improved** to η=69.34 (n=39, η_pfa=274.9). The ratio at this high-η_pfa endpoint (0.252) is the best real anchor for extrapolation — applying it to η_pfa=697 gives η≈175.8, which is *above* the prediction. This is because n=39 has an anomalously high η_pfa for its η (unusually efficient geometry?). However, using the power-law fit (which smooths across all 11 points) gives 125.2.

### Revision

**Updated prediction:** c-law → η≈125 [110, 145] at η_pfa=697 (trapezoid ceiling).

The lower bound (110) assumes continued ratio decay (g→0.16 at η_pfa=697, i.e. the worst-case extrapolation). The upper bound (145) assumes the highest observed ratio (0.252 from n=39) holds, which is optimistic. The point estimate (125) comes from the best-fit power law.

### Confidence

**Moderate.** Only 11 deep evals, and the highest-η_pfa point (274.9) is still 2.5× short of the target 697. The fit is dominated by 4 high-end points (η_pfa > 100). More evals at η_pfa > 200 would sharpen the exponent.

---

## 4. Raw data (deep evals, JSON lines)

```json
{"n": 22, "eta": 26.058, "eta_pfa": 53.80, "hod": 1.6441, "f": 0.5280, "alpha": 84.33, "r_nm": 7.577}
{"n": 32, "eta": 28.470, "eta_pfa": 61.32, "hod": 1.6273, "f": 0.5063, "alpha": 87.90, "r_nm": 5.854}
{"n": 12, "eta": 28.108, "eta_pfa": 74.73, "hod": 1.7338, "f": 0.2932, "alpha": 87.82, "r_nm": 5.092}
{"n": 23, "eta": 32.048, "eta_pfa": 76.54, "hod": 1.7112, "f": 0.3490, "alpha": 88.80, "r_nm": 6.719}
{"n": 36, "eta": 39.353, "eta_pfa": 100.64, "hod": 1.7314, "f": 0.3922, "alpha": 87.73, "r_nm": 6.642}
{"n": 0,  "eta": 36.715, "eta_pfa": 105.82, "hod": 1.7686, "f": 0.3899, "alpha": 84.05, "r_nm": 5.075}
{"n": 29, "eta": 39.180, "eta_pfa": 108.44, "hod": 1.7594, "f": 0.4430, "alpha": 83.12, "r_nm": 5.420}
{"n": 9,  "eta": 41.557, "eta_pfa": 117.39, "hod": 1.7683, "f": 0.3573, "alpha": 86.77, "r_nm": 6.251}
{"n": 34, "eta": 46.283, "eta_pfa": 150.93, "hod": 1.7827, "f": 0.4026, "alpha": 84.99, "r_nm": 5.325}
{"n": 31, "eta": 60.030, "eta_pfa": 195.85, "hod": 1.7796, "f": 0.3673, "alpha": 88.81, "r_nm": 5.371}
{"n": 39, "eta": 69.343, "eta_pfa": 274.90, "hod": 1.7996, "f": 0.3654, "alpha": 89.30, "r_nm": 5.015}
```

---

## 5. Next steps

1. **Run-002 with tighter f bounds** may find higher η at comparable η_pfa, testing whether the ratio decay is inherent or search-limited.
2. **More evals targeting η_pfa > 200** (i.e., geometries with hod→1.8, f~0.35, α~87°) are needed to anchor the high-end exponent.
3. **Re-grade** when run-002 completes with a comparable set of deep evals.

---

# ADDENDUM — T1-27 re-fit against the material-aware PFA (2026-08-02)

**Sections 1–5 above are preserved as written (T1-17, 2026-07-24). This
addendum supersedes their headline conclusion.** Reproduce with
`python scripts/t1_claw_refit.py` (CPU-only). Data: the *completed*
run-001 (79 unique successful evals, **22** deep at η_pfa_PEC > 50 —
sections 1–4 used an 11-point snapshot at 94 lines).

## A1. Why re-fit

`Profile.eta_pfa()` applies **PEC** `d³/(d−z)³` local-gap scaling, while
η is normalised to a **real-material** flat baseline. The regression in
§2 therefore fits η against a reference that is materially inconsistent
with it, and the fitted exponent absorbs the material-dispersion factor
on top of any genuine diffraction law. The 2026-08-02 theorist report
makes this concrete: at the champion, `η_pfa = 271.92` **exceeds the
proven closest-approach ceiling of 158.35**, so it is not a valid
reference at these depths.

The honest reference is the Derjaguin average of the *same material's*
flat Lifshitz energy (Emig et al. PRA 67, 022114 (2003), Eq. 24),
implemented as `eta_pfa_material()` in
`scripts/t1_closest_approach_bound.py`.

## A2. The two fits

| regression (22 deep evals) | fit | R² | b, 95% CI |
|---|---|---|---|
| η vs `η_pfa` (**PEC**, as in §2) | η = 1.716·X^**0.673** | 0.9691 | [0.620, 0.726] |
| η vs `η_pfa_material` | η = 1.868·X^**0.949** | **0.9926** | [0.913, 0.985] |

| beyond-PFA factor | mean | sd | **cv** | range |
|---|---|---|---|---|
| `g_PEC = η/η_pfa` | 0.3633 | 0.0607 | **16.7%** | [0.252, 0.484] |
| `g_MAT = η/η_pfa_material` | 1.5786 | 0.0514 | **3.3%** | [1.415, 1.646] |

**The sub-linear c-law is mostly a material artifact.** The exponent
moves **0.673 → 0.949** once the reference is made materially
consistent, and R² rises to 0.993. Against the correct PFA, η is very
nearly **proportional** to the local-additive prediction.

**Constant-c is resurrected — with the right reference.** `g_MAT` scatter
is **5× smaller** than `g_PEC` (cv 3.3% vs 16.7%). The "PFA fraction c
spans 0.76–1.11 ⇒ constant-c surrogate rule dead" finding recorded in
STATE (feasibility batch, PEC reference) does not survive the change of
reference for the deep trapezoid family: `g_MAT = 1.579 ± 0.051` is an
excellent constant.

**A small genuine sub-linearity survives:** the 95% CI [0.913, 0.985]
excludes 1.0. So ~5% of the decay is real; the other ~85% of the gap
between 0.673 and 1 was the material factor.

## A3. Extrapolation to the bound corner — now forbidden

Bound-corner geometry (max η_pfa inside the CMA-ES box, recovered by
grid scan + refinement): `hod = 1.8000, f = 0.7818, α = 89.50°,
r = 5.000 nm` ⇒ **η_pfa_PEC = 698.7** (reproduces the documented ≈697),
η_pfa_material = 120.09, s_min = 5.000 nm.

| extrapolation | η at the corner | vs G-CA ceiling 168.20 |
|---|---|---|
| PEC-fit (§2 method, updated data) | 140.9 | 83.8% — feasible |
| **MAT-fit** | **175.7** | **104.5% — EXCEEDS THE CEILING** |
| **const-`g_MAT`** | **189.6** | **112.7% — EXCEEDS THE CEILING** |

**Both material-based extrapolations violate a theorem, so the
near-linear law cannot continue to the corner.** The mechanism is
visible in the per-row table (`t1_claw_refit.py`): define
*PFA fill* = `η_pfa_material / eta_max` (how much of the ceiling the
local-additive part already claims). Every deep eval has fill 0.18–0.42,
leaving headroom for a beyond-PFA factor of 2.4–5.4× — far above the
measured 1.58, so the bound never binds. **At the corner the fill is
0.714**, so the ceiling permits only `g_MAT ≤ 1.401` — *below* the
measured 1.579.

Physically: as duty `f` rises, more of the period sits at `s_min`, so
the material PFA converges on the flat-at-`s_min` energy and the
beyond-PFA multiplier is compressed toward 1. **Magnitude and
non-additivity trade against each other** — the same tension the
2026-07-23 report's design rule 4 posed as an open question, here
answered in the negative for the high-duty corner.

Independent confirmation of a pre-existing worry: STATE flagged the
corner extrapolation as "optimistic since no real eval sits near that
f≈0.775 corner (all deep evals are f ∈ [0.29, 0.53])". That is now
quantitative — the extrapolation is not merely unanchored in `f`, it is
**impossible**.

## A4. Revised grade and verdict

- **The frozen T1-15 P1 prediction (η ≈ 150 [129, 174]) had a partly
  impossible CI**: its upper bound 174 exceeds the proven ceiling
  168.20. Its point estimate 150 is feasible but sits at 89% of the
  ceiling.
- **§3's revision (η ≈ 125 [110, 145]) is entirely feasible** and
  survives — 74% of the ceiling at the point estimate. Grade **C+**
  stands, and for a better reason than §3 gave: the PEC-fit's
  spuriously low exponent happens to mimic the bending-over that the
  ceiling requires, so it extrapolates plausibly **for the wrong
  reason**, while being a materially worse description of the data
  (R² 0.969 vs 0.993).
- **The extrapolation exercise is now largely superseded.** The maximum
  achievable η in this family at Au/50 nm with a 5 nm fab floor is known
  *exactly* and without any fit: **η ≤ 168.20** (G-CA, `s_min ≥ 5 nm`).
  A proven ceiling beats a 22-point regression extrapolated 2.5× beyond
  its data. Quote the bound; use the c-law only for interpolation inside
  the measured range.

## A5. Recommendations

1. **Report `g_MAT` alongside `g_PEC`** in the eval records. `g_PEC` is
   not a beyond-PFA diagnostic — it is mostly a dispersion readout.
2. **The G-PFA QC gate** (`profile_mesh.g_pfa_check`, "suspect above
   1.3×") is calibrated against the PEC reference; on `g_MAT` the deep
   evals sit at 1.42–1.65, i.e. **every deep row would trip a 1.3
   threshold**. Re-calibrate against `eta_pfa_material` (or the G-CA
   ceiling, which is the principled gate) — pending the PEC-limit run
   (T1-26), which measures the diffraction factor directly.
3. **Surrogate**: `η ≈ 1.58 · η_pfa_material` is a 3.3%-cv rule for the
   deep trapezoid family — materially better than the PEC-referenced
   c-law and worth testing as a surrogate feature.
4. **Do not re-grade against run-002 using the PEC reference.** Step 3
   of §5 above should be executed with `eta_pfa_material`.
