---
tags: [hub]
type: hub
status: active
date: 2026-07-09
---

# Diary Index

Session logs. Newest first.

## 2026-08

- [[2026-08-03-si-dielectric-primary-source]] — §6b caveat 1 CLOSED: Si ε(iξ) rebuilt from primary measured optical data (Franta 2017 float-zone c-Si, 0.004–40 eV, KK+sum-rule-constrained; Henke 1993 above 40 eV — the two agree to 2.5% at the join) and Kramers–Kronig transformed; 4-oscillator N-P fit, max error 0.029% over five decades, ε→1 as ξ→∞ by construction. Validated on four things nothing was tuned to: f-sum n_eff→14.20 vs Z=14, valence plasmon 16.60 vs 16.7 eV, KK closure ε(0)=11.6855 vs 11.6832 (0.02%), and the independent Palik-based K–M approximation to 2.1%. **ε_Si(i·3e16)=1.609, not 1.536 — old SCUFF `SiliconSlabs` model was 4.5% LOW at ξ_c and saturated at 1.035.** Si lever goes UP: ceiling 2.3655e-4 (+2.1%), bulk Si/Au ×1.141, Si(10nm)/Au both plates ×1.156, η_max(50,Si) 279.9. **Method warning: §6b's own `epsf→1` patch predicted −1.35% — wrong SIGN; a one-parameter patch is not a model-risk estimate.** `eps_au`/`eps_sio2` not yet audited. CPU-only, no Docker
- [[2026-08-03-reflection-plane-systematic]] — spatial-dispersion proxy on the ceiling table (plan §5): a rigid ±δ shift of each reflection plane is EXACTLY a gap relabelling s→s+2δ (same factor on TM and TE), self-checked both ways — the gate caught a dropped round-trip factor of 2. Au ceiling 2.07e-4 J/m² gains a −7.9%/+8.9% systematic at ±0.1 nm ([1.91,2.26]e-4), −21%/+31% at ±0.3 nm; response scales as 2δ/s so it is ±1% at 50 nm but −31%/+58% at 3 nm. **η does NOT cancel it** (numerator at 5.15 nm vs denominator at 50 nm ⇒ band 86% as wide): η_max 158.3 → [147.6,170.4], so "≤1.99× from shape" is really 1.75–2.02×. Ranking in §1 unchanged — all levers are multiples of the ceiling and move with it. CPU-only, no Docker
- [[2026-08-02-theorist-eta-ceiling]] — Theorist: the closest-approach η ceiling becomes a THEOREM (Kenneth–Klich 2008 Lemma B.1 + Weyl monotonicity; void for μ≠1) — supersedes the 2026-07-23 (d/s_floor)³ heuristic, which was PEC-scaled and 5.9× optimistic (real Au keeps 6.0% of PEC at 5 nm): ceiling 168× not 1000×, champion at 50.3% not 8.5%, ≤1.99× left from shape. Absolute ceiling is INDEPENDENT of mean gap d ⇒ η partly illusory, material (33×) not shape is binding. G-CA gate 166/166. Emig kH branch verified (crossing kH=0.886) but out of regime at our amplitudes — provably, it violates the new bound. `eta_pfa` is PEC-scaled ⇒ champion is +70% ABOVE material-correct PFA, not 69% below; frozen as a sign prediction, PEC-limit rerun pre-registered (NOT run)
- [[2026-08-01-run002-launch]] — T1-25: run-002 LAUNCHED (seed 2, 60 evals, ~4.7-5.0 d); es-checkpoint bug fixed (pickles the actual CMA-ES object after every tell() instead of replaying the ask sequence — the replay could fork silently when an eval's outcome flipped, the mechanism behind run-001's 7 duplicate rows) + launch-param mismatch guard; ONE-CONTAINER RULE in force until run-002/summary.json exists

## 2026-07

