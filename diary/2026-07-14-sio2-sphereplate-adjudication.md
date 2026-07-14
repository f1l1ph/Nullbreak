# 2026-07-14 — T1-07e SiO₂ sphere–plate: physics pass, gate misconfigured

## What happened
Launched the SiO₂ sphere–plate row (T1-07e) at ~08:55Z under `setsid`
(PID 676667), same mesh/gate as the Au and Si rows. Row landed at 12:04Z
(wall 11,091.6 s ≈ 3.1 h, in family with Au 11,464 s / Si 11,500 s).

Result row `SiO2-sphereplate-R20.0d`:
- E_scuff = −2.198e-21 J, E_pfa_mat = −2.803e-21 J
- rel_dev_vs_pfa = +21.575% → IN the [0, 0.25] band ✓
- eta_vs_pec_anchor = 0.09218 → OUTSIDE (0.2, 1) ✗ → `"pass": false`

I had pre-flagged exactly this edge at launch: SiO₂ is the weakest
reflector of the family, and an eta below 0.2 would need a physics
judgment call, not a silent pass.

## Adjudication: the RESULT is correct; the BAND was wrong

Three independent quantitative checks (all pure Python, no containers):

1. **Lifshitz-PFA predicts it.** Using the runner's own eps model
   (SiO₂ two-oscillator, eps(0)=3.80) at d_sim=1 µm: eta_pfa =
   E_pfa_mat/E_pfa_PEC = 0.1029; the plate-plate Lifshitz ratio
   SiO₂/PEC at 1 µm is 0.0932 ≈ the measured 0.0922. At micron gaps
   the retarded regime suppresses weak dielectrics hard — eta ~0.1 is
   the *expected* number for eps(0)≈3.8.
2. **The double ratio is material-independent.** q = eta_scuff/eta_pfa
   = (1−dev_mat)/(1−dev_PEC): Au 0.8940, Si 0.8957, SiO₂ 0.8956 —
   identical to 0.2%. SCUFF returns exactly the Lifshitz-PFA prediction
   times ONE universal sphere-plate geometric correction factor. A
   numerical failure would not conspire to reproduce this across three
   materials spanning a 9× eta range.
3. **Born reflectivity scaling.** From the passing Si row:
   eta(SiO₂) ≈ eta(Si) × r₀²(SiO₂)/r₀²(Si) = 0.273 × 0.1036/0.3026 =
   0.0934 vs measured 0.0922 (1.3% off).

The (0.2, 1) eta band was conductor intuition (set when Au's 0.83 was
the only dielectric data point); Si (eps(0)=11.9) cleared it at 0.273
only because silicon is a strong dielectric. The band encoded an
assumption, not physics.

## Fix
`scripts/run_t1_sphereplate.py` eta gate is now PFA-anchored:
`0.75 < eta/eta_pfa < 1.0`, with `eta_pfa_lifshitz` and
`eta_over_eta_pfa` recorded in each row. Replayed all four rows through
the corrected gate: PEC/Au/Si/SiO₂ all PASS (q = 0.894–0.896).
NO rerun was performed (zero Docker); `sphereplate.jsonl` keeps the
historical `"pass": false` as the raw record — the adjudication lives
in TASK_QUEUE.md, STATE.md, SHARED_MEMORY.md, and here.

## Outcome
**Sphere–plate validation family COMPLETE.** SCUFF-EM validated against
Lifshitz-PFA across PEC (+12.4%), Au (+21.7%), Si (+21.6%),
SiO₂ (+21.6%); the dielectric eta ladder 0.831 / 0.273 / 0.092 tracks
eps(0) quantitatively. This closes T1-07 (a–e).

## Lesson
Fixed acceptance bands calibrated on one material class silently encode
that class's physics. Gates on *ratios to a first-principles reference*
(here Lifshitz-PFA) transfer across materials; gates on absolute
heuristic bands do not. Same genus as the "N× vs PFA" denominator
lesson from T1-08 — always ask what the reference theory itself
predicts before judging a number anomalous.

## F3/QI
Static Casimir configuration, negative energy of the expected Lifshitz
magnitude — no QI relevance, no anomalies. Firewall clean.
