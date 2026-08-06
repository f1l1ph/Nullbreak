# data/materials/diamond - C (diamond) optical data for the T1 material screen

Retrieved 2026-08-06 for `scripts/t1_material_screen.py` (Q-2). n,k tables
converted from the refractiveindex.info database (CC0); .nff files are
Henke 1993 atomic scattering factors from CXRO.
**Evidence class: screen-grade** - see the script docstring; below
Task-A reference grade (single spine, coarser gates).

- `phillip-1964-diamond.txt` - Phillip & Taft 1964, diamond, 0.124-35 eV branch (no Drude tail; insulator)
  - source: https://raw.githubusercontent.com/polyanskiy/refractiveindex.info-database/master/database/data/main/C/nk/Phillip.yml
- `henke-c.nff` - Henke f1,f2, 10 eV-30 keV
  - source: https://henke.lbl.gov/optical_constants/sf/c.nff

Units: n,k tables are `wavelength_um n k`; .nff are `E_eV f1 f2`.