- [[2026-07-31-t1-23-g8-ruling-autopilot-gate]] — T1-23: G8-FAIL ruling (Claude-decided, does NOT block downstream use — η=84.541 ny16 supersedes 76.564 ny8 as provisional record); wired check-champion-stable.py into t1_autopilot.sh stage 4 + fixed a budget-exhaustion bug it surfaced (plain N-rule held forever on a finished-but-recently-improving run); sweep-008 SiO2 hod1.6 row QC-audited — no ny8 G8 companion exists for this geometry, ruled provisional trust via slope-regime + material-independence precedent
- [[2026-07-24-run002-design]] — T1 run-002 design (not launched): f-bound [0.28,0.8] per Filip's brief; caught cma_analysis.md as stale (real champion η=60.03 not 41.56); tightening f won't speed up the run (geo-fails are free, ~4.7-5.0 days either way); PARAM_BOUNDS edit + es-checkpoint bug flagged as pre-launch items
- [[2026-07-24-cpu-briefing-tasks]] — CPU-only briefing: fixed nullbreak-physicist model:fable→opus bug; verified S1-C1/C2 already committed (briefing stale); wrote research-synthesis-july23.md (simulationist report missing, flagged); corrected STATE.md CMA-ES status (n=31 params were NOT None, briefing stale)
- [[2026-07-23-literature-miner]] — Literature Miner mission: Eagleworks citation garbled (real source White et al. 2021 EPJC 81,677 — F1/F2/F3/F4 all clear); Wang 2021 re-verified stable; S2 "no external enhancement beats us" confirmed through 2025; one clean lead (HMM Au/SiO₂ multilayer EMT breakdown) + 6 hard-problem gaps flagged for T1 surrogate roadmap
- [[2026-07-21-l1b-verdict]] — T1-15 L1b design: SKIP verdict (K≤5 Fourier ceiling 202-207 vs trapezoid 697, dominated at every coordinate; my fillet-infeasibility premise corrected — vertical walls fix it); frozen P1: c-law at the trapezoid ceiling → η≈150 ≈ 2.5× champion IF the ×130 extrapolation holds — graded free by the running CMA's deep evals
- [[2026-07-18-sprint-tracks]] — SPRINT: multilayer track built (coated-Lifshitz anchor; frozen lateral-contrast hypothesis — flat 10nm-Au-on-Si=0.948× bulk so only etched contrast can win); NEQ scaffold stage-gated on binary check; Weyl literature agent running (scalar-ε representability is the gate); 24/7 autopilot live (cron */30, idempotent, never kills)
- [[2026-07-18-v31-rederivation]] — T1-13 prereg re-derivation: HybridV31 (R3 tier split same-mat T1 / cross-mat T2 12-20%, R1b hod-matched lift, R4 lin-only g>0 hod≤1.6); per-leg thresholds replace the uniform 7%; sweep-008 gate frozen (Si-10nm predicts 1.041× champion); batch running in parallel (Mike-launched, F1 G-sin 0.008% green)
- [[2026-07-18-sweep007-audit]] — sweep-007 COMPLETE + audited (12/12 ok, QC all green): NEW CHAMPION Au-10nm λ/d=1 h/d=1 (E/A −7.35e-5 = 59.6× S2, 1.14×; u 2.85×); Si-25 corner also beats old champion; v3 gate T1 FAIL by frozen rule (Si corner 13.6% > 7% — corner gap ratio is material-dependent) → R3 leg demoted, v3 provisional; discriminators: lin gap-form wins g>0, PFA fraction collapses to 0.457 at h/d=1.8; T1-12a cost advisory written (recommends epr=2 + F2 ladder)
- [[2026-07-17-t1-12-mesher]] — T1-12 implemented (CPU-only, parallel to sweep-007): adaptive profile mesher (sinusoid byte-identical to legacy; trapezoid/sawtooth/Fourier; G-sin/G-PFA/G9), F1–F5 feasibility batch runner with frozen prereg + encoded decision rule, L1a CMA-ES with conditional bounds squashing + cache resume + G8 verify; 34 new tests, 121 fast green; honest cost revision: batch ~7.8 h, CMA ~118 h (design assumed ny8-like panel counts) — physicist review queued (T1-12a)
- [[2026-07-17-levelset-design]] — T1-11 free-form design: staged parameterization (trapezoid → Fourier → two-sided → level-set deferred with criteria); PFA says the unmeasured shape axis is worth ~2–3× (square vs sinusoid: 1.8× at h/d=1.0, 3.7× at corner); 5 nm corner rounding kills squareness below λ/d=1; G9 mirror check; 5-row feasibility batch pre-specified
- [[2026-07-17-sweep007-design]] — iter-4 sweep-007 designed (NOT launched): 5 frozen v3 gate rows + Au-10nm double-boundary reach (pred η=1.722 → E/A 1.27× champion, ~66× S2 if it lands) + Au-50nm h/d=1.8 no-trust discriminator ([27.9, 89.3]; ceiling would take the E/A record); PFA-anchored G1 band; λ/d=0.125 + level-set deferred with reasons
- [[2026-07-15-hybrid-v3]] — hybrid v3 SHIPPED (provisional): t1_propose cascade formalized as HybridV3 class; frozen sweep-006 benchmark 3.03%/9.76% reproduced (--dry + 6 CI tests); R5 support-restricted (diffraction-band failure found); LOO leak caught by a 0.00% tell and fixed; sweep-007 confirmation gate pre-registered incl. an explicit no-trust discriminator
- [[2026-07-14-t1-07d-pass-si-sphereplate]] — T1-07d Si sphere–plate PASS (dev +21.6% in [0,0.25] band vs Si Lifshitz-PFA; eta_vs_pec 0.273 — low vs Au 0.831 but physical for dielectric Si; ~3.2 h wall). SiO₂ row remains.
- [[2026-07-14-t1-07c-pass-au-sphereplate]] — T1-07c Au sphere–plate PASS (dev +21.7% in band; eta_vs_pec 0.831; ~3.2 h wall); Si/SiO₂ rows queued
- [[2026-07-14-t1-07-anchor-pass-au-row]] — sweep-006 COMPLETE (11 rows, audit pending); PEC sphere–plate anchor PASS (+12.4% vs PFA, correct sign); --row dielectric stage implemented (closed slab, dielectric RAM budget, T=0 Lifshitz-PFA reference validated to 1e-12, Au/PEC=0.93); Au row launched (T1-07c, band gate (0,0.25))
- [[2026-07-13-sweep005-audit-iter3]] — sweep-005 audit (mesh ladder CONVERGED, h/d=1.6 unlocked; gap-dependence real: η(25nm)=0.899×η(50nm); record E/A −5.13e-5 J/m² = 41.7× S2 row, mesh-soft floor); QC_FLAGs benign (G8 flags the wrong row); scorer fixed (median 9.7%→11.7%, honest); v3 attempt 2 FAIL (data gap); sweep-006 pre-registered; sphere-plate bring-up started
- [[2026-07-12-t1-08-xu-chan-resolved]] — T1-08: "Xu/Chan 2021 ~500× vs PFA" resolved — actually Wang et al.; PFA-denominator artifact, NOT an S2 lever; claim-blocking flag cleared; best experiment-vs-SCUFF anchor found
- [[2026-07-12-iter2-propose]] — T1-05: sweep-005 pre-registered (mesh ladder primary + 25nm gap + λ/d=0.25 corner; h/d≥2.0 proven infeasible; PFA-ceiling assumption corrected; NOT launched)
- [[2026-07-11-poly-gamma-rsf]] — Task AB: Γ×rsf ridge map — optimal Γ RISES with compactness (≲1.6 → ≈1.7 near Buchdahl; Γ=1.6 wins at rsf≥0.8 are FD drift, killed at Ns=25/33); EOS gain grows −22.5% → −42%
- [[2026-07-11-aniso-shell]] — Task W: anisotropic TOV shell (P_t=P_r(1+λ)); λ=0 bit-identical to poly (dev 0.0); λ sweep: peak T00 −40% at λ=2, NEC slightly worse, ∫negE grows — first peak-vs-total trade
- [[2026-07-11-task-x-poly-search-ns41]] — Task X: warp_shell_poly intensity search (best NEC −2.96e40, Γ=1.84 interior optimum, box-45-clean) + Ns=41 insurance: 38-42% claim HOLDS (38.3%)
- [[2026-07-11-eos-floor]] — THE FLOOR MOVES: causal polytrope Γ≈1.7 lowers the TOV bound 38-42%, peak AND total together; D3 reframed
- [[2026-07-11-sweep002-design]] — sweep-002: infinite corrugated plates UNCOMPUTABLE in SCUFF (exact-0 bug class); validated ribbon-η protocol launched (~35 runs)
- [[2026-07-11-qi-searches]] — D2: duration channel buys ~4 orders (70.4→66.4); walls sharpen as pre-registered; still 66+ orders forbidden
- [[2026-07-11-compactness-map]] — D3: constant-density TOV route BOUNDED (37% peak reduction, saturates at Buchdahl; total neg. energy grows 27x)
- [[2026-07-10-box45-verdict]] — box-45 chain FAILS pre-registered CI; S3 downgraded to domain-qualified protocol result + small trend; paper v8
- [[2026-07-10-domain-clipping]] — falsifier fired: box-30 margins partly domain-clipping artifact; direction survives on box 45, magnitude shrinks; paper v7
- [[2026-07-10-offset-continuum]] — Task I: rigorous CI [+0.0048,+0.0106] excludes 0; 32/32 margins positive; S3 chain fully green
- [[2026-07-10-natario-results]] — Natário: worst on BOTH measures, first non-crossing pair (C2 → 4/5); Task G closed
- [[2026-07-10-t1-sweep]] — T1 sweep-001: 20 rows, all Lifshitz/analytic-validated (median 2.7%); surrogate retrained (1.8% interp)
- [[2026-07-10-qi-analysis]] — Ford-Roman QI gate: both S3 optima FORBIDDEN by ~1e70-1e73 as macroscopic semiclassical configs (PF-1997 quantified; F3)
- [[2026-07-10-bm-modified-time]] — BM modified-time family: isolated lapse knob WORSENS NEC (convex, min at A=1); search collapsed to stock Alcubierre
- [[2026-07-10-continuum-limit]] — continuum extrapolation: S3 margin +0.0068, CI [+0.0024,+0.0112] excludes 0 — verdict SURVIVES (8-pt; 6-pt was inconclusive)
- [[2026-07-10-tov-multiseed-td]] — TOV multi-seed (CV 4%, mass-flat in utility); S3 vs champion (3rd crossing); TD solve: S3-candidate margin UNCHANGED
- [[2026-07-10-tov-warpshell]] — smooth.m shim; native TOV WarpShell: mass now REDUCES NEC (BM mechanism reproduced); ranking unchanged
- [[2026-07-10-utility-objective]] — utility objective + multi-seed: per-m³ stock Lentz beats all Alcubierre variants; only stretched Lentz wins
- [[2026-07-10-family-search]] — 3 metric families searched; leaderboard: all below Lentz on common grid, all still violate NEC
- [[2026-07-10-t2-search-harness]] — ADR-001 ACTIVE; T2 CMA-ES harness built, first run (20 evals, 5.9 s/eval)
- [[2026-07-10-adr-001]] — ADR-001 drafted: recommends T2 primary / T1 background (accepted same day)
- [[2026-07-09-sprint0-r3-warpfactory]] — R3 Warp Factory energy conditions GREEN (Alcubierre 1.35% vs analytic; Lentz violations reproduced)
- [[2026-07-09-sprint0-r1-scuff]] — R1 SCUFF-EM numerical test GREEN (2.7% vs analytic)
- [[2026-07-09-sprint0-r2]] — R2 QuTiP squeezed vacuum GREEN (11/11)
- [[2026-07-09-bootstrap]] — Phase 0 + Phase 1 scaffold
