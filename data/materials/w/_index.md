# data/materials/w - W optical data for the T1 material screen

Retrieved 2026-08-06 for `scripts/t1_material_screen.py` (Q-2). n,k tables
converted from the refractiveindex.info database (CC0); .nff files are
Henke 1993 atomic scattering factors from CXRO.
**Evidence class: screen-grade** - see the script docstring; below
Task-A reference grade (single spine, coarser gates).

- `ordal-1988-w.txt` - Ordal 1988 far-IR, 0.05-1.86 eV branch + Drude tail fit
  - source: https://raw.githubusercontent.com/polyanskiy/refractiveindex.info-database/master/database/data/main/W/nk/Ordal.yml
- `werner-2009-w.txt` - Werner 2009 J. Phys. Chem. Ref. Data 38, 1013 (REELS), 1.86-70.5 eV branch
  - source: https://raw.githubusercontent.com/polyanskiy/refractiveindex.info-database/master/database/data/main/W/nk/Werner.yml
- `windt-1988-w.txt` - Windt 1988 EUV: cross-check, unused in spine
  - source: https://raw.githubusercontent.com/polyanskiy/refractiveindex.info-database/master/database/data/main/W/nk/Windt.yml
- `henke-w.nff` - Henke f1,f2, 10 eV-30 keV
  - source: https://henke.lbl.gov/optical_constants/sf/w.nff

Units: n,k tables are `wavelength_um n k`; .nff are `E_eV f1 f2`.
