# data/materials/sio2 — SiO2 optical data

Consumed by the T1 SiO2 `eps(i xi)` reference (the `t1_kk_core` docstring
names `t1_sio2_eps_ixi.py` as its second consumer alongside
`t1_au_eps_ixi.py`). n,k tables follow the repo convention
`wavelength_um n k`; `.nff` files are `E_eV f1 f2` (Henke 1993, CXRO).

- `rodriguez-de-marcos-2016-sio2.txt` — Rodriguez-de Marcos et al. 2016,
  self-consistent optical constants of SiO2.
- `franta-2016-sio2-25C.txt` — Franta et al., SiO2 at 25 C.
- `henke-o.nff` — Henke f1,f2 for oxygen, 10 eV–30 keV.

Provenance of record is the consuming script's docstring and gate battery;
this index is a directory pointer, not a re-derivation. Files first written
2026-08-04, committed 2026-08-29 (Q-62) to close the untracked-reference-data
hole flagged by Q-52.
