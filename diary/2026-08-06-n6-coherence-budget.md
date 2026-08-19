# 2026-08-06 — Q-8/N6: driven-cavity coherence budget (CPU-only)

## What ran
The first open question of the N5 report (§8): how many drive periods does
the sustained sub-baseline dip survive contact with a T = 0 Markovian bath,
as a function of Q? N5 had only read off the t → ∞ steady state. Extended
`scripts/t1_driven_redistribution.py` with a time-resolved damped
Floquet-vacuum evolution — closed-form, not integrated — plus 18 fast tests
(`surrogate/tests/test_n6_coherence_budget.py`) and five artifacts in
`data/artifacts/n6/`. Full story:
`data/research/agent_reports/theorist/2026-08-06-coherence-budget.md`.

## Answer
- **The law.** `rho_bar(t) = rho_ss + (rho_F − rho_ss) e^{−kappa t}`, so the
  dip is buried at `t_hold = ln(1+r)/kappa`, i.e.
  `n_hold = ln(1+r)·Q_d/(2 pi)` drive periods, with `r = |rho_F|/rho_ss`.
  Measured over four decades of Q (Q₁ = 1.6e3 … 2e7): every row within one
  drive period of the law; single-exponential residual ≤ 0.1 % of |rho_F|.
- **The correction factor is r, and at N5's geometry r = 0.0107.** So the
  hold is ~1 % of the coherence time, not ~1 coherence time — N5's "~Q drive
  cycles" reading was ~94× optimistic there. At Q₁ = 1600 (N5's lowest tested
  point) the law gives n_hold = 1: that is *why* "any loss buries it".
- **r is δ₀-independent exactly** (both rho_F and rho_ss are clean O(δ₀²) —
  you cannot buy coherence with drive power), weakly ω_d-dependent, strongly
  dependent on how sharply the drive is structured in space — which is the
  same axis the modulation bandwidth Ω_c controls. **±20 % on Ω_c moves r by
  ×25.** So: the law is the deliverable, r is a per-device number.
- **The heating is about WHICH vacuum the bath is in.** Swap the bare-vacuum
  dissipator for one equilibrated with the dressed (Floquet) vacuum and the
  dip never decays (residual 1.4e-10). No such bath exists outside a real
  cavity. Loss model barely matters: ohmic κ_n ∝ ω_n moves r by 0.4 %.
- **F3 CLEAN.** Applicable gates (physicality, ∫rho dx ≥ 0, and N5's Theorem
  T2 = the Floquet vacuum lower-bounds the period-averaged density) all pass:
  the bath can only raise the local density. Minkowski-form Flanagan
  diagnostic shows two crossings, both cross-background, neither a violation.

## Process notes (the part worth remembering)
1. **The F3 catch.** Iterating the damped period map naively — or handing it
   to `solve_discrete_lyapunov` — returns a NEGATIVE drive-heated floor below
   κT_d ≈ 1e-5, diverging as κ → 0 (−2.7e-3, then −9.0e-2). Read at face
   value: *"above Q ≈ 1e6 the lossy steady state itself sits below the
   Casimir baseline forever, deeper the better the cavity."* Unbounded
   sustained negative energy density — a bug, and it was. Root cause:
   rho = Tr(Q(V − 1/2)) with ‖Q‖ ~ 1.3e3, so V needs ~1e-9 ABSOLUTE accuracy,
   and the resonant (conjugate-pair) denominators of the accumulated sum
   amplify the propagator's 2e-10 symplectic residual by 1/(κT_d). Fix:
   project the lossless Floquet multipliers onto the unit circle (exact for a
   stable symplectic map; LAPACK returns exact conjugate pairs, so the
   resonant denominators become exactly 1 − e^{−κT_d}) and sum the geometric
   series in closed form. After that rho_ss is flat to 5 s.f. over four
   decades of κ. **Standing lesson: tolerance alone does not survive 1/(κT)
   compositions — enforce the conserved structure spectrally.**
2. **The second artifact.** N5's `outside_mask` guards the mirrors with a
   fixed 0.06 margin; for a narrow slab the reported "outside" minimum
   migrates to x = 0.08, inside the modulation-cutoff zone, where the SIGN of
   the drive-heated floor is set by Ω_c. Replaced with a bandwidth-aware
   guard (x ∈ [2π/Ω_c, 1 − 2π/Ω_c]). N5's own rows are unaffected — its
   minima are all in the bulk.
3. **Correction to N5 §5, found while doing F3 due diligence.** N5 reported
   the Minkowski-form Flanagan crossing "only at σ ≳ 15 L/c". That was
   measured on far-field probes. At the deepest-dip probe (the slab's
   near-field skirt) the instantaneous density swings to −4.48e-2, ~600× the
   period-average, and the diagnostic is crossed at σ ≈ 1 by ×2.1 —
   Q-independently. Tested as a bug first (N = 40/56/72 agree to 6 digits,
   M = 128/256 identical, DOP853 rtol 1e-12) and it reproduces N5's own
   far-field number to 0.7 % when re-run in the far field, so the two reports
   agree. Ruling unchanged and now sharper: the static Casimir baseline
   itself crosses the same Minkowski-form bound at σ = 1/π = 0.318 L/c,
   *before* either of our crossings — the comparison is against the wrong
   vacuum and carries no information about the drive.

## Handoffs
- **T2 mission arithmetic** now has a closed-form decoherence term
  (report §7): t_hold, n_hold, and the negative-energy-time budget
  `B ≈ rho_F²/(2 kappa rho_ss)`, linear in Q, quadratic in drive depth. The
  framing line: a driven cavity delivers a finite Q-linear budget; the same
  material sitting there statically delivers an unbounded one, 600–2400×
  deeper (N5 §4.2).
- **T1: nothing.** Already closed on magnitude by N5; now closed on duration
  too (~1e-18 s at a nm gap).
- Open, cheap if ever needed: Floquet–Lindblad dissipator (O(ω_d/ω₁) ~ 30 %
  on rho_ss), finite-T bath (r falls like 1/(1+2n̄)), and whether r ≤ e − 1
  (= "the hold never exceeds the coherence time") is a theorem — currently
  empirical, max measured r = 1.22.

Commit: engine + tests + report + artifacts + STATE/queue/diary.
Suite: 141 passed (fast, `-m "not slow"`); the 11 N5 tests pass unchanged
against the modified engine. No Docker touched.
