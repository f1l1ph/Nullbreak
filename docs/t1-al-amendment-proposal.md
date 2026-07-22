---
tags: [foundry, t1, materials, proposal]
type: proposal
date: 2026-07-22
---

# T1 materials amendment proposal: add bare/oxidized aluminum

**Status: PROPOSAL ONLY.** Nothing in this document changes the
`{Au, Si, SiO2}` materials constraint in CLAUDE.md or any script. No
Docker/SCUFF-EM containers were run for this doc — every number below
is pure-Python Lifshitz-formula arithmetic (CPU-only, throwaway script,
not committed). This is Filip's decision to make.

**Context:** `docs/t1-weyl-casimir-literature.md` found no exotic
(gyrotropic/nonreciprocal/hyperbolic) material that survives SCUFF-EM's
scalar-ε physics and beats gold. The one candidate that *is* scalar,
reciprocal, and boring — bare aluminum's higher plasma frequency — was
flagged there as compromised by native oxide, un-quantified. This doc
quantifies it.

---

## 1. The case: proposed aluminum Drude parameters

**Source:** Ordal, M. A., Bell, R. J., Alexander, R. W., Long, L. L., &
Querry, M. R. (1985). "Optical properties of fourteen metals in the
infrared and far infrared: Al, Co, Cu, Au, Fe, Pb, Mo, Ni, Pd, Pt, Ag,
Ti, V, and W." *Applied Optics* 24, 4493–4499.
https://opg.optica.org/ao/abstract.cfm?uri=ao-24-24-4493 — the standard
handbook reference for IR Drude parameters of elemental metals (same
class of source as the Lambrecht–Reynaud Au parameters already used in
`scripts/run_t1_sweep.py`).

Ordal et al. report for Al: ħω_p = 14.75 eV, ħγ = 81.8 meV. Converting
via ω = E/ħ (ħ = 6.582×10⁻¹⁶ eV·s):

- ω_p = 14.75 / 6.582e-16 = **2.241×10¹⁶ rad/s**
- γ = 0.0818 / 6.582e-16 = **1.243×10¹⁴ rad/s**

This matches the task's ballpark values (ω_p ≈ 2.24×10¹⁶ rad/s,
γ ≈ 1.22×10¹⁴ rad/s) to within 2% — verified independently from a
primary handbook source rather than taken on faith. **These are the
values used for every number below.**

### Proposed `eps_al(xi)` (Python, analogous to `eps_au` in `scripts/lifshitz_ref.py`)

```python
def eps_al(xi):
    """PROPOSED, NOT APPLIED. Ordal et al. 1985 (Appl. Opt. 24, 4493)."""
    wp, g = 2.241e16, 1.243e14
    return 1 + wp**2 / (xi * (xi + g))
```

(Byte-for-byte the same functional form as `eps_au`, just with Al's
ω_p/γ — no new physics, no new solver capability required.)

### Proposed MATERIAL block (analogous to `MATERIAL_BLOCKS["Au"]` in `scripts/run_t1_sweep.py`)

```
"Al": """MATERIAL ALUMINUM
    wp = 2.241e16;      # 14.75 eV Drude plasma frequency, rad/s (Ordal 1985)
    gamma = 1.243e14;   # 81.8 meV damping, rad/s
    Eps(w) = 1 - wp^2/(w*(w+i*gamma));
ENDMATERIAL""",
```

with `MATERIAL_NAMES["Al"] = "Aluminum"`. This is a **proposed diff**,
not applied — `scripts/run_t1_sweep.py`'s `MATERIAL_BLOCKS` dict and
the `{Au, Si, SiO2}` materials constraint are unchanged pending Filip's
ruling.

---

## 2. The quantitative prize: bare Al vs bare Au (Lifshitz, exact-formula)

