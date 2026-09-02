---
tags: [theorist, ir, film-eps, casimir, t1, n8, systematics, verify-briefs, ruling]
type: agent-report
date: 2026-09-02
filename-date: 2026-09-14 (brief-specified)
task: Q-111 — "thin-film Ir ε(iξ) quantification at 0.7 nm": find 0.5–0.7 nm
      Ir film ε (experiment / DFT / Materials Project), ratio to bulk at
      ξ_c = 141 eV, price the Lifshitz penalty at s = 0.7 nm, CLOSED if
      ≥ 90 % bulk else OPEN for DFT follow-up.
inputs: Q-36 (coordinator/2026-08-27-film-eps-gap.md, artifact
        data/artifacts/film_eps_gap/sensitivity.json); Ir ultrathin audit
        (literature_miner/2026-09-12-ir-ultrathin-film-audit.md, artifact
        data/artifacts/ir_film_eps_audit/audit.json); 09-12 thin-film ε
        literature audit (literature_miner/2026-09-12-thin-film-epsilon-audit.md);
        Q-31 percolation bracket; Q-109 P3 watch scan 003 (today);
        m03-floor-forensics §4.1 (frozen spectral weights); Q-105 ruling.
compute: CPU-only, no Docker. scripts/t1_q111_brief_check.py --check (7/7
         PASS, ~1 s) -> data/artifacts/q111/brief_check.json. Both record
         scripts re-pinned today (t1_film_eps_floor_sensitivity --check 5/5,
         t1_ir_film_eps_audit --check 6/6). No frozen number touched.
status: delivered — RULING: brief artefacts corrected; axis ALREADY PRICED.
---

# Q-111 — thin-film Ir ε(iξ) at 0.7 nm: the record already answers this

## §0 Verdict

**Neither CLOSED nor newly OPEN in the brief's sense: the item is a third
dispatch of an axis that is already priced on the frozen record, and the
brief's decision gate is degenerate.** No measured or computed ε exists for a
0.5–0.7 nm Ir film at any density — confirmed again today by Q-109 scan 003
(arXiv / OpenAlex / Semantic Scholar, "no 2–4 ML Ir/Au/Pt film ε") and by a
web pass this session (Google-class, nothing beyond the 09-12 audit). Every
measured Ir film ≤ 4 nm sits **far below** 90 % of bulk susceptibility
(Schmitt 2023: 18–38 % density at 1.6–2.0 nm; 80 % at 4.0 nm; 89 % only at
5.7 nm). The full floor impact of every such rung is **already computed on
the exact record path** and is one-sided DOWN: −0.034 orders at χ×0.9,
−0.32 / −0.59 orders at the 1.6 / 2.0 nm ALD anchors — non-additive with,
and dominated by, the Q-31 percolation bracket (+0.33…+0.52 orders, film
forced continuous). **12.6356 / ±0.1411 / 15.24 / u\* untouched.** The DFT
follow-up the brief would trigger already exists as the open remainder
RIG-P2 (TD-DFT slab, Q-105); nothing here changes its priority. F1–F4
clean; no F3 exposure (weaker film ⇒ shallower floor).

## §1 Brief corrections (verify-briefs; all reproduced by `--check`)

| brief statement | record | gate |
|---|---|---|
| "ξ_c = 141 eV" is the transport window | 141 eV = c/2s at 0.7 nm; band median **7.58 eV**, 90 % below 31.2 eV, ≥ 100 eV carries 0.77 %. **Seventh recurrence** (Q-80/81/82/90/100/103/111). | B3 |
| "bulk Ir ε_audit = **76.0 at 141 eV**" | ε_Ir(i·141 eV) = **1.078** (χ = 0.078). 76.0 is ε_Ir(iξ) at **1.23 eV** — two decades away. | B1, B2 |
| falsifier: "film ε at 141 eV ≥ 90 % bulk ⇒ CLOSED" | Because ε → 1 at 141 eV, ε_film/ε_bulk ≥ **0.935 for any χ-fraction ≥ 0.1**. The gate passes for a film that is 90 % missing. It cannot discriminate anything. | B4 |
| "10 % weaker film ε → ~0.2 orders" | Q-36 on the record path: χ×0.9 → **−0.034 orders** (6× smaller). | B5 |
| "Materials Project / GDFT" | MP dielectric tensors are DFPT on **non-metals only**; no Ir (mp-101) entry exists. "GDFT" is not an identifiable database. | — |
| "films on SiO₂ / Si / Ir substrate, ρ > 20 g/cm³" | The N8 cell is an **Ir/vacuum periodic stack** — no SiO₂/Si anywhere. A 0.7 nm Ir film on an Ir substrate is homoepitaxy, i.e. bulk by construction (ratio ≡ 1). No measured film < 5.7 nm reaches ρ > 20 g/cm³ (Schmitt 2023 Table 1: 20.1 g/cm³ first at 5.7 nm). The requested regime is not a measured object. | B7 |

