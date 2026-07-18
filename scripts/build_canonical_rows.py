#!/usr/bin/env python3
"""T1 canonical measured-row dataset builder.

Parses sweep-002..007 (SCUFF-EM sinusoid-corrugated + flat-baseline rows,
schemas drift row-to-row as the pipeline grew fields) and
feasibility-batch.jsonl (5 free-form profile rows: sinusoid anchor +
trapezoid duty 0.3/0.5/0.7 + sawtooth), normalizes them to one schema,
dedups mesh ladders (same physical config measured at multiple ny/epr;
G8-benign QC_FLAG on the finer row of a ladder pair is accepted truth per
the sweep-005 audit standing rule), and writes
data/t1_surrogate/canonical-rows.json.

Explicitly excluded (different schema/purpose, noted in meta, not silently
dropped):
  - sweep-001.jsonl: flat-plate-only seed sweep (PEC/Au/Si/SiO2 controls
    vs analytic/Lifshitz reference; no lam_over_d/h_over_d axes at all).
  - sphereplate.jsonl: sphere-plate validation family (different geometry
    class entirely, no material/lam_over_d/h_over_d schema).

Deterministic: no randomness, no re-fitting; pure parse + normalize +
aggregate. Run: python scripts/build_canonical_rows.py
"""
import json
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parent.parent
DATA = REPO / "data" / "t1_surrogate"
BUILD_DATE = "2026-07-18"

S2_TARGET_E_PER_A = -1.233e-6   # J/m^2, real-Au flat @ 50 nm (docs/s2-benchmark.md)

SWEEP_FILES = [
    ("sweep-002", "sweep-002.jsonl"),
    ("sweep-003", "sweep-003.jsonl"),
    ("sweep-004", "sweep-004.jsonl"),
    ("sweep-005", "sweep-005.jsonl"),
    ("sweep-006", "sweep-006.jsonl"),
    ("sweep-007", "sweep-007.jsonl"),
]
EXCLUDED_FILES = {
    "sweep-001.jsonl": "flat-plate-only seed sweep; no lam_over_d/h_over_d "
                        "axes, different schema/purpose (control rows vs "
                        "analytic/Lifshitz reference, not corrugated).",
    "sphereplate.jsonl": "sphere-plate validation family; different "
                          "geometry class (no material/lam_over_d/h_over_d "
                          "top-level schema), not plate-plate rows.",
}


def load_jsonl(path: Path):
    return [json.loads(ln) for ln in path.read_text().splitlines() if ln.strip()]


def qc_status_of(row: dict) -> str:
    status = row.get("status", "ok")
    if status == "ok":
        return "ok"
    bug = str(row.get("bug", ""))
    if status == "QC_FLAG" and bug.startswith("G8:"):
        return "qc_flag_benign"
    return "bug"


def normalize_sweep_row(sweep_tag: str, row: dict) -> dict:
    """Normalize one sweep-002..007 row (legacy sinusoid protocol) to the
    canonical schema. Works for both flat (h_over_d==0) and corrugated
    rows; caller routes by hod."""
    hod = row.get("h_over_d", 0.0)
    ny = row.get("protocol", {}).get("ny_per_lam", 8)
    d_m = row["gap_nm"] * 1e-9
    e_per_a = row.get("energy_per_area_J_m2_est")
    u = row.get("energy_density_J_m3_est")
    if u is None and e_per_a is not None:
        u = e_per_a / d_m
    eta_pfa = (row.get("eta_pfa_ref") or row.get("g5_eta_pfa"))
    out = {
        "run_id": row["run_id"],
        "sweep": sweep_tag,
        "material": row["material"],
        "gap_nm": row["gap_nm"],
        "lod": row["lam_over_d"],
        "hod": hod,
        "profile": "sinusoid" if hod > 0 else None,
        "ny": ny,
        "epr": None,           # not a mesh knob in the legacy protocol
        "nwave": row.get("nwave"),
        "eta": row.get("eta"),
        "eta_pfa": eta_pfa,
        "E_per_A": e_per_a,
        "u": u,
        "qc_status": qc_status_of(row),
        "status_raw": row.get("status", "ok"),
        "bug": row.get("bug"),
        "g8_mesh_dev": row.get("g8_mesh_dev"),
        "g8_pair": row.get("g8_pair"),
        "xi_top_frac": row.get("xi_top_frac"),
        "wall_s": row.get("wall_s"),
        "config_hash": row.get("config_hash"),
        "note": row.get("note"),
        "timestamp": row.get("timestamp"),
        "energy_cell_scuff": row.get("energy_cell_scuff"),
    }
    return out


