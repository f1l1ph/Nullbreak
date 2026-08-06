# data/materials/al - Al optical data for the T1 material screen

Retrieved 2026-08-06 for `scripts/t1_material_screen.py` (Q-2). n,k tables
converted from the refractiveindex.info database (CC0); .nff files are
Henke 1993 atomic scattering factors from CXRO.
**Evidence class: screen-grade** - see the script docstring; below
Task-A reference grade (single spine, coarser gates).

- `rakic-1995-al.txt` - Rakic 1995, Appl. Opt. 34, 4755: n,k 6 meV-10 keV compilation (spine)
  - source: https://raw.githubusercontent.com/polyanskiy/refractiveindex.info-database/master/database/data/main/Al/nk/Rakic.yml
- `hagemann-1974-al.txt` - Hagemann, Gudat & Kunz 1975 (DESY): cross-check, unused in spine
  - source: https://raw.githubusercontent.com/polyanskiy/refractiveindex.info-database/master/database/data/main/Al/nk/Hagemann.yml
- `ordal-1988-al.txt` - Ordal 1988 far-IR: cross-check, unused in spine
  - source: https://raw.githubusercontent.com/polyanskiy/refractiveindex.info-database/master/database/data/main/Al/nk/Ordal.yml
- `henke-al.nff` - Henke f1,f2, 10 eV-30 keV
  - source: https://henke.lbl.gov/optical_constants/sf/al.nff

Units: n,k tables are `wavelength_um n k`; .nff are `E_eV f1 f2`.
