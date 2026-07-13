# ADR-003: T1 PRIMARY — T2 PARKED

## Context
Filip has decided to pivot. The T2 Warp Factory work is complete — all metric families violate NEC/WEC, and QI forbids human-scale Alcubierre-class metrics by ~1e70. F3 is intact. No more T2 active development.

T1 (Casimir inverse design) is now the only track. This operates in a regime where negative energy is real and QI-compliant. The SCUFF-EM pipeline is built and validated. The gap is ~30 orders via geometry, not ~70 orders via theorem.

## Immediate actions
1. Read `decisions/2026-07-11-adr-003-track-pivot.md`
2. Read updated `STATE.md` and `AGENTS.md`
3. Start the T1 search loop: surrogate proposes geometry candidates → SCUFF-EM verifies → surrogate retrains

## Available data
- sweep-001: 18 flat dielectric rows + 2 PEC controls (Au, Si, SiO₂ at 10–500nm)
- sweep-002: 25 corrugated + 10 flat baselines (Au, Si, SiO₂ at 50/100nm, λ/d∈{0.5,1,2,4}, h/d∈{0,0.2,0.5,1.0})
- sweep-003: 9 targeted SiO₂/Si rows closing diffraction gap — **COMPLETE**
- v2 η-model (material-coupled ridge, 12 feats): LOO CV 2.2% median across Au/Si/SiO₂
- MLP surrogate: 0.89% train, 42.79% holdout (material transfer poor → use eta-model instead)

## Search loop (per Blueprint 20 + 40)
1. Surrogate proposes candidate geometries
2. SCUFF-EM evaluates ground truth
3. QI check on every result (F3: QI violation = bug)
4. Feed back to surrogate for next iteration
5. First pass: corrugated plates (λ/d, h/d, d, material) → then sphere-plate → free-form

## Ground rules
- No outreach, no arXiv, no WF bug reports
- T2 infrastructure stays in repo, no active development
- F3 applies: QI violation = bug, not breakthrough
- Every optimum re-verified in SCUFF-EM before it's called a result

## Kill criterion
6 months, no S1→S2 progress. S2 = beat any published negative-energy figure for a manufacturable geometry by ≥ 1%.

---

Filip says: go. Start the T1 search loop.