def normalize_feasibility_row(row: dict) -> dict:
    prof = row["profile"]
    kind = prof["kind"]
    params = prof.get("params", {})
    if kind == "trapezoid":
        profile_name = f"trapezoid_duty{params['f']:g}"
    elif kind == "sawtooth":
        profile_name = "sawtooth"
    elif kind == "sinusoid":
        profile_name = "sinusoid"
    else:
        profile_name = kind
    d_m = row["gap_nm"] * 1e-9
    e_per_a = row.get("energy_per_area_J_m2_est")
    u = row.get("energy_density_J_m3_est")
    if u is None and e_per_a is not None:
        u = e_per_a / d_m
    return {
        "run_id": row["run_id"],
        "sweep": "feasibility-batch",
        "material": row["material"],
        "gap_nm": row["gap_nm"],
        "lod": row["lam_over_d"],
        "hod": prof.get("hod", params.get("hod")),
        "profile": profile_name,
        "ny": row.get("protocol", {}).get("ny_per_lam", 8),
        "epr": row.get("protocol", {}).get("elems_per_r"),
        "nwave": row.get("nwave"),
        "eta": row.get("eta"),
        "eta_pfa": row.get("eta_pfa_profile"),
        "E_per_A": e_per_a,
        "u": u,
        "qc_status": qc_status_of(row),
        "status_raw": row.get("status", "ok"),
        "bug": row.get("bug"),
        "g8_mesh_dev": row.get("g8_mesh_dev"),
        "g8_pair": None,
        "xi_top_frac": row.get("xi_top_frac"),
        "wall_s": row.get("wall_s"),
        "config_hash": row.get("config_hash"),
        "note": None,
        "timestamp": row.get("timestamp"),
        "energy_cell_scuff": row.get("energy_cell_scuff"),
        "profile_params": params,
        "flat_source": row.get("flat_source"),
        "g_pfa": row.get("g_pfa"),
        "g_sin": row.get("g_sin"),
    }


SOURCE_ORDER = {"sweep-002": 0, "sweep-003": 1, "sweep-004": 2, "sweep-005": 3,
                 "sweep-006": 4, "sweep-007": 5, "feasibility-batch": 6}


def mesh_rank(row: dict):
    """Higher = finer/more-trusted. Rank by ny, then nwave (the one
    non-ny replicate axis observed: a width-convergence duplicate at
    nwave 2 vs 3), then epr (only meaningful for profiles with corner
    fillets -- ignored for sinusoids, which have no corner radius),
    then prefer 'ok' over 'qc_flag_benign', then prefer the
    earlier-measured source on a full tie (the legacy sweep anchor
    over a later cross-generator regression check)."""
    ny = row["ny"] or 0
    nwave = row["nwave"] or 0
    epr = (row["epr"] or 0) if row["profile"] != "sinusoid" else 0
    status_rank = 1 if row["qc_status"] == "ok" else 0
    source_tiebreak = -SOURCE_ORDER.get(row["sweep"], 99)
    return (ny, nwave, epr, status_rank, source_tiebreak)


