# data/materials/au — Au optical data (Task-A reference-grade eps(i xi))

Consumed by `scripts/t1_au_eps_ixi.py` (the Task-A corrected-Au reference,
`eps_au_fit`), which is in turn imported by `scripts/t1_material_screen.py`
and the T1 material-lever scripts. n,k tables follow the repo convention
`wavelength_um n k`; `.nff` files are `E_eV f1 f2` (Henke 1993, CXRO).

- `olmon-2012-au-ts.txt` — Olmon et al. 2012, template-stripped Au. **Primary
  spine** (`build(spine="olmon")`).
- `hagemann-1975-au.txt` — Hagemann et al. 1975. **Independent second spine**
  (`build(spine="hagemann")`), used for the source-systematic band.
- `ordal-1987-au.txt` — Ordal et al. 1987, far-IR / Drude tail region.
- `werner-2009-au.txt` — Werner, Glantschnig & Ambrosch-Draxl 2009,
  *J. Phys. Chem. Ref. Data* **38**, 1013 (REELS).
- `henke-au.nff` — Henke f1,f2, 10 eV–30 keV.

Provenance of record is the `scripts/t1_au_eps_ixi.py` docstring and its
`--validate` gate battery; this index is a directory pointer, not a
re-derivation. Files first written 2026-08-04, committed 2026-08-29 (Q-62)
to close the untracked-reference-data hole flagged by Q-52.
