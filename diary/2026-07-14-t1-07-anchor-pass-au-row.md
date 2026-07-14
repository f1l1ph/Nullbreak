# 2026-07-14 — PEC anchor PASS, --row implemented, Au row launched

The auto-chain worked end to end: sweep-006 printed its COMPLETE
marker at 23:01Z, launch_anchor_after_sweep6.sh fired the PEC anchor
inside a minute, and 3.1 h later the verdict row landed in
sphereplate.jsonl. **PASS: dev vs raw PFA +12.4%, gate |dev| < 15%,
sign correct** — SCUFF magnitude below PFA, which is what the exact
PEC sphere–plate curve predicts (θ₁·d/R ≈ 7% at d/R = 0.05, the rest
is mesh residual). The sphere–plate family now has a validated PEC
control, which makes it a real cross-family holdout axis for the
surrogate — the first geometry we can score the model on that shares
NO mesh/BZ machinery with the corrugated-plate sweeps.

**The pass branch was pre-registered, so the session wrote itself:**
implement --row (dielectric). Three things had to exist that didn't:

1. **A closed slab.** SCUFF dielectrics can't use the open plate
   patch — geo_slab() is an OpenCASCADE Box, 1 µm thick (plenty:
   Au penetration depth c/ωp ≈ 22 nm), top face graded fine under
   the sphere, bottom/sides pushed coarse with a −8z term.
2. **A dielectric RAM budget.** Two surface currents per edge →
   3 unknowns/panel vs 1.5 PEC → 4× LU RAM at equal mesh. The PEC
   anchor mesh (4742 panels, 0.81 GB) would have needed ~3.2 GB —
   over the 3.7 GB box. Row knobs LC_FINE_ROW=0.55 / PLATE_HALF_ROW
   =2.5 bring it to 2482 panels / 7446 unknowns / **0.89 GB, OK**.
3. **A PFA reference that isn't PEC.** New T=0 Lifshitz E/A
   quadrature (GL-64² on rational-mapped ξ, κ) + the PFA z-integral.
   Self-test reproduces BOTH PEC closed forms to ~1e-12 (exponential
   GL convergence on the transformed integrand — verified, not
   luck). Au/PEC PFA ratio at d=1 µm: **0.93**, sensible for gold
   at a gap ≫ λ_p. eps(iξ) models mirror the sweep MATERIAL_BLOCKS
   exactly (Drude Au, Lorentz Si/SiO₂, all rad/s — the units trap
   stays inside scuff's MATERIAL blocks, already validated by the
   sweeps).

Band gate pre-registration: pass = dev vs Au-PFA ∈ (0, 0.25). Wider
than the PEC gate because the row mesh is deliberately coarser and
the Drude model adds its own few-%; same sign requirement (below PFA
magnitude, like the PEC control's +12.4%). Plus η_vs_PEC ∈ (0.2, 1),
expected ~0.9.

**Au row launched ~02:30Z** (setsid, log sphereplate-row-au.log,
est 4–8 h, container timeout 10 h). Queued as T1-07c. If it passes,
Si and SiO₂ are one command each. Sweep-006 audit (T1-09 remainder)
is pure Python and doesn't need the container — that's the next
session's opener, not blocked.

Meta: the gate-watcher pattern (detached setsid poller + monitor
that re-invokes on the verdict row OR any crash signature) is now
2-for-2 across sweep-006→anchor→row. Silence is not success; the
watcher aborts loudly if the upstream dies without its marker.