def dedup_mesh_ladders(corrugated: list[dict]) -> None:
    """Mutates rows in place: adds canonical (bool) and reason (str|None)."""
    groups: dict[tuple, list[dict]] = {}
    for r in corrugated:
        key = (r["material"], r["gap_nm"], r["lod"], r["hod"], r["profile"])
        groups.setdefault(key, []).append(r)
    for key, members in groups.items():
        if len(members) == 1:
            members[0]["canonical"] = True
            members[0]["reason"] = None
            continue
        ranked = sorted(members, key=mesh_rank, reverse=True)
        winner = ranked[0]
        winner["canonical"] = True
        if winner["qc_status"] == "qc_flag_benign":
            winner["reason"] = (
                "finest-mesh QC-acceptable row; G8-benign flag on this row "
                "indicts its coarser ny partner, not this measurement "
                "(standing rule, sweep-005 audit) -> accepted as truth")
        elif len(set(m["ny"] for m in members)) == 1 and \
                len(set(m["nwave"] for m in members)) > 1:
            winner["reason"] = (
                "duplicate width-convergence measurement at this ny "
                f"(nwave {sorted(set(m['nwave'] for m in members))}); "
                "higher-nwave (finer supercell) row selected, both "
                "trustworthy (dev <0.1%)")
        elif len(set(m["sweep"] for m in members)) > 1 and \
                len(set(m["ny"] for m in members)) == 1 and \
                len(set(m["nwave"] for m in members)) == 1:
            winner["reason"] = (
                "cross-generator regression duplicate (legacy s2.geo "
                "sinusoid vs profile_mesh sinusoid, same ny/nwave) -- "
                "legacy sweep anchor kept canonical; the other row is a "
                "generator-regression check (G-sin dev typically <0.1%), "
                "not an independent measurement")
        else:
            winner["reason"] = "finest-mesh row in this ladder; QC ok"
        for loser in ranked[1:]:
            loser["canonical"] = False
            if loser["ny"] != winner["ny"]:
                loser["reason"] = (
                    f"superseded by finer-mesh canonical row "
                    f"{winner['run_id']} (ny{loser['ny']}->ny{winner['ny']}"
                    f", dev {loser.get('g8_mesh_dev')})"
                    if loser.get("g8_mesh_dev") is not None
                    else f"superseded by finer-mesh canonical row "
                         f"{winner['run_id']} (ny{loser['ny']}->ny{winner['ny']})")
            elif loser["sweep"] != winner["sweep"]:
                loser["reason"] = (
                    f"cross-generator regression duplicate of canonical "
                    f"row {winner['run_id']} (same ny/nwave, different "
                    f"mesher) -- not folded into the measured pool")
            else:
                loser["reason"] = (
                    f"duplicate at same mesh resolution; canonical row is "
                    f"{winner['run_id']} (nwave {loser['nwave']}-> "
                    f"{winner['nwave']})")


def build_champion_ladder(corrugated_canonical: list[dict]):
    by_ea = sorted(corrugated_canonical, key=lambda r: r["E_per_A"])[:5]
    by_eta = sorted(corrugated_canonical, key=lambda r: -r["eta"])[:5]

    def entry(r):
        return {
            "run_id": r["run_id"], "sweep": r["sweep"], "material": r["material"],
            "gap_nm": r["gap_nm"], "lod": r["lod"], "hod": r["hod"],
            "profile": r["profile"], "ny": r["ny"], "epr": r["epr"],
            "eta": r["eta"], "E_per_A": r["E_per_A"], "u": r["u"],
            "s2_multiple": abs(r["E_per_A"]) / abs(S2_TARGET_E_PER_A),
        }
    return {"top5_by_abs_E_per_A": [entry(r) for r in by_ea],
            "top5_by_eta": [entry(r) for r in by_eta]}


def per_material_eta_matched(canonical: list[dict]):
    groups: dict[tuple, dict] = {}
    for r in canonical:
        if r["gap_nm"] != 50:
            continue
        key = (r["lod"], r["hod"], r["profile"])
        groups.setdefault(key, {})[r["material"]] = {
            "eta": r["eta"], "run_id": r["run_id"]}
    out = []
    for (lod, hod, profile), mats in sorted(groups.items()):
        if len(mats) >= 2:
            out.append({"gap_nm": 50, "lod": lod, "hod": hod,
                        "profile": profile, "materials": mats})
    return out


def gap_ratio_25_50(canonical: list[dict]):
    idx: dict[tuple, dict] = {}
    for r in canonical:
        if r["gap_nm"] not in (25, 50):
            continue
        key = (r["material"], r["lod"], r["hod"], r["profile"])
        idx.setdefault(key, {})[r["gap_nm"]] = r
    out = []
    for (mat, lod, hod, profile), by_gap in sorted(idx.items()):
        if 25 in by_gap and 50 in by_gap:
            r25, r50 = by_gap[25], by_gap[50]
            out.append({
                "material": mat, "lod": lod, "hod": hod, "profile": profile,
                "eta_25": r25["eta"], "eta_50": r50["eta"],
                "ratio_25_over_50": r25["eta"] / r50["eta"],
                "run_id_25": r25["run_id"], "run_id_50": r50["run_id"]})
    return out


