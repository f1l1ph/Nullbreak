# 2026-08-26 — Q-33: M-03 corrected re-run designed, pre-registered, queued (Q-32)

**Verdict first: the corrected M-03 floor-cell run is fully designed, its
predictions are frozen, and the runner is armed and self-gated for the
2026-09-06 container window. Nothing ran today — S1-C3 (08-27) and S1-B
(through 09-05) own the box per Q-29.**

What the run is: the N8 floor cell ([Ir t\* = 0.5203 nm | vacuum 0.7 nm])
in scuff-cas3D with both Q-28 root-cause fixes. The v1 run failed its
grades because (rank 1) GL-10 put one ξ node under the whole integrand at
sub-nm gaps and (rank 2) SCUFF charges each two-SURFACE film its own
interface–interface energy E_self that the TMM reference omits. The v2
amendment fixed only the quadrature — Q-28 pre-registered that it would
fail worse (6.23 vs 0.979) — so v3 supersedes it.

Design choice worth remembering: the two fixes are implemented as
**independent routes to the same physics**. FIX 1 corrects the reference
(+2·E_self = ×6.372 on the film row); FIX 2 changes the observable — the
same film geometry at 0.7 and 7.0 nm with period, mesh and ξ grid frozen,
so the self terms cancel exactly in the difference (identity pinned to
4e-15) and φ is measured with no 6.4× subtraction to trust. The film
verdict requires BOTH; a lone miss attributes to its pre-named suspect
(far-row BZ regime for FIX 2 — gap/L = 5 is outside the reconstruction's
validated regime and CC-9 overweights the residual interaction ~22×, which
is charged in the frozen center; the E_self model for FIX 1). That rule is
frozen now precisely so nobody argues it after the numbers land.

Also pre-registered: the Q-19 BZ-order trend (CC-9 → 11 → 13 on the flat
row; model says CC-13 is converged), and the prompt corrections made on
the frozen record per verify-briefs — the dispatch's "5 nm Ir period per
fab rule" would have verified the wrong object (the floor cell is the
0.52/0.7 nm geometry; 5 nm is the buildable rule), and its "1e4–1e12
rad/s" ξ spec was garbled.

Deliverables: `docs/t1-m03-scuff-corrected-design.md` (frozen),
`scripts/t1_m03_corrected_calc.py` (7 pins PASS),
`data/artifacts/m03_scuff_corrected/prereg_calc.json`, `--set v3` in
`scripts/t1_m03_scuff.py` (window gate refuses pre-09-06 and any live
pidfile). Fast suite 294 passed. Queue: Q-33 → DONE, Q-32 → QUEUED with
the dispatch command inline.

If v3 passes, M-03's substance closes and the "certified 12.64 under
review" rider lifts. If the film routes both fail, the floor cell is
demoted and Filip gets options. Either way the answer is decided by
numbers frozen before the run — which is the whole lesson of v1.
