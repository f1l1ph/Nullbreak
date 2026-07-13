# 2026-07-13 — sweep-005 audit, v3 attempt 2, iteration-3 propose

Big session: closed T1-06, failed a gate honestly, and pre-registered
the sweep that should un-fail it.

**The QC_FLAG "mystery" took ten minutes and was the gate working.**
Both flagged rows are the finer half of a G8 pair — the runner stamps
the flag on whichever row COMPLETES a ≥10%-deviating pair, so the flag
lands on the good ny16 row while semantically indicting its mesh-soft
ny8 partner. Every other axis is clean (ξ decay 4e-6, below-PFA, sane
walls, deviation in the known soft direction). Data usable, no re-run.
The lesson is about ergonomics, not physics: a gate whose flag lands on
the wrong row will get re-investigated every sweep — so the sweep-006
runner now writes `g8_expected_transition` on such rows at birth, and
the scorer classifies G8-pair flags as benign.

**Fixing the scorer made our numbers WORSE, which is why it matters.**
score_sweep005.py had been excluding QC_FLAG rows from scoring: the
beautiful Si mesh-shift-transfer hit (pred 15.398, measured 15.556,
1.0%) was missing, and the ny16 corner prediction had silently matched
ny8 truth (a row scored twice). Median went 9.7% → 11.7%, max 18.9% →
24.1%. The flattering version was the buggy one; the honest table also
has the better story — mechanistic hypotheses (mesh-shift transfer,
Richardson) score ~1% while the gap-blind v2 scores 10–24%.

**Mesh ladder: converged.** ny8→ny16→ny32 = 11.502→14.231→15.310,
+7.6% < 10% gate; the pre-registered Richardson p=2 estimate missed by
1.1%. h/d=1.6 is now trainable at ny≥16 (residual ~6–9%, biased low).
And the Si>Au ranking inversion survives convergence — real physics.

**Gap-transfer failed exactly the way that creates information:**
η(25nm)=0.899×η(50nm) at the trusted point, 0.720× at h/d=1.6 (ny8
pair). Gap-dependence is real and grows with depth. v2 has no gap
feature and now has a measured reason to need one.

**v3 attempt 2: FAIL, and I believe the fail.** 39-row pool (finest-ny
dedup, converged corners in, mesh-soft out), new gap + cubic features;
best form 4.05%/32.9% vs 2.22%/16%. The worst LOO rows are precisely
the n=1 and n=3 populations (single 25 nm row, three converged corner
rows across three materials) — LOO is testing data we don't have. No
feature can fix a count. Unblock criteria are now machine-readable in
the sweep-006 predictions JSON.

**Iteration-3 propose (sweep-006, pre-registered, NOT launched):**
11 rows, ~5.5–5.9 h, no ny32. 25 nm coverage (5 rows: L1 gap-form
discrimination at hod 0.5/1.3 — the lin and quad forms differ 4–7%
there; Si universality; the champion row converged at ny16 — if the
mesh-shift transfers, ~η=10.24 ⇒ E/A ≈ −6.35e-5 J/m², u ≈ −2540 J/m³,
51× S2 row), corner completion (SiO₂ + Si-λ/d=0.25 at ny16, incl. a
separability test that predicts 17.63 two independent ways), and the
λ/d=0.25 h/d=1.0 mesh row. Flats preloaded from sweep-005.

**Repo hygiene catches:** run_t1_sweep5.py imported SWEEP5_GRID from
the proposer I was rewriting — grid frozen into the runner (both
dry-runs green). And run_t1_sphereplate.py, T1-07's deliverable, was
sitting UNTRACKED in the workdir; its --row stage is docstring-only
(not implemented). Committed now; staged bring-up started with Docker
finally free: budget PASS (4742 panels, 0.81 GB), timing probe running
at session end — PEC anchor next if the probe verdict is sane.

F3 status: everything static, A5 ratios ≪ 1, no QI anomalies. The
absolute record now stands at 41.7× the S2 target row — internal-only,
mesh-soft floor, and the gap between "our simulation says" and "anyone
has independently validated" remains the honesty line we keep drawing.
