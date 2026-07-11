---
tags: [diary, ignition, phase7, eos, tov, anisotropy]
type: diary
status: active
date: 2026-07-11
---

# Diary — 2026-07-11: Pressure-anisotropic TOV shell (Task W)

Task W (Filip via Mike): implement a Bowers–Liang-style anisotropic TOV warp
shell, P_t = P_r·(1+λ), as the next EOS lever after the Γ≈1.7 polytrope result.

## What was built

- **`docker/warpfactory-octave/shims/metricGet_AnisoWarpShell.m`** — copy of
  the poly builder with λ threaded through the TOV solver. The ONLY physics
  change: each RK4 stage derivative gains `+2*λ*P_r/r` (the anisotropic-TOV
  conservation term, SI units matching the poly shim: P in Pa). dM/dr and the
  lapse equation use only M and the RADIAL pressure, so downstream metric
  assembly is byte-identical — the Einstein tensor of the resulting metric
  carries T^θ_θ = P_t self-consistently. Image rebuilt (COPY layer only).
  Note: `/opt/warpfactory-octave-shims/` exists only inside the image; the
  versioned copy lives in `docker/warpfactory-octave/shims/` per the existing
  convention (README updated).
- **Family `warp_shell_aniso`** in `ignition/metrics/families.py`, 6 CMA-ES
  params: Mshell, R1, Rthick, Gamma (bounds identical to warp_shell_poly),
  lambda ∈ [0, 5], **smoothF ∈ [50, 1500] as the 6th knob** (task allowed
  carrying a smoothing/sigma knob to reach 6; poly fixes smoothFactor=500 and
  sigma=0.5 — smoothFactor chosen because it directly trades against the
  shell-edge FD spike, same bounds as warp_shell_tov's smoothF_t; sigma stays
  fixed at 0.5). Existing families untouched.
- **Tests** (`ignition/tests/test_families.py`): fast registration test
  (exactly 6 params, λ=0 reachable, shared bounds match poly) + slow
  container test `test_warp_shell_aniso_lambda0_reduction` (machine-precision
  anchor). One existing test relaxed: the `<=4 params` CMA-ES budget assert
  → `<=6` (Task W specifies 6; comment documents this). Fast suite 61 passed;
  both new slow tests green.

## λ=0 exact-reduction validation (anchor: Γ=1.7, R1=6, Rthick=5, M=2e27)

Max abs deviation vs metricGet_PolyWarpShell across all 16 tensor components
and the A/B/P/rho radial profiles: **0.0 — bit-identical**, as required (the
anisotropy term is exactly zero, not approximately; x+0.0 preserves bits).
Logged: `data/t2_search/aniso/anchor_validation.json`.

## λ sweep at the fixed anchor (Ns=17, box 30, v=0.1, smoothF=500)

`data/t2_search/aniso/sweep_lambda_ns17.json` — 5/5 rows OK, 0 failures.

| λ | nec_min | sec_min | dec_min | t00_min | ∫negE (J) | P_r peak (Pa) | max 2GM/rc² | max P_t/ρc² |
|---|---------|---------|---------|---------|-----------|---------------|-------------|-------------|
| 0   | −4.405e40 | −5.837e40 | −6.656e40 | −3.459e40 | −6.92e43 | 3.55e39 | 0.287 | 0.035 |
| 0.5 | −4.432e40 | −5.774e40 | −6.525e40 | −3.064e40 | −7.06e43 | 2.54e39 | 0.285 | 0.043 |
| 1   | −4.457e40 | −5.711e40 | −6.410e40 | −2.700e40 | −7.21e43 | 1.93e39 | 0.284 | 0.048 |
| 2   | −4.494e40 | −5.591e40 | −6.270e40 | −2.061e40 | −7.50e43 | 1.27e39 | 0.281 | 0.054 |
| 5   | −4.643e40 | −6.212e40 | −6.786e40 | −2.802e40 | −8.88e43 | 6.23e38 | 0.276 | 0.059 |

(wec_min == nec_min at every λ.)

**Directional findings:**
- The mechanism works as designed: peak radial pressure falls 5.7× by λ=5
  (tangential stress carries the hydrostatic load).
- **Peak negative energy density t00_min improves monotonically to λ=2
  (−40%)**, then REVERSES at λ=5. SEC/DEC improve modestly to λ=2 (−4.2% /
  −5.8%), same reversal.
- **NEC/WEC min gets slightly WORSE monotonically** (+0.6% at λ=0.5, +5.4%
  at λ=5): the NEC contraction is momentum-dominated (T0i ∝ v), so the
  anisotropy lever attacks the T00 part but not the shift-driven part.
- Integrated negative energy grows monotonically (+28% at λ=5) — a
  peak-vs-total trade, unlike the Γ≈1.7 polytrope result (which improved
  both). Interior optimum near λ~2 for peak measures.

## Physics sanity (item 5)

No pathologies at any swept λ: P_r finite everywhere (monotone-decreasing
peak), surface pinned at R2=11 to 1e-15, mass matched to ~1e-13 relative,
max 2GM(r)/rc² ≤ 0.287 (never near the r=2m horizon; DECREASES with λ since
the load-sharing flattens the density profile), sound speed cs² ≤ 0.06
(causal), source-fluid DEC ratios P_t/ρc² ≤ 0.059 ≪ 1 (the fluid itself is
EC-clean). λ=5 shows the non-monotonic reversal above but no numerical
destabilization (nested root-finds converged; rho1 falls 5.8× vs λ=0).

**F3:** every configuration still violates NEC/WEC everywhere at v=0.1.
Anisotropy is a floor-mover for peak T00/SEC/DEC, not a fix — and it is the
first EOS lever that trades peak against total. Next: joint (Γ, λ) intensity
search to see if the λ~2 peak gain survives the payload-normalized objective.
