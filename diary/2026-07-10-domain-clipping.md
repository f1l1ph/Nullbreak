---
tags: [diary, ignition, s3, falsifier]
type: diary
status: active
date: 2026-07-10
---

# Diary — 2026-07-10 (late): domain-clipping falsifier — direction survives, magnitude does not

Task K's "wider bounds" intent triggered a boundary audit that found ALL
Lentz-family configs at scale 5 severely clipped on box 30 (|g01| ~ 2v AT
the box faces; champion y-extent 26.5 m vs 15 m half-width — more clipped
than stock). Threat: the champion's advantage could be "push violating
lobes off the grid" — invisible to BOTH the continuum extrapolation
(clipping is Ns-independent) and the offset averaging (sub-cell).

Decisive test (box 45, matched dx): margins +0.01013 / +0.00304 vs box-30's
+0.01499 / +0.01364. **Verdict direction SURVIVES on the unclipped domain;
magnitude drops (4.5× at fine dx)** — a material fraction of the box-30
margin was domain artifact. +0.003 at fine dx is within ~1.5σ of measured
alignment noise → the rigorous UNCLIPPED chain (offset + continuum on box
45) is now the required work, plus a re-search (the box-30 optimizer partly
optimized INTO the clip: both size params at bounds).

Paper revised same hour (v7): abstract qualified, gate-5 section added,
falsifiability inventory records a falsifier that partially fired and was
honored. **This changes what Filip's S3 ruling is about**: the box-30
rigorous chain stands as a protocol result; the continuum-physics-flavored
claim needs the box-45 program first.

Task K disposition: literal command = deterministic replay of Task A
(refused, zero information); its intent (wider bounds) is blocked pending
the box-45 protocol — the space is over-filled, not under-explored.

Next compute (recommend before outreach): box-45 re-search (seeds ×
150 evals) + offset-averaged continuum on box 45. ~1 day of solver time.