Computed with the exact zero-temperature Lifshitz formula
(`scripts/lifshitz_ref.py`'s `lifshitz_E_per_A`, same GL quadrature
already validated against SCUFF-EM to 0.2–8% on this repo's sweeps),
feeding it the proposed `eps_al` above and the existing `eps_au`.
Sanity check: t_ox→0 limit of the coated-stack machinery below
reproduces this bare-Al number to 0.01% (below).

| gap | E/A (Al) | E/A (Au) | **Al/Au ratio** | Al/PEC | Au/PEC |
|---|---|---|---|---|---|
| 10 nm | −7.041e-5 J/m² | −4.746e-5 J/m² | **1.484** | 0.163 | 0.110 |
| 25 nm | −8.656e-6 J/m² | −6.203e-6 J/m² | **1.395** | 0.312 | 0.224 |
| 50 nm | −1.619e-6 J/m² | −1.233e-6 J/m² | **1.314** | 0.467 | 0.356 |

**Bare aluminum beats bare gold by 31–48% at our target gaps**, larger
at smaller gaps (consistent with Al's higher ω_p pushing it closer to
the ideal-metal ceiling in the ξ range that dominates at short
separation). This is a genuine, honest, on-paper prize — not
extraordinary (it's boring metallurgy, exactly as the literature review
called it), but real and larger than most of the geometry-search gains
logged this sprint took multiple search iterations to find.

---

## 3. The oxide problem: realistic (both-plates-oxidized) case

Aluminum forms a self-limiting native oxide (Al₂O₃) on exposure to air;
the literature review cited ~5 nm as a typical native-oxide figure (EPL
2019, "Reduction of the Casimir force in Al due to oxidation"). Modeled
here as **SiO2** using the existing `eps_sio2` from `lifshitz_ref.py` —
**explicit approximation**: Al₂O₃ is not SiO₂, but both are
wide-gap, weakly-dispersive oxide dielectrics with eps(0) in the
3.8–3.9 range (Al₂O₃ eps(0)≈9–10 actually runs a bit *higher* than
SiO₂'s 3.80, so if anything this SiO₂ stand-in *understates* the real
oxide's reflectivity penalty — a conservative-for-Al approximation, not
a favorable one).

Both plates are coated symmetrically (physically correct — both real
Al surfaces oxidize). `scripts/lifshitz_multilayer.py`'s
`lifshitz_coated_E_per_A` only coats one side (upper plate bare,
lower plate coated) — its own docstring and API. For the symmetric
two-sided case I extended its exact Fresnel-algebra pattern (same
`_fresnel` helper, same coated-reflection combination formula,
applied to both plates instead of one) in the throwaway script;
verified against the shipped function in two limits: t_ox→0 reduces to
bare-Al half-spaces (ratio 0.9999) and t_ox→500 nm reduces to bare-SiO2
half-spaces (ratio 1.0010), and the shipped asymmetric function's own
t→0 limit matches bare Al too (ratio 1.0000). Ratio below is
**oxidized-Al vs BARE Au** (gold does not form a comparable native
oxide and is used bare in real experiments — bare Au is the correct
real-world baseline for this decision, not bare-vs-bare).

| oxide | 10 nm | 25 nm | 50 nm |
|---|---|---|---|
| **2 nm** (each plate) | 1.011 (oxide eats 32% of bare-Al signal) | 1.141 (eats 18%) | 1.160 (eats 12%) |
| **4 nm** (each plate) | 0.754 (eats 49%) | 0.952 (eats 32%) | 1.032 (eats 21%) |
| **5 nm** (each plate, the literature-cited native-oxide figure) | 0.669 | 0.877 | 0.976 |

**Honest verdict: oxide is a real problem, and it is gap-dependent in
exactly the way you'd fear.** At the literature-cited native-oxide
thickness (5 nm/side), aluminum **loses to bare gold at every gap we
tested (10/25/50 nm)** — the ratio never exceeds 1.0 in this table.
Even at an optimistic 2 nm/side (thinner than most reported native
oxide, would need active passivation/handling control), the advantage
survives but shrinks to 1–16%, a much smaller margin than the 31–48%
bare-metal prize, and the smallest gap (10 nm, where bare Al's
advantage was *largest*) is where oxide eats the *most* of it (32% at
2 nm, 49% at 4 nm) — the oxide layer is a larger fraction of a smaller
gap, exactly as expected geometrically. **This confirms the literature
review's qualitative flag with numbers: at realistic native-oxide
thickness, aluminum is not a magnitude lever over gold at our target
gap range — it is a wash-to-loss.** The only regime where it plausibly
still wins is thin-oxide (≲2 nm, requires process control we haven't
scoped) at the larger end of our gap range (50 nm).

---

## 4. Decision framing for Filip

**What this does NOT change:** the `{Au, Si, SiO2}` materials
constraint, `scripts/run_t1_sweep.py`, `foundry/`, or any other repo
file. No container time was spent.

**The honest headline:** aluminum's Casimir advantage over gold is
real on paper (31–48%, scalar reciprocal physics, verified from a
primary handbook source) but is **eaten by native oxide at literature-
typical thickness (5 nm/side) at every gap we care about** — the
"beats gold" case only survives under an optimistic thin-oxide
assumption (≲2 nm/side) that would need its own process-control
validation before it's a credible engineering claim, and even then the
margin (1–16%) is much smaller than the bare-metal number, and weakest
at exactly the smallest gaps where the corrugated-geometry search has
found its biggest wins (T1's champion row is at 25 nm). **This is a
save, not a green light**: it tells us not to spend a container queue
slot on bare-Al hoping for the 31–48% number, and to not skip the oxide
model if we do pursue it.

**If amended, cost of a first validation row:** ~1–2 ks per SCUFF-EM
row (same order as the existing sweep-00x flat/corrugated rows — see
`docs/t1-sweep-004.md` etc. for wall-clock precedent), after the
current container queue (L1a CMA-ES) frees up. Two rows would answer
the open question directly:

1. **Flat G2 anchor, bare Al vs bare Au, same gap (e.g. 25 nm)** — the
   equivalent of the PEC/flat-baseline control rows already in
   sweep-002/003/004: validates the proposed `eps_al` against SCUFF-EM
   the same way `eps_au` was validated (Lifshitz agreement to
   0.2–8%), and would confirm/refute the 1.395 bare-metal ratio at
   25 nm with an independent solver.
2. **Al + explicit oxide-coating geometry (SCUFF-EM REGIONS, not a
   thin-slab ε approximation)** at the 25 nm gap, 2 nm and 5 nm oxide
   — the multilayer-geometry equivalent of what's approximated with
   `lifshitz_multilayer.py`'s Fresnel algebra above, giving a
   solver-verified number for the realistic case rather than the
   analytic-approximation one used in this doc.

Both rows are cheap (flat geometry, no corrugation mesh cost) and would
either (a) confirm the analytic verdict above and close the aluminum
question definitively (likely outcome given the size of the effect and
the precedent of Au/Si/SiO2 Lifshitz-vs-SCUFF agreement), or (b) reveal
a systematic the analytic approximation missed, worth knowing either
way.

---

## Sources

- Ordal, M. A., Bell, R. J., Alexander, R. W., Long, L. L., & Querry,
  M. R. (1985). "Optical properties of fourteen metals in the infrared
  and far infrared." *Appl. Opt.* 24, 4493–4499.
  https://opg.optica.org/ao/abstract.cfm?uri=ao-24-24-4493
- "Reduction of the Casimir force in Al due to oxidation," *EPL* (2019)
  — native-oxide thickness figure (~5 nm), already cited in
  `docs/t1-weyl-casimir-literature.md`.
  https://epljournal.edpsciences.org/articles/epl/abs/2019/07/epl19619/epl19619.html
- Lambrecht & Reynaud gold Drude parameters (used unchanged in
  `scripts/lifshitz_ref.py` / `scripts/run_t1_sweep.py`), same
  reference class as Ordal et al. for Au: ω_p = 9.0 eV, γ = 35 meV.
