---
tags: [diary, ignition, phase8, eos, tov, search]
type: diary
status: active
date: 2026-07-11
---

# Diary — 2026-07-11 (Task X): warp_shell_poly first search + Ns=41 insurance

Two deliverables: first CMA-ES search of the 4-param EOS family, and a
third-resolution check on the 38–42% floor-mobility headline.

## 1. Intensity search (40 evals, seed 1, 0 failed)

`data/t2_search/family-warp_shell_poly-intens-seed1/`. Best score **73.72**
(vs warp_shell_tov 74.73, stock Lentz 76.63) at M=3.52e27 kg, R1=8.0 m,
Rthick=6.57 m, **Γ=1.84** — NEC_min **−2.96e40**, the lowest TOV-shell peak
violation of any family run to date (tov intensity best: −6.11e40).

What the optimizer did with the 4 knobs (score correlations over 40 evals):

- R1 (−0.80) and Rthick (−0.74): dominant — geometric payload preference
  (intensity charges −2·log volume). R1 pinned at its 8 m bound.
- Mshell (−0.44): drifts to the top of the range (3.52e27, rsf=0.65) — the
  TOV/BM mass mechanism, visible under intensity as designed.
- Γ (+0.15 weak globally, clear in the elite set): at matched geometry the
  soft polytrope wins — n=39 (Γ=1.84) NEC −2.96e40 vs n=28 (Γ=2.86)
  −3.47e40 (~15% peak reduction from EOS alone). Γ_opt≈1.84 at rsf=0.65 is
  consistent with the "optimal Γ tracks compactness" observation (1.7 at
  rsf=0.8); the Γ≥1.5 causal/FD floor was probed (min explored 1.50) but
  the optimum is interior.

Exploit audit: R1-at-bound puts R2≈14.57 m — the shell nearly fills the
box-30 half-width (15 m), the geometry class where the domain-clipping
falsifier fired for Lentz. **Checked**: box-45 matched-dx re-eval (Ns=37,
gs=1.25) gives NEC −2.9515e40 vs −2.9591e40 (−0.26%) and identical payload
volume — the peak-NEC optimum is NOT boundary-inflated. The box-30 best was
also re-verified bit-exactly by an independent re-run. HONESTY: integrated
neg_energy IS domain-flavored (−6.0e43 on box-45 vs −1.14e44 on box-30);
quote peak/intensity numbers, not the box-30 integral.
(`box45_check.json` in the run dir.)

**F3:** all 40 evals violate NEC/WEC (range −2.3e40 … −9.8e40). Nothing
NEC-satisfying appeared; no QI claim is made.

## 2. Ns=41 third-resolution insurance on the 38–42% claim

Exact paired comparison from the eos-floor diary (M=3.231980821958858e27 kg,
R1=6, R2=11, smooth 500, v=0.1, box 30; Γ=1.7 polytrope vs native
const-density WarpShell). `data/t2_search/eos_ns41_check.json` +
`scripts/eos_ns41_check.py`. Anchors reproduced the diary numbers exactly
(poly −4.0053e40, const −6.4849e40 at Ns=21).

| Ns | poly Γ=1.7 NEC | const NEC | peak reduction | ∫negE reduction |
|----|----------------|-----------|----------------|-----------------|
| 21 | −4.0053e40 | −6.4849e40 | 38.2% | 43.0% |
| 25 | −4.0097e40 | −6.9095e40 | 42.0% | 58.1% |
| 41 | −4.7337e40 | −7.6767e40 | **38.3%** | **64.6%** |

**Verdict: the 38–42% claim HOLDS at the third resolution** (38.3%, low
edge of the band), and the total-negative-energy co-improvement TIGHTENS
with resolution (43% → 58% → 65%). One caveat the eos-floor diary must
inherit: the polytrope point is no longer resolution-flat at Ns=41 — both
absolute magnitudes drift up (poly +18%, const +11% from Ns=25). The robust
statement is the PAIRED RATIO (stable 38–42% across all three grids), not
the absolute floor value. Integrated negE magnitudes are the least
converged quantity (consistent with the box-45 finding above).

## Bookkeeping

Leaderboard regenerated with a new intensity-objective section
(`ignition/leaderboard.py` extended + tested; 77 fast tests green).
Cost: ~64–113 s/eval under 3-way CPU contention with sweep-002 (untouched
throughout). Next (queue): Task W anisotropy integration, Task AB Γ×rsf
ridge map — both now have a confirmed 3-resolution baseline to build on.
