---
tags: [diary, t1, p2, q39, feibelman, d-parameters, iridium, literature, f3]
date: 2026-08-29
---

# 2026-08-29 — d⊥(iξ) for iridium, frequency by frequency

Task via Mike: (1) sweep the Feibelman d-parameter literature 1992–2025 for
Au, Ir and W, noting which sources give data usable at imaginary frequency;
(2) extend `scripts/t1_q39_dparam_palette.py` to recover **per-ξ** d_Ir(iξ)
on ξ ∈ {1…35} eV from tabulated ε or closed-form models, keeping the
palette-uniform pathway intact; (3) report against the uniform d value.
CPU-only, no Docker.

## Headline

**The ±1 Å palette assumption is conservative for iridium by ×1.8–×25 at
every ξ on the band, and that is now backed by a curve computed from
iridium's own tabulated ε(iξ) rather than a swept free amplitude.** Central
12.64 / buildable 15.24 untouched; the committed palette artifact is
byte-identical after a full re-run.

Energy-equivalent uniform amplitude at the 0.7 nm floor gap: HDM native
−0.553 Å, LRA-jellium@1 Å −0.347 Å (P2's row, reproduced), LRA + ε_b,Ir
−0.335 Å, SRM-on-tabulated-ε −0.041 Å. All spill-IN (floor gets worse, not
better) at every ξ from 1 to 35 eV. The published Ag(100)/Ag(111) curves
bracket them (−0.13 / −0.30 Å).

## Three things worth remembering

1. **Restoring iridium's real interband background into the LRA changed
   almost nothing — a null result worth having.** Mortensen 2021 Eq. (16a)
   (the ε₊ ≠ 1 generalisation) continued to iξ agrees with the repo's Eq.
   (12a) baseline to −6.9 %…+13.4 % over the band, crossing at ≈18.5 eV.
   Algebraic near-cancellation between C⊥ = 1/[1+(ε_b−1)y²] and
   (1+ε_b y²)/(1+y²). Pin R1 verifies Eq. (16a)|ε_b=1,γ=0 ≡ `dperp_lra` to
   **3.4e-17 nm** — extension of the convention, not a fork.
2. **You can extract d⊥(iξ) from the repo's own SRM machinery, and it
   validates.** Invert the P2 local-shift relation on `srm_r_coeffs` in the
   nonretarded window: d⊥^SRM = −0.067 Å (1 eV) → −0.012 Å (35 eV). Feeding
   it back through `E_flat_dpar` reproduces `E_srm_ir(0.7)` to **0.15 %** and
   `srm_shift_nm(0.7)` to +8.3 % (pins R3/R3b). So the nonlocal correction
   the floor already charges *is* a d-parameter effect — and it is tiny.
   Trap: the literal k → 0 limit gives **zero** (the SRM correction is O(k²)
   there); the d-parameter lives in ξ/c ≪ k ≪ q_s = ω_p/β.
3. **Third sighting of "iridium is hard to short".** With ε_b forced to 1 the
   same extraction gives −0.780 Å ≈ the bare hydrodynamic −0.784 Å. Ir's
   ε_b(0) = 76 suppresses it **×11.8**. Same mechanism as tunneling-verify
   (junction channel) and Q-51/Q-52 (overlayer channel), now in the
   surface-response channel. Corollary: P2's dispersive tightening is even
   more Ir-specific than Q-39 said — Au keeps far more of its response.

## Literature

**No Feibelman d-parameter exists for iridium or tungsten, or for any 5d
metal — re-confirmed on a fresh 2026 sweep.** The 2026 theory papers are
formalism (Zolla arXiv:2605.15716 curvature generalisation; JPCC 2024 Maxwell
solver; Ye arXiv:2406.01310), not materials. Figshare 13772371 still HTTP 403
three ways.

Two genuinely NEW usable-at-iξ sources the repo did not have:

* **Zhang & Ding, PRL 134, 146901 (2025), SI Table S1** — KK-consistent
  modified-Lorentz fits to d⊥(ω) for Ag(100), Ag(111) and Na. Continue
  ω → iξ in closed form: `d⊥(iξ) = Σ_j (f_j + γ'_j ξ)/(ω_j² + ξ(ξ+γ_j))`,
  manifestly real. **The only published d⊥(iξ) curves for real metals.** P2
  cited this paper only for its C_σ constants.
* **Persson & Apell PRB 27, 6058 (1983) / Persson & Zaremba PRB 30, 5669
  (1984)** — the universal low-ω form d⊥(ω) ≃ ζ + i(ω/ω_p)ξ_c, hence
  d⊥(iξ) = ζ − ξ_c(ξ/ω_p). Jellium r_s = 3 values ζ ≈ 0.8 Å, ξ_c ≈ 0.3 Å
  (quoted by Gonçalves et al., Nat. Commun. 12, 3271 (2021)). Ir's fitted
  conduction gas is **r_s = 3.02**, so this is *the* jellium row for iridium
  — and it says spill-OUT, opposite to every screened estimate. Carried as
  the residual sign risk, not a prediction.

Correction of record: the arXiv reference list of arXiv:2008.07613 misprints
Persson & Zaremba as PRB **40**; correct is **PRB 30, 5669 (1984)**, erratum
PRB 32, 6916 (1985).

Also flagged: **Shelden & Munday, arXiv:2601.10118 (2026)** reconstructs ε(ω)
over 7 decades from a single Casimir force curve — a published route to the
same ε our RIG-Q31-B STEM-EELS ask exists to obtain. Worth reading before
funding metrology.

## Consequence for the P2 sub-nm work

On the record path (worst-variant tunneling recharged), the reflection-plane
half-width in orders: rigid ±0.1 nm → ±0.307; palette const 1 Å → ±0.253;
**M1 LRA (P2's row, reproduces the committed artifact bit-for-bit) → ±0.089**;
M2 (ε_b-corrected) → ±0.086; M4 (tabulated-ε) → ±0.010. Both
material-informed rows sit *inside* P2's — the P2 dispersive band is not
optimistic. And δ_eq is flat in gap (0.0288 → 0.0353 nm over 0.7 → 5 nm), so
it **very nearly cancels in every sub-nm ratio**: this systematic is not what
limits the sub-0.7 axis. Granularity still is.

## Process

* Palette pathway untouched; `--perxi` writes its own artifact
  `data/artifacts/q39/ir_dperp_per_xi.json`. First run had a bug — `--json`
  with its default const path clobbered the committed
  `d_parameter_palette.json`. Caught by `git status`, restored with
  `git checkout`, and the branch now refuses to write the palette artifact
  from the per-ξ path. **Lesson: `argparse` `nargs="?" const=<committed
  path>` is a footgun in any script that also has a second output.**
* `--check` now 17 pins (Q0–Q9 unchanged + R1–R7), PASS ~19 s. Fast suite
  109 passed, 3 deselected.
* F1–F4 clean: static T = 0 throughout, no sampling function, no QI claim.
  R6 is the explicit F3 direction gate. The one |E|-increasing row (M5,
  unscreened jellium spill-out) is a sign-risk marker, **not headroom**.

Report: `data/research/agent_reports/theorist/2026-08-29-p2-ir-dparam.md`.
