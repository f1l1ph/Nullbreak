---
tags: [diary, t1, sphere-plate]
date: 2026-07-14
---

# T1-07d — Si sphere–plate row PASS

Launched `run_t1_sphereplate.py --row Si` at 05:41Z (setsid, PID 665965),
verdict row landed 08:52Z. Wall 11,500 s (~3.2 h), same as Au.

Row `Si-sphereplate-R20.0d` (d = 1.0 µm, R/d = 20, mesh: sphere 2342 /
slab 140 panels, lc_fine 0.55, plate_half 2.5, slab_t 1.0 µm):

- E_scuff = −6.500e-21 J vs Si mat-PFA = −8.287e-21 J
- rel_dev_vs_pfa = **+21.6%**, inside the [0, 0.25] band — same sign and
  similar size as Au (+21.7%) and PEC (+12.4%): scuff below PFA magnitude,
  as expected for finite-plate + curvature corrections at R/d = 20.
- eta_vs_pec_anchor = **0.273**, inside (0.2, 1). Much lower than Au's
  0.831 — physical: Si is a dielectric (eps(0) = 11.9), a far weaker
  reflector than Au/PEC.

Gate fully clear; row marked DONE in TASK_QUEUE.md. SiO₂ row (T1-07e
pattern) is the remaining dielectric; same one-command dispatch. One
container rule respected throughout — no other Docker work ran.
