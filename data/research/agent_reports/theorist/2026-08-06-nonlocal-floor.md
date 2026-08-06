# N3 — The nonlocal Lifshitz floor: the s^-2.2 growth does NOT die above 1 nm

**Task:** `.claude/TASK_QUEUE.md` Q-4, spec §N3 of
`data/research/agent_reports/theorist/2026-08-05-new-physics.md`.
**Date:** 2026-08-06. CPU-only, no Docker.
**Deliverables:** nonlocal (SRM + hydrodynamic Drude) reflection coefficients
in `scripts/lifshitz_ref.py` (`srm_r_coeffs`, `lifshitz_E_per_A_srm`,
`srm_zp_quad`); analysis `scripts/t1_nonlocal_floor.py` (`--check` CI mode,
~30 s); artifact `data/artifacts/t1_nonlocal_floor.json`; tests
`foundry/tests/test_nonlocal_lifshitz.py` (5, fast suite 218 green).

## §0 Verdict

**Within the hydrodynamic/nonlocal model, saturation does NOT onset at ≥ 4 nm
— or anywhere above 1 nm.** §N3's falsifier ("if saturation onsets at ≳4 nm,
the 5 nm floor is effectively physics and §6a closes negative") is **refuted**:
the nonlocal correction at 4 nm is 6.4%, at 1 nm only 22%, and the running
growth exponent at 1 nm is still 1.79 (local: 2.02). The mathematical knee of
the model sits at ≈ 0.1–0.3 nm — the screening length β/ω_p = 0.079 nm — two
orders below the fab floor and below the ~1 nm tunneling edge. **The 5 nm
floor is fab, not physics; the physics floor (tunneling, ~1 nm) still buys
×21 (Drude) to ×32 (primary-source KK model) over the 5 nm ceiling.**

Sharpest single number: the entire SRM correction is equivalent to a rigid
reflection-plane recession of **+0.064 nm per surface, gap-independent from
10 nm to 1 nm** (spread < 0.001 nm). The validation gate passes on both
halves: the ±0.1 nm rigid-shift band recomputed here is [0.9211, 1.0891]
(−7.9%/+8.9%), matching the committed
`data/artifacts/t1_reflection_plane_systematic.json` to 1e-6, and the SRM
point sits inside it. Neither calculation is wrong; the band was a
conservative bracket of exactly this physics, as designed.

## §1 Model and implementation

Kliewer–Fuchs **specular-reflection model** (SRM) with **hydrodynamic-Drude**
longitudinal response, in the surface-impedance form (Esquivel, Villarreal &
Mochán, PRA 68, 052103 (2003); Ford & Weber, Phys. Rep. 113, 195 (1984)),
continued to imaginary frequency:

    eps_T(iξ)    = eps_b(ξ) + ω_p²/D,             D = ξ(ξ+γ)
    eps_L(iξ,K)  = eps_b(ξ) + ω_p²/(D + β²K²),    K² = k² + q_z²

with β = √(3/5)·v_F (v_F = 1.40e6 m/s ⇒ β = 1.084e6 m/s). The q_z integrals
in both surface impedances are elementary (partial fractions over K²), so the
nonlocal r's are **closed-form** — no third quadrature dimension. In reduced
units z ≡ Z ξ/c, with Ẽ = D + ω_p²/eps_b:

    z_p = k₀²/κ₁ − (k²/eps_T)(1/k − 1/κ₁)
          + [ k·D/Ẽ + k²·β·ω_p²/(eps_b·Ẽ·√(Ẽ+β²k²)) ] / eps_b
    r_TM = (κ − z_p)/(κ + z_p);   r_TE = local (eps_T carries no K).

Checks, all gated in `--check` and pinned by tests:
- **β = 0 collapses to the local Fresnel path bit-exactly** (rel 0.0e0 at
  5 nm on the shared quadrature) — the local limit is algebraic, not
  numerical.