def mesh_shift_ny16_over_ny8(all_corrugated: list[dict]):
    """Uses ALL rows (not just canonical) so both ends of the ny8/ny16
    pair are visible, grouped by hod."""
    idx: dict[tuple, dict] = {}
    for r in all_corrugated:
        if r["ny"] not in (8, 16):
            continue
        key = (r["material"], r["gap_nm"], r["lod"], r["hod"], r["profile"])
        idx.setdefault(key, {})[r["ny"]] = r
    pairs = []
    for key, byny in idx.items():
        if 8 in byny and 16 in byny:
            mat, gap, lod, hod, profile = key
            r8, r16 = byny[8], byny[16]
            pairs.append({
                "material": mat, "gap_nm": gap, "lod": lod, "hod": hod,
                "eta_ny8": r8["eta"], "eta_ny16": r16["eta"],
                "ratio_ny16_over_ny8": r16["eta"] / r8["eta"],
                "run_id_ny8": r8["run_id"], "run_id_ny16": r16["run_id"]})
    by_hod: dict[float, list[float]] = {}
    for p in pairs:
        by_hod.setdefault(p["hod"], []).append(p["ratio_ny16_over_ny8"])
    grouped = {str(hod): {"n": len(v), "mean_ratio": float(np.mean(v)),
                          "ratios": v}
               for hod, v in sorted(by_hod.items())}
    return {"pairs": pairs, "grouped_by_hod": grouped}


def pfa_fraction(all_corrugated: list[dict]):
    out = []
    for r in all_corrugated:
        if r.get("eta_pfa"):
            out.append({
                "run_id": r["run_id"], "sweep": r["sweep"],
                "material": r["material"], "gap_nm": r["gap_nm"],
                "lod": r["lod"], "hod": r["hod"], "profile": r["profile"],
                "eta": r["eta"], "eta_pfa": r["eta_pfa"],
                "fraction": r["eta"] / r["eta_pfa"]})
    return out


