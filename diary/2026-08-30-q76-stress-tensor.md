---
tags: [diary, t1, t2, casimir, stress-tensor, nec, qi, q-76]
date: 2026-08-30
---

# 2026-08-30 — Q-76: the full Casimir stress tensor, and what it collapses to

The brief asked for ρ, p_∥, p_z at four gaps for the flat Ir pair and the N8
floor stack, with bands. The supply-side machinery for that already existed
(Q-18 built the pressure route; the 2026-08-29 P1 pair of reports published
the 0.7 nm rows), so the honest scope was: the three gaps and the record path
nobody had run, the error bars nobody had propagated, and whatever the
extended table turned out to say. CPU-only, no Docker, ~2 h.

**The table collapses to one number per row, and that is the result.**
Tracelessness of the source-free EM field in the vacuum gap fixes p_∥ from ρ
and p_z, so the entire 24-row supply tensor is a function of the anisotropy
η = p_z/ρ alone:

    rho + p_z    = (1 + eta) rho
    rho + p_par  = (3 - eta) rho / 2

Measured η = 1.93–2.50 everywhere, always below PEC's 3. The second identity
is the one worth remembering: **the in-plane NEC deficit is exactly
proportional to the distance from the perfect-mirror limit.** For PEC mirrors
ρ + p_∥ = 0 — the Casimir vacuum *saturates* NEC transversally and violates it
only along the plate normal. The in-plane violation we measure exists solely
because iridium is not a perfect conductor.

**Two corrections to the dispatch, per the verify-brief habit.** First, the
brief's PEC limit ("p_z = −3ρ and p_∥ = ρ") is the inverted pressure
convention. Same tensor, opposite sign on p — but read literally with ρ < 0 it
claims ρ + p_∥ = 2ρ < 0, an in-plane NEC violation the PEC vacuum does not
have. That is now a pinned test, not a footnote. Second, "N8 = Ir/0.7/vac/0.52"
is the 0.7 nm row only: t\* is re-optimised at every gap, and each path (local
vs record) has its own. I pinned the full-precision t\* table against the
committed N8 artifact so the next person cannot inherit a rounding.

**Three things I did not expect to find.**

1. *Tunneling reshapes the tensor, it does not only shave it.* The N3b
   junction transmission is 7e−52 / 1.6e−13 / 7.2e−6 / 2.5e−4 at
   5 / 2.5 / 1 / 0.7 nm — so above 1 nm the record path is pure SRM and its
   stress tensor is the local one to ~1 %. At 0.7 nm the junction switches on
   and η drops **19 %**, 2.387 → 1.929, because tunneling suppression grows as
   the gap closes and therefore flattens d|E|/ds. The floor cell is the least
   PEC-like configuration in the table.

2. *And that is the good direction.* Scoring every row against the frozen
   closed-form traceless ceiling (max at η\* = 5/3) inverts the naive picture:
   an **ideal PEC mirror is the worst-shaped Casimir source** (96.23 % of
   ceiling) and the tunneling-softened N8 record cell is the best (99.67 %).
   I had written the opposite in the first draft of the report — "squeezing
   the gap buys magnitude but loses shape" — and only caught it because I
   computed cos θ(η) for all twelve rows instead of arguing from η → 2 being
   "further from ideal". Closing the gap improves magnitude *and* shape; there
   is no trade-off on this axis. It is also the mechanism behind the frozen
   "tunneling HELPS the cosine (+0.011534)" finding, which until now was an
   observation without a why. The headroom is still 0.33 % of a cosine, so
   the frozen "shape axis is saturated" verdict stands — now with a reason.

3. *The QI yardstick has an exact calibration.* For an ideal PEC gap,

       |rho_QI(s/c)| / |rho_PEC| = 2160/(32 pi^4) = 67.5/pi^4 = 0.69296

   is a **pure number** — ħ, c and s all cancel. So the ideal Casimir vacuum
   sits 1.4431× *above* the naive crossing-time Ford–Roman ceiling at every
   separation. That is a property of the yardstick, not a violation: the τ⁻⁴
   bound is an inertial-worldline Minkowski-vacuum statement, and the bound
   that actually applies to a static Casimir configuration is the
   spatial/difference QEI (Fewster & Eveson 1998). It is worth having because
   it turns "×31 below the ceiling" into a statement with a known reference
   point, and it explains STATE's own cτ = 2.13 nm anchor from first
   principles (reproduced to 5.5e−4).

**F3.** The gate fires on all twelve rows — every NEC minimum is negative, on
the normal axis, in every configuration. Raised, then discharged three ways:
the PEC analytic limit comes back to 1.1e−5 (Brown & Maclay 1969: textbook,
and it is this repo's own ground truth that Casimir negative energy exists);
the frozen N8 floor reproduces bit-for-bit (ρ_cell = −1.4559003265700039e7,
dev 0.00e+00 — a bug big enough to fake a NEC minimum would not leave the
energy invariant to sixteen digits); and every row is QI-compliant on its own
light-crossing time by ×5.8 to ×49.

**Bands, since that was half the ask.** Numerical: 5e−6 for the pair, where
the *direct* Lifshitz pressure integral inherits the energy's convergence —
that is the concrete sense in which "pressure is better converged", and the
finite-difference cross-check sits an order worse at 5.1e−5. The stack has no
direct pressure route through the TMM, so it runs on a finite difference and
lands at 7e−4…5e−3; the worst number in the whole table is 1.5e−2 on ρ + p_∥
at 5 nm, purely because that combination is a difference against η = 3 and
5 nm is the row closest to it. The band that matters, though, is the material
one: the audit-grade Ir ε spines move ρ by ×0.94–1.24 but move **η by ≤1.6 %**.
Shape statements are model-robust; magnitude statements carry the ±0.1411
band. Any future crossing audit should be built on the ratios wherever it has
the choice.

**Nothing superseded.** Q-18/P1's 0.7 nm rows are reproduced (dev 0.0), the
32.3-order magnitude gap and the √3/2 shape ceiling are untouched, and
12.6356 / ±0.1411 / 15.24 are unchanged. 40 gates, 27 test pins, fast suite
160 passed. Feeds Q-77 (demand-triple vs Ford–Roman crossing audit), which now
has a supply-side EOS with error bars to cross against.
