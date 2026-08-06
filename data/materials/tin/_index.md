# data/materials/tin - TiN optical data for the T1 material screen

Retrieved 2026-08-06 for `scripts/t1_material_screen.py` (Q-2). n,k tables
converted from the refractiveindex.info database (CC0); .nff files are
Henke 1993 atomic scattering factors from CXRO.
**Evidence class: screen-grade** - see the script docstring; below
Task-A reference grade (single spine, coarser gates).

- `beliaev-2023-tin-sputter.txt` - Beliaev 2023 sputtered film, 0.06-2 eV branch + tail fit
  - source: https://raw.githubusercontent.com/polyanskiy/refractiveindex.info-database/master/database/data/main/TiN/nk/Beliaev-sputtering.yml
- `pfluger-1984-tin.txt` - Pfluger, Fink et al., PRB 30, 1155 (1984) EELS, 2-39.9 eV branch
  - source: https://raw.githubusercontent.com/polyanskiy/refractiveindex.info-database/master/database/data/main/TiN/nk/Pfluger.yml
- `henke-ti.nff` - Henke f1,f2, 10 eV-30 keV
  - source: https://henke.lbl.gov/optical_constants/sf/ti.nff
- `henke-n.nff` - Henke f1,f2, 10 eV-30 keV
  - source: https://henke.lbl.gov/optical_constants/sf/n.nff

Units: n,k tables are `wavelength_um n k`; .nff are `E_eV f1 f2`.