def main() -> int:
    corrugated: list[dict] = []
    flats: list[dict] = []
    source_meta = []

    for sweep_tag, fname in SWEEP_FILES:
        rows = load_jsonl(DATA / fname)
        source_meta.append({"file": fname, "n_lines": len(rows)})
        for row in rows:
            norm = normalize_sweep_row(sweep_tag, row)
            if norm["hod"] and norm["hod"] > 0:
                corrugated.append(norm)
            else:
                flats.append(norm)

    feas_rows = load_jsonl(DATA / "feasibility-batch.jsonl")
    source_meta.append({"file": "feasibility-batch.jsonl", "n_lines": len(feas_rows)})
    for row in feas_rows:
        corrugated.append(normalize_feasibility_row(row))

    dedup_mesh_ladders(corrugated)
    canonical = [r for r in corrugated if r["canonical"]]

    aggregates = {
        "counts": {
            "corrugated_measured_rows_total": len(corrugated),
            "corrugated_canonical_rows": len(canonical),
            "flats_total": len(flats),
        },
        "champion_ladder": build_champion_ladder(canonical),
        "per_material_eta_matched_gap50nm": per_material_eta_matched(canonical),
        "gap_ratio_25_over_50": gap_ratio_25_50(canonical),
        "mesh_shift_ny16_over_ny8_by_hod": mesh_shift_ny16_over_ny8(corrugated),
        "pfa_fraction_eta_over_eta_pfa": pfa_fraction(corrugated),
        "s2_target_E_per_A_J_m2": S2_TARGET_E_PER_A,
    }

    out = {
        "meta": {
            "build_date": BUILD_DATE,
            "builder": "scripts/build_canonical_rows.py",
            "sources_included": source_meta,
            "sources_excluded": [
                {"file": f, "reason": r} for f, r in EXCLUDED_FILES.items()],
            "schema": {
                "run_id": "str", "sweep": "str (sweep-00N or feasibility-batch)",
                "material": "str (Au/Si/SiO2)", "gap_nm": "float",
                "lod": "lambda/d", "hod": "h/d",
                "profile": "sinusoid | trapezoid_dutyX | sawtooth | null(flat)",
                "ny": "mesh elements per wavelength (legacy protocol knob)",
                "epr": "elements per corner radius (feasibility-batch mesh "
                       "knob; null for legacy sinusoid rows)",
                "eta": "enhancement over flat reference", "E_per_A": "J/m^2",
                "u": "J/m^3 (mean over gap)",
                "qc_status": "ok | qc_flag_benign | bug",
                "canonical": "bool, exactly one true per "
                             "(material,gap_nm,lod,hod,profile) physical config",
                "reason": "str explaining canonical selection / exclusion",
            },
            "dedup_rule": (
                "Same physical config measured at multiple ny (or epr): "
                "keep ALL rows, mark exactly one canonical=true = "
                "finest-mesh QC-acceptable row. G8-benign QC_FLAG on the "
                "finer row of a ny8/ny16(/ny32) pair is accepted truth "
                "(the flag indicts the coarser partner) per the "
                "sweep-005 audit standing rule. One extra axis found in "
                "the data: a width-convergence duplicate (nwave 2 vs 3, "
                "same ny) in sweep-002 -> higher nwave selected as "
                "canonical, both rows kept, dev <0.1%."),
        },
        "corrugated_rows": corrugated,
        "flats": flats,
        "aggregates": aggregates,
    }

    out_path = DATA / "canonical-rows.json"
    out_path.write_text(json.dumps(out, indent=1) + "\n")

    # ---- human-readable summary -------------------------------------------
    print("=" * 78)
    print("T1 CANONICAL MEASURED-ROW DATASET")
    print("=" * 78)
    for s in source_meta:
        print(f"  {s['file']:32s} {s['n_lines']:3d} lines")
    print(f"  EXCLUDED: {', '.join(EXCLUDED_FILES)}")
    print()
    print(f"Corrugated measured rows total : {len(corrugated)}")
    print(f"Corrugated canonical rows      : {len(canonical)}")
    print(f"Flat baseline rows             : {len(flats)}")
    non_canon = [r for r in corrugated if not r["canonical"]]
    if non_canon:
        print(f"\nNon-canonical (superseded/duplicate) rows: {len(non_canon)}")
        for r in non_canon:
            print(f"  - {r['run_id']:38s} ({r['sweep']}) -> {r['reason']}")

    print("\n--- Champion ladder: top 5 by |E/A| (canonical rows) ---")
    print(f"{'run_id':40s} {'mat':5s} {'gap':>5s} {'lod':>5s} {'hod':>5s} "
          f"{'eta':>8s} {'E/A (J/m2)':>14s} {'S2x':>8s}")
    for e in aggregates["champion_ladder"]["top5_by_abs_E_per_A"]:
        print(f"{e['run_id']:40s} {e['material']:5s} {e['gap_nm']:5g} "
              f"{e['lod']:5g} {e['hod']:5g} {e['eta']:8.4f} "
              f"{e['E_per_A']:14.4e} {e['s2_multiple']:8.1f}")

    print("\n--- Champion ladder: top 5 by eta (canonical rows) ---")
    print(f"{'run_id':40s} {'mat':5s} {'gap':>5s} {'lod':>5s} {'hod':>5s} "
          f"{'eta':>8s} {'E/A (J/m2)':>14s} {'S2x':>8s}")
    for e in aggregates["champion_ladder"]["top5_by_eta"]:
        print(f"{e['run_id']:40s} {e['material']:5s} {e['gap_nm']:5g} "
              f"{e['lod']:5g} {e['hod']:5g} {e['eta']:8.4f} "
              f"{e['E_per_A']:14.4e} {e['s2_multiple']:8.1f}")

    print("\n--- Per-material eta @ gap=50nm, matched (lod,hod,profile) ---")
    for g in aggregates["per_material_eta_matched_gap50nm"]:
        mats = ", ".join(f"{m}={v['eta']:.3f}" for m, v in sorted(g["materials"].items()))
        print(f"  lod={g['lod']:g} hod={g['hod']:g} profile={g['profile']}: {mats}")

    print("\n--- Gap ratio eta(25nm)/eta(50nm), matched (material,lod,hod,profile) ---")
    for g in aggregates["gap_ratio_25_over_50"]:
        print(f"  {g['material']:5s} lod={g['lod']:g} hod={g['hod']:g}: "
              f"{g['eta_25']:.4f}/{g['eta_50']:.4f} = {g['ratio_25_over_50']:.4f}")

    print("\n--- Mesh-shift ratio eta(ny16)/eta(ny8), grouped by hod ---")
    for hod, g in aggregates["mesh_shift_ny16_over_ny8_by_hod"]["grouped_by_hod"].items():
        print(f"  hod={hod}: n={g['n']} mean_ratio={g['mean_ratio']:.4f} "
              f"ratios={[round(x,4) for x in g['ratios']]}")

    print("\n--- PFA fraction eta/eta_pfa (rows carrying eta_pfa) ---")
    for r in aggregates["pfa_fraction_eta_over_eta_pfa"]:
        print(f"  {r['run_id']:34s} ({r['sweep']}) {r['material']:5s} "
              f"lod={r['lod']:g} hod={r['hod']:g}: {r['fraction']:.4f}")

    print(f"\nWrote {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
