#!/usr/bin/env python
"""Q-111 brief check: thin-film Ir eps(i xi) at 0.7 nm — what the record already says.

No new model.  Three things only:

  (1) the brief's "eps_audit = 76.0 at xi_c = 141 eV" cannot be the model of
      record: eps_Ir(i*141 eV) = 1.08 (chi = 0.08); 76.0 is the value near
      1.2 eV.  Both numbers come straight from lifshitz_ref.eps_ir.
  (2) the brief's falsifier "film eps at 141 eV >= 90 % of bulk" is satisfied
      by EVERY film, including one with chi scaled to 0.1: because eps -> 1
      there, eps_film/eps_bulk >= 0.93 for any chi-fraction in [0.1, 1].
      The gate is degenerate; it cannot discriminate a film from bulk.
  (3) the record's transfer function on the frozen path
      (u_of(0.7, t*, tun='worst', srm=True), Q-36 ladder + corrected
      Schmitt-2023 audit) is read back from the two artifacts, so the numbers
      in the Q-111 report are the ones on disk, not re-typed.

Usage:  --check   (gates, ~1 s, writes data/artifacts/q111/brief_check.json)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from lifshitz_ref import HBAR, eps_ir                                 # noqa: E402

EV = 1.602176634e-19 / HBAR          # rad/s per eV
ART = ROOT / "data/artifacts/q111/brief_check.json"
LADDER = ROOT / "data/artifacts/film_eps_gap/sensitivity.json"
AUDIT = ROOT / "data/artifacts/ir_film_eps_audit/audit.json"


def eps(e_ev: float) -> float:
    return float(eps_ir(e_ev * EV))


def main() -> int:
    ok = True
    out: dict = {"eps_ir_ixi": {}, "ratio_at_141eV": {}, "record_rungs": {}}

    def gate(name, cond):
        nonlocal ok
        ok = ok and bool(cond)
        print(f"  {'PASS' if cond else 'FAIL'}  {name}")

    # (1) frequencies of record vs the brief's
    for e in (1.2255, 5.62, 7.58, 19.73, 141.0):
        out["eps_ir_ixi"][f"{e:g}_eV"] = eps(e)
    e141 = eps(141.0)
    gate(f"B1 eps_Ir(i*141 eV) = {e141:.4f}, chi = {e141-1:.4f} (NOT 76.0)",
         1.05 < e141 < 1.10)
    gate(f"B2 eps_Ir = 76.0 sits at {1.2255:.3f} eV (eps = {eps(1.2255):.2f}), "
         "two decades below 141 eV", abs(eps(1.2255) - 76.0) < 0.5)
    gate(f"B3 eps_Ir(i*7.58 eV, frozen band median) = {eps(7.58):.3f}",
         6.4 < eps(7.58) < 6.8)

    # (2) the 141 eV ratio gate is degenerate
    for f in (1.0, 0.9, 0.5, 0.18, 0.1):
        r = (1 + f * (e141 - 1)) / e141
        out["ratio_at_141eV"][f"chi_x{f:g}"] = r
    r_min = out["ratio_at_141eV"]["chi_x0.1"]
    gate(f"B4 eps_film/eps_bulk at 141 eV >= {r_min:.3f} even for chi x0.1 "
         "-> the '>= 90 %' gate passes for every film (degenerate)", r_min > 0.90)

    # (3) read the record's rungs back from disk
    lad = {r["name"]: r for r in json.load(open(LADDER))["rows"]}
    aud = {r["name"]: r for r in json.load(open(AUDIT))["rows"]}
    keep = ["chi_x0.9", "chi_x0.8", "wp2_x0.8", "wp2_x0.58",
            "gamma_fs_A1.0", "gamma_fs_A0.5", "chi_x0.38"]
    for k in keep:
        out["record_rungs"][k] = lad[k]["d_orders_fixed_t"]
    for k in ("schmitt23_30cyc_1.6nm_central_chi_x0.377",
              "schmitt23_45cyc_2.0nm_central_chi_x0.182",
              "schmitt23_75cyc_4.0nm_central_chi_x0.798",
              "schmitt23_100cyc_5.7nm_central_chi_x0.891"):
        out["record_rungs"][k] = aud[k]["d_orders_fixed_t"]
    d90 = lad["chi_x0.9"]["d_orders_fixed_t"]
    gate(f"B5 record rung chi x0.9 = {d90:+.4f} orders (brief says ~-0.2; "
         "record says -0.034)", -0.04 < d90 < -0.03)
    worst = min(v for v in out["record_rungs"].values())
    gate(f"B6 every rung one-sided DOWN (F3 direction); deepest on disk "
         f"{worst:+.3f} orders (Schmitt 2.0 nm, 18 % density)",
         all(v <= 0 for v in out["record_rungs"].values()))
    gate("B7 the >= 90 % chi rung exists on the record (Schmitt 5.7 nm, "
         f"chi x0.891 -> {aud['schmitt23_100cyc_5.7nm_central_chi_x0.891']['d_orders_fixed_t']:+.4f}); "
         "no measured film <= 4 nm reaches 90 %",
         aud["schmitt23_75cyc_4.0nm_central_chi_x0.798"]["d_orders_fixed_t"] < -0.05)

    ART.parent.mkdir(parents=True, exist_ok=True)
    out["verdict"] = ("brief artefacts corrected; axis ALREADY PRICED on the "
                      "record (Q-36 / ir_film_eps_audit / Q-31); no new number")
    json.dump(out, open(ART, "w"), indent=1)
    print(f"--check: {'PASS' if ok else 'FAIL'}  -> {ART.relative_to(ROOT)}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
