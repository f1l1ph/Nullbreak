# data/materials/fe — Fe optical data (Q-62, FM-proximity hypothesis)

Retrieved 2026-08-29 for `scripts/t1_q62_fm_proximity.py` (Q-62). n,k tables
converted from the refractiveindex.info database (CC0); the .nff file is
Henke 1993 atomic scattering factors from CXRO.
**Evidence class: screen-grade** — the identical assembly recipe already
committed for W in `scripts/t1_material_screen.py` (far-IR Drude tail +
Ordal branch + Werner REELS branch + Henke), below Task-A reference grade.

Fe is **not** part of the frozen Q-2 material screen verdict map; the
`CFG`/`SOLID` entries are injected at runtime by the Q-62 script and
`scripts/t1_material_screen.py` is unmodified.

- `ordal-1988-fe.txt` — Ordal 1988 *Appl. Opt.* **27**, 1203, far-IR
  (0.0043–1.86 eV): Drude tail fit below 0.04 eV + the 0.05–1.86 eV branch
  - source: https://refractiveindex.info/database/data/main/Fe/nk/Ordal.yml
- `werner-2009-fe.txt` — Werner, Glantschnig & Ambrosch-Draxl 2009
  *J. Phys. Chem. Ref. Data* **38**, 1013 (REELS), 1.86–70.5 eV branch
  - source: https://refractiveindex.info/database/data/main/Fe/nk/Werner.yml
- `johnson-1974-fe.txt` — Johnson & Christy 1974 *PRB* **9**, 5056,
  0.64–6.6 eV. **Independent cross-check spine, unused in the assembly**
  (gate G4: median `ε₂` ratio 0.948 over 1–6 eV)
  - source: https://refractiveindex.info/database/data/main/Fe/nk/Johnson.yml
- `henke-fe.nff` — Henke f1,f2, 10 eV–30 keV
  - source: https://henke.lbl.gov/optical_constants/sf/fe.nff

Units: n,k tables are `wavelength_um n k`; .nff are `E_eV f1 f2`.

Gates on the assembled spine (Q-62, all PASS): f-sum
`n_eff(30 keV)+tail = 25.51` vs `Z = 26` (ratio 0.981);
`ε(i 1e20) − 1 = 6.5e−05`; seams ordal/werner 0.863, werner/henke 1.260;
interpolant vs direct KK at `ξ_med` 0.0000 %.

Result of record: flat Fe|Fe pair at `s = 0.700 nm` gives
`|E| = 2.0093e−02 J/m²` = **−0.1406 orders vs the flat Ir pair** (1.59 % of
PEC vs Ir's 2.20 %). Fe is a worse Casimir material than Ir at the floor gap.