- Closed-form z_p vs direct q_z quadrature: worst 8.1e-5 over seven (ξ,k)
  points spanning six decades (residual is the check-quadrature's tail).
- Passivity |r| ≤ 1 everywhere on a 60×60 (ξ,k) grid.
- Baseline continuity: unshifted |E_flat,Au(5 nm)| = 2.0729e-4 J/m² and
  local 5–50 nm exponent 2.200 — both reproduce STATE's numbers exactly.

Physics of the correction: the metal cannot screen fields varying faster than
the Thomas–Fermi-like wavevector q_s = ω_p/β ≈ 1.26e10 m⁻¹; above it r_TM
falls toward the bound-electron value. The Casimir integral samples k ~ 1/2s,
so the correction is O(1) only when s ~ 1/q_s ≈ 0.1 nm. TE is untouched
(longitudinal-plasmon effect only), which is one reason the total stays small.

**Scoping ruling** (Claude-decided, per the 2026-07-31 convention): the queue
entry also names `scripts/lifshitz_multilayer.py`. Not extended. The SRM
correction is a *surface* response of the terminal metal half-space; vertical
multilayers are CLOSED (T1-28: the supremum over all layer schedules is bulk
Au), so a nonlocal TMM has no consumer. If ever needed, the substitution is
mechanical: replace the terminal half-space Fresnel r's with `srm_r_coeffs`.

## §2 Validation gate (frozen in the queue entry) — PASS

| item | value |
|---|---|
| rigid ±0.1 nm band @5 nm, recomputed | [0.9211, 1.0891] (−7.9% / +8.9%) |
| committed JSON band | [0.9211, 1.0891] — **match to 1e-6** |
| SRM @5 nm | ratio 0.9482 (−5.2%) |
| equivalent shift | +0.0643 nm/surface ∈ [0, 0.1] — **inside** |

The band's premise ("0.1–0.3 nm is a generous 1–3 Å bracket") is confirmed
from inside the microscopic model it proxied: the HDM's actual equivalent
shift is 0.64× the band's inner edge.

## §3 The curve to 1 nm (Drude baseline, the STATE-ceiling model)

s (nm) | E_local (J/m²) | E_SRM (J/m²) | SRM/local | p_local | p_SRM
---|---|---|---|---|---
50 | 1.2325e-6 | 1.2262e-6 | 0.9950 | 2.33 | 2.32
10 | 4.7457e-5 | 4.6175e-5 | 0.9730 | 2.17 | 2.14
5 | 2.0729e-4 | 1.9656e-4 | 0.9482 | 2.09 | 2.04
4 | 3.3001e-4 | 3.0901e-4 | 0.9364 | 2.08 | 2.01
3 | 5.9774e-4 | 5.4824e-4 | 0.9172 | 2.06 | 1.97
2 | 1.3694e-3 | 1.2061e-3 | 0.8808 | 2.04 | 1.91
1.5 | 2.4551e-3 | 2.0784e-3 | 0.8466 | 2.03 | 1.87
1 | 5.5666e-3 | 4.3646e-3 | 0.7841 | 2.02 | 1.79

(p = −d ln|E|/d ln s, central differences. Note the *local* exponent already
relaxes from 2.2 toward the non-retarded ~2.0 below 5 nm — the "×34 at 1 nm
[est]" in §N3 assumed s^-2.2 held; the honest local number is ×26.9.)

Correction milestones: 10% at s ≈ 2.44 nm; 50% at s ≈ 0.31 nm; running
exponent halved (p < 1.1) only at ≈ 0.1 nm; p ≤ 0 (true saturation) not
reached anywhere on the ladder down to 0.1 nm. Everything below 1 nm is
diagnostic only — tunneling (~1 nm) and atomic granularity (~0.3 nm) are
outside the model.

**Floor-lowering gains** (vs the current Au/5 nm ceiling 2.0729e-4 J/m²):

new floor | local | SRM (Drude) | SRM (KK model)
---|---|---|---
2.5 nm | ×4.19 | ×3.78 | ×4.67
2.0 nm | ×6.61 | ×5.82 | ×7.57
1.5 nm | ×11.8 | ×10.0 | ×14.0
1.0 nm | ×26.9 | ×21.1 | ×32.4

§N3's "×4–15 [est]" for a 1–2 nm physics floor lands almost exactly on the
computed ×5.8–21 (Drude) bracket. Absolute ceiling at a 1 nm floor:
**4.36e-3 J/m² (Drude) / 1.28e-2 J/m² (KK)** — vs 2.07e-4 at 5 nm.

## §4 The KK-interband variant makes nonlocality *smaller*, not larger

Re-running with the primary-source Au model (Task-A KK fit: Drude ω_p =
1.3300e16, γ = 5.973e13 + three interband oscillators as a *local* bound-
electron background eps_b, with only the free carriers given the hydrodynamic
eps_L — constants copied with provenance into the script since Task-A is
uncommitted):

- correction at 5 nm: **−0.8%** (vs −5.2% Drude); at 1 nm: **−3.0%** (vs −22%).
- exponent at 1 nm: 2.06 — the growth is essentially untouched.

Mechanism: eps_b both screens the longitudinal correction (the 1/eps_b
factors in z_p) and dominates r_TM at the high ξ where nonlocality would
bite. **The more realistic the dielectric model, the safer the local
extrapolation** — the Drude-SRM numbers above are the *pessimistic* bracket.
(Also visible: with the KK model the 5–50 nm exponent is ≈2.4–2.5 and
E(5 nm) = 3.95e-4 J/m² = 1.91× the Drude ceiling, consistent with Task-A's
×1.94 — that lever belongs to N1/Q-2, not here.)

## §5 β sensitivity (SRM/local ratio)

s | β=√(1/3)v_F | β=√(3/5)v_F | β=v_F
---|---|---|---
5 nm | 0.961 | 0.948 | 0.934
1 nm | 0.832 | 0.784 | 0.735

A ±30% β model choice moves the 1 nm correction by ∓5 pp — nowhere near
enough to move the knee up to gap scale.

## §6 What this does NOT show (model limits, stated)

1. **No electron spill-out.** The HDM confines the electron fluid with a hard
   wall; its reflection plane can only recede (+0.064 nm, weakening). Jellium
   TDDFT d-parameters for real surfaces can have the opposite sign
   (spill-*out*, strengthening) at some frequencies. So this is one-sided
   model evidence; the two-sided ±0.1 nm rigid-shift band remains the honest
   systematic on the ceiling table. What §N3 asked — *does the growth
   saturate?* — is answered "no above 1 nm" robustly, because the HDM is the
   *maximal-screening* direction and even it cannot kill the growth.
2. **No Landau damping** (imaginary part of the true Lindhard eps_L at
   K > ξ/v_F); at imaginary frequency its main effect is a modest reshaping
   of the same q_s-screening already captured.
3. **No tunneling, no granularity.** Below ~1 nm electrons short the gap and
   the continuum picture ends at ~0.3 nm. The *physical* floor is therefore
   ~1 nm — set by tunneling, not by nonlocal screening, and not by fab
   physics limits (2.5 nm half-pitch exists on production roadmaps; whether
   OUR fab can follow is Filip's question, per §N3).

## §7 Consequences

- **§6a of the new-physics report stays OPEN, positively:** the floor is a
  constraint we chose, not one nature imposed. Every ceiling in STATE scales
  as ~(5/s_floor)^2 if the floor moves; a 2.5 nm floor is worth ×3.8–4.7
  even with nonlocality charged against it.
- The one-line rule for any existing table: charge nonlocality as
  **s → s + 0.128 nm** (2 × 0.064). At 5 nm that is −5.2%; it never exceeds
  the already-quoted ±0.1 nm band.
- The G-CA machinery is untouched (the SRM half-space is still local-passive
  in the theorem's sense only for β = 0, but the *measured* bound quality is
  unaffected: nonlocality weakens |E|, so local-model ceilings remain valid
  upper brackets *in this model class* — with the §6.1 spill-out caveat).
- Suggested standing CI: `python scripts/t1_nonlocal_floor.py --check`
  (~30 s, no Docker).

## Reproduce

    python scripts/t1_nonlocal_floor.py --json   # full tables + artifact
    python scripts/t1_nonlocal_floor.py --check  # gates only
    pytest foundry/tests/test_nonlocal_lifshitz.py -q
