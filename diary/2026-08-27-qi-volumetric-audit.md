---
date: 2026-08-27
tags: [t1, n8, casimir, nec, wec, dec, energy-conditions, f3]
type: diary
---

# 2026-08-27 — auditing a stress tensor that isn't in the file

The brief described "volumetric stress-energy (T_μν) data on a radial grid".
The file has neither. `data/artifacts/n8/t1_floor_volumetric.json` is a 2-D
design table — gap × film thickness, 4 × 18 — holding scalar energy densities
and nothing else. There is no `p_z`, no `p_par`, no tensor component anywhere
in it, and no radius. I checked the full key list before writing a line of
audit code, which is the only reason I didn't spend an hour parsing fields
that don't exist. The radial NEC object the brief was probably remembering is
the T2 one from Q-42, a different track answering a different question.

That turns the task from "read and grade" into "reconstruct and grade", which
is more interesting and more dangerous. If I compute the pressures myself and
then audit them against themselves, I've built an elaborate tautology. So the
pressure came from `scripts/t1_stress_tensor.py` — Q-18's machinery, already
frozen in the repo — and then I pinned my p_z against the *committed* Q-18
artifact at nine points. All nine came back `dev 0.00e+00`. That is not an
independent verification of the physics, and the report says so plainly; it
is a guarantee that this audit isn't quietly running a second, divergent
pressure model next to the one the record is built on.

The sign convention is the trap. The artifact stores ρ as a **positive
magnitude** — `u_tun`, `rho_kg_m3`, all of them. The headline 1.4559003e7 is
|ρ|, and the physical energy density is minus that. Take the stored number at
face value and you have the sign of the entire project backwards. Worth
writing down in three places, which I did.

Two numbers came out looking like findings and both were mundane.

The first: the deepest ρ_cell on the grid is 9.52 % *deeper* than the record.
For about a minute that reads as a better floor. It isn't — it's a
`proximity` row, whose energy is correction-naive, and 1/0.9131 is exactly
the SRM-plus-tunneling charge the record applies and that block doesn't. The
record is right. The reason I trust the reconstruction is that this ratio
came out equal to the correction factor to four digits without being asked
to.

The second: |ρ| over the Ford–Roman bound at τ = 2s/c reaches 2.74. Greater
than one. F3 says treat that as a bug first, so I did, and it survives —
because it isn't a bound that applies. A PEC cavity exceeds the same
Minkowski-vacuum inequality by 512π⁴/2160 = 23.09 at *every* gap,
independent of s, which I put in the script so the diagnostic can't be
misread by whoever runs it next. Taken literally at τ → ∞ that inequality
forbids all static negative energy, which every Casimir cavity in the
literature refutes. The bound that actually bites here is the PEC envelope,
and every one of the 87 points sits 8×–105× below it.

The real deliverable is boring in the best way: 87 out of 87 points violate
WEC, NEC-z, NEC-∥, ρ+p_∥+p_z, and DEC. Every one. If a single point had
*satisfied* them I'd have a bug, because a Casimir gap that doesn't carry
negative energy isn't a Casimir gap. η_local lands in [2.049, 2.672] across
the whole grid and rises with s — bracketed by the van der Waals limit below
and PEC above, retardation switching on exactly where m03-forensics said it
does. Nobody asked for that check; it's the one that convinced me the
reconstruction is sound.

And the number that keeps the whole thing honest: with the iridium film's
rest energy included, the net energy density is **positive at every point, by
13.63 to 17.39 orders**. The floor cell is −1.4559e7 J/m³ of field sitting
inside +8.6453e20 J/m³ of metal. I didn't set out to reproduce the record's
13.8-order component-not-net rider, but it fell out of the arithmetic at
13.77, which is a pleasant way to find out you've got the conventions right.

One thing I did on principle: a gate battery that cannot fail is decoration.
So I injected five faults into copies of the artifact — inflated `supp_tun`,
`phi` above 1, a record u nudged by 1e-3, ρ scaled ×200 to beat PEC, a
corrupted `srm_ratio` — and each fires the gate it's supposed to and exits 1.
The clean artifact exits 0. I also caught one of my own bugs this way: the
grid-wide `E_local` pin crashed because the worst deviation over all 72 rows
was *exactly* zero, so my "worst row" variable was never assigned. A bit-exact
result breaking the code that checks for bit-exactness is a good joke on me.

Nothing moved. 12.64 central, 15.24 buildable, untouched. 3-D BEM
verification of the floor cell is still open, and this audit doesn't touch
that — it grades the artifact's internal consistency, not its correspondence
to a solver.
