# data/materials/zrn - ZrN optical data for the T1 material screen

Retrieved 2026-08-06 for `scripts/t1_material_screen.py` (Q-2). n,k tables
converted from the refractiveindex.info database (CC0); .nff files are
Henke 1993 atomic scattering factors from CXRO.
**Evidence class: screen-grade** - see the script docstring; below
Task-A reference grade (single spine, coarser gates).

**No digitized primary wide-range n,k exists for ZrN** (Pfluger 1984
covered TiN/VN only). The screen row is [SCREEN-EST]: literature-class
Drude (wp=8.0 eV, gamma=0.5 eV) + Henke(Zr+N) above 12 eV, 4-12 eV
bridged. Not primary-sourced.

- `henke-zr.nff` - Henke f1,f2, 10 eV-30 keV
  - source: https://henke.lbl.gov/optical_constants/sf/zr.nff
- `henke-n.nff` - Henke f1,f2, 10 eV-30 keV
  - source: https://henke.lbl.gov/optical_constants/sf/n.nff

Units: n,k tables are `wavelength_um n k`; .nff are `E_eV f1 f2`.
