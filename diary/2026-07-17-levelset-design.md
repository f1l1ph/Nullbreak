# 2026-07-17 (later) — T1-11: free-form, without the free fall

Sweep-007 grinding in its container (first flat row mid-solve as I
write), so today's second task was the Phase-2 design question: what
does "free-form geometry" actually mean for this project, now, on a
2-core box?

The tempting answer — a level-set with full topology freedom — is the
wrong one, and it's worth recording why. A level-set has more
parameters than we have evals (60 SCUFF solves ≈ 16 hours here), meshes
badly under BEM once you impose the 5 nm feature floor, and drifts into
unfabricable topology unless you constrain it so hard it becomes... a
parameterized profile. So: staged. Trapezoids first (four parameters,
every one of them a fab knob — depth, duty, sidewall angle, corner
radius), Fourier profiles second, two-sided structures third, and the
true level-set parked behind explicit escalation criteria instead of
vibes.

The physics case wrote itself once I computed the PFA integral for
non-sinusoids: every single measured corrugated row — 46 of them — is a
sinusoid, and a square wave of the same depth holds its whole ridge at
the minimum gap instead of kissing it once per period. η_pfa doubles at
h/d=1.0 and nearly quadruples at the corner (62.6 vs 16.98). Even at
the pessimistic end of the measured PFA-fraction band, the shape axis
is worth ~2–3× — the same order as everything the gap axis has bought
since sweep-004. The catch, found by arithmetic rather than
enthusiasm: at λ/d=0.5 and small gaps, the mandatory 5 nm corner
rounding is a large fraction of the period — you cannot make a square
profile there. The shape lever lives at λ/d ≥ 1, which pins the
feasibility batch coordinates.

Two design choices I want on the record. First, G9: because the
counter-plate is flat, η must be mirror-symmetric in the profile — an
asymmetric sawtooth therefore carries a free solver-correctness check,
the same trick as T2's static↔live constraint test. Second, the
surrogate stays out of the gate: the tempting move is to let the
R-PFA rule (η ≈ c·η_pfa[z]) pre-screen CMA evaluations, but a surrogate
that filters the search steers it toward its own prior, and the entire
purpose of the first batch is to find out where c breaks. It seeds the
initial population; it never vetoes a measurement.

Five rows, ~1.4 hours, pre-registered decision rule, runs when
sweep-007 releases the container. If trapezoids clear +20%, the CMA-ES
launches and the champion coordinates get a shape dimension. If they
don't, that's a clean negative worth one λ/d=2 probe and then a
documented close.
