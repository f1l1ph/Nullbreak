# data/materials/pt - Pt optical data for the T1 material screen

Retrieved 2026-08-06 for `scripts/t1_material_screen.py` (Q-2). n,k tables
converted from the refractiveindex.info database (CC0); .nff files are
Henke 1993 atomic scattering factors from CXRO.
**Evidence class: screen-grade** - see the script docstring; below
Task-A reference grade (single spine, coarser gates).

- `rakic-1998-pt-ld.txt` - Rakic 1998 LD model, 0.1-0.6 eV branch + tail fit (model, not raw data)
  - source: https://raw.githubusercontent.com/polyanskiy/refractiveindex.info-database/master/database/data/main/Pt/nk/Rakic-LD.yml
- `werner-2009-pt.txt` - Werner 2009 REELS, 0.6-70.5 eV branch
  - source: https://raw.githubusercontent.com/polyanskiy/refractiveindex.info-database/master/database/data/main/Pt/nk/Werner.yml
- `windt-1988-pt.txt` - Windt 1988 EUV: cross-check, unused in spine
  - source: https://raw.githubusercontent.com/polyanskiy/refractiveindex.info-database/master/database/data/main/Pt/nk/Windt.yml
- `henke-pt.nff` - Henke f1,f2, 10 eV-30 keV
  - source: https://henke.lbl.gov/optical_constants/sf/pt.nff

Units: n,k tables are `wavelength_um n k`; .nff are `E_eV f1 f2`.