## §2 What exists (nothing new since the 09-12 audit)

- **Experiment, Ir ≤ 2 nm:** Schmitt 2023 (Coatings 13, 787) XRR densities
  8.5 / 4.1 / 11.8 / 18.0 / 20.1 / 22.5 g/cm³ at 1.6 / 2.0 / 3.0 / 4.0 / 5.7 /
  8.7 nm (ALD, non-monotonic ⇒ island regime); Paul 2023 (ACS AMI, XPS)
  68 % metallic Ir at 0.9 nm, 0 % at 0.1 nm. Optical data stop at ≤ 6.6 eV and
  ≥ 1.6 nm. No ε(iξ)-grade dataset.
- **Experiment, any metal < 2 nm, 2022–2026:** one Ag visible-range series;
  vdW-squeezed 2D metals (Bi/Sn/Pb/In/Ga) with no optical constants;
  Saadeh 2026 Ir EUV reflectometry at 50–150 eV (≤ 4 % of floor weight).
- **DFT:** no Ir slab dielectric function at any thickness. Nearest analogue
  Ming, Blair & Liu, JPCM 26, 505302 (2014): RPA ε of Al(111) 1–39 ML —
  quantum size effect modulates both intra- and interband parts, in-plane
  interband *weaker* than bulk below 15 ML. Direction consistent with the
  record's one-sided-down grading; magnitude not transferable to a 5d metal.
- **Models (the brief's Drude + size-effect γ):** already on the ladder —
  Fuchs–Sondheimer γ → γ + A·v_F/t\* (A = 1: γ_s/γ_bulk = 7.9) costs
  **−0.021** orders; ω_p²×0.58 (carrier deficit, interband intact) **−0.031**.
  On the imaginary axis γ enters only as γ/ξ (Q-97), so damping is not a
  lever in either direction.

## §3 Floor impact ladder (read back from disk, `--check` B5–B7)

| film rung (record path u_of(0.7, t\*, worst, srm)) | δ orders on 12.64 |
|---|---|
| χ×0.9 (brief's ≥ 90 % gate) | −0.034 |
| χ×0.8 · Schmitt 4.0 nm (χ×0.798) | −0.072 · −0.073 |
| Schmitt 5.7 nm (χ×0.891, the only measured ≥ 89 % rung) | −0.037 |
| Schmitt 1.6 nm (χ×0.377) | −0.325 |
| Schmitt 2.0 nm (χ×0.182) | −0.587 |
| γ_FS A = 1 / A = 0.5 | −0.021 / −0.012 |

All rungs are one-sided down and are the same discontinuity systematic that
Q-31 prices as +0.33…+0.52 (continuous-film forcing), which dominates.
Record ruling stands: bands move, centrals don't.

## §4 Ruling and what would actually move this axis

1. **Q-111 is retired as a duplicate** of Q-36 + the 09-12 ultrathin audit
   (third dispatch on the film-ε axis, alongside P1 Test 1 ×4 and
   Feibelman-for-Ir ×3). The P3 watch falsifier (ii) — film data ≤ 2.5 nm
   moving the systematic > 0.3 orders — is the standing monitor; it did not
   fire today and needs no new item.
2. The only inputs that would change a number are the ones already costed:
   a bulk-density (sputtered/epitaxial) Ir film ε over 1–35 eV at ≤ 2.5 nm, or
   an RPA/TD-DFT Ir(111) slab ε(iξ) at 2–3 ML (RIG-P2). Both are
   fund-a-measurement/computation items, not literature items.
3. Queue-writer lesson (fourth time this fortnight): grep STATE.md and
   `theorist/_index.md` for the axis before dispatching; stop quoting
   "ξ_c = 141 eV" and any "ε_audit at 141 eV".
