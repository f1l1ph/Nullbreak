"""Hybrid v3 eta model — the formalized t1_propose.py predictor.

What scored median 3.03% / max 9.76% on sweep-006's seven genuinely
pre-registered point predictions was never the global ridge: it was a
deterministic cascade of measured overrides and mechanistic transfer
rules with the v2 ridge as in-domain fallback. Three global-refit
attempts failed their gate (2.70%/13.7% -> 4.05%/32.9% -> 3.84%/78.6%)
with a FORM diagnosis: log10(eta) is super-cubic near the corner and a
12-15-term polynomial cannot span eta in [1.02, 16.87]. This module is
that cascade as a reproducible class.

Rule cascade (first match wins; every prediction carries provenance):

  R0 measured    exact (material, gap, lod, hod, ny) measured -> truth.
  R1 mesh-lift   measured at the key at coarser ny x measured ny-shift
                 from a donor with the SAME (lod, hod) and ny pair
                 (same material first, else cross-material mean).
  R2 mesh-mid    measured at coarser ny, NO (lod,hod)-matched donor:
                 shift = midpoint of [0, s_max], s_max = the largest
                 same-material shift for that ny pair (bracket rule).
  R3 gap-ratio   measured at same (lod, hod, ny) at the reference gap
                 (50 nm) x MEASURED cross-gap ratio at the same
                 (lod, hod, ny) from any material (material-universal:
                 verified to 0.32% Au->Si, sweep-006 H2).
  R4 gap-form    as R3 but the ratio at this hod is unmeasured: mean of
                 the lin and quad gap-coupling forms
                   lin : dlog10(eta) = g * A * h        (h <= 1 fit)
                   quad: dlog10(eta) = g * (a*h + b*h^2) (all-depth fit)
                 with g = log10(gap/50 nm), constants FIT from measured
                 cross-gap ratios (not hard-coded). Fitted only for
                 gap < 50 nm; g > 0 is out of the forms' support.
  R5 separable   multiplicative composition across (material, lod) at
                 fixed (gap, hod, ny): eta(m, lodB) = eta(m, lodA) *
                 eta(D, lodB)/eta(D, lodA) via a donor material D.
                 SUPPORT-RESTRICTED to hod >= 1.3 and a single factor-2
                 lod step: that is where it is verified (4.5%, sweep-006
                 H5 at the corner). In the diffraction band (hod <= 1.0)
                 separability measurably FAILS — SiO2's lambda-response
                 is non-monotonic vs Au/Si (sweep-003), and hybrid-LOO
                 shows 14-22% errors if R5 is allowed there.
  R6 ridge       v2 ridge (data/surrogate/eta_ridge.json), tier T3
                 inside its LOO box, tier T4 (no-trust) outside.

Trust tiers, banded from the sweep-006 pre-registered scoring:
  T0 measured truth (residual ny16 mesh softness ~6-9%, biased low)
  T1 measured-ratio transfer (R1 same-mat, R3, R5): observed 0.3-4.6%
  T2 form / bracket rules (R1 cross-mat, R2, R4): observed 0.4-9.8%
  T3 v2 ridge in-domain: LOO 2.2% median / 15.6% max
  T4 out of every rule's support: no-trust, do not optimize against.

CLI:
  python surrogate/src/surrogate/hybrid_v3.py --dry
      Build from sweeps 2-5 ONLY, re-derive the seven sweep-006
      pre-registered predictions (asserted to match the frozen JSON to
      <= 0.2%; the frozen values were rounded to 3-4 s.f.), then score
      the FROZEN values against sweep-006 truth — reproducing the
      3.03% / 9.76% audit numbers exactly — plus the recomputed scores.
  python surrogate/src/surrogate/hybrid_v3.py --prereg
      Emit the pre-registered sweep-007 gate rows (predictions from the
      full 2-6 pool) to data/t1_surrogate/sweep-007-hybrid-prereg.json.
  python surrogate/src/surrogate/hybrid_v3.py --prereg8
      T1-13: emit the RE-DERIVED v3.1 gate (class HybridV31, pool 2-7,
      per-leg thresholds) to data/t1_surrogate/sweep-008-hybrid-prereg.json.
      Frozen preregs are never overwritten.

No Docker, no solver: pure JSONL reads.
"""
import json
import sys
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[3]
DATA = REPO / "data" / "t1_surrogate"
RIDGE_PATH = REPO / "data" / "surrogate" / "eta_ridge.json"
REF_GAP_NM = 50
V2_BOX = {"lod": (0.5, 4.0), "hod": (0.2, 1.3), "gaps": (50, 100)}

TIER_BAND = {                    # relative-error bands per trust tier
    "T0": "measured truth (ny16 residual ~6-9% low at h/d>=1.6)",
    "T1": "<=5% (observed 0.3-4.6% on pre-registered sweep-006 rows)",
    "T2": "<=10-15% (observed 0.4-9.8% on pre-registered sweep-006 rows)",
    "T3": "v2 LOO 2.2% median / 15.6% max (in-domain)",
    "T4": "NO-TRUST: outside every rule's support",
}


def _g8_benign(row):
    return (row.get("status") == "QC_FLAG"
            and str(row.get("bug", "")).startswith("G8:"))


def load_measured(sweeps, data_dir=DATA):
    """(mat, gap, lod, hod) -> {ny: eta} from ok + G8-benign rows, w=2."""
    out = {}
    for s in sweeps:
        for ln in (data_dir / f"sweep-{s:03d}.jsonl").read_text().splitlines():
            r = json.loads(ln)
            if not (r.get("status") == "ok" or _g8_benign(r)):
                continue
            if "eta" not in r or r.get("nwave", 2) != 2 or r["h_over_d"] <= 0:
                continue
            ny = r.get("protocol", {}).get("ny_per_lam", 8)
            key = (r["material"], r["gap_nm"], r["lam_over_d"], r["h_over_d"])
            out.setdefault(key, {})[ny] = r["eta"]
    return out


class HybridV3:
    """Deterministic override + mechanistic-transfer eta predictor.

    Rule-policy decisions are isolated in small hook methods
    (_r3_tier, _r4_supported, _form_ratio, _hod_matched_shift) so that
    :class:`HybridV31` can re-derive the policy without touching the
    frozen v3 behaviour that the sweep-006 benchmark reproduction pins.
    """

    bands = TIER_BAND

    def __init__(self, measured, ridge_model):
        self.M = measured                     # (mat,gap,lod,hod) -> {ny: eta}
        self.ridge = ridge_model              # eta_ridge.json dict (v2 block)
        self._fit()

    @classmethod
    def from_sweeps(cls, sweeps, data_dir=DATA, ridge_path=RIDGE_PATH):
        return cls(load_measured(sweeps, data_dir),
                   json.loads(Path(ridge_path).read_text()))

    # ------------------------------------------------------------- fitting
    def _fit(self):
        """Derive every transfer table from the measured pool (no
        hard-coded physics constants — retrain = rebuild on a new pool)."""
        # mesh-shift table: (mat, lod, hod, ny_c, ny_f) -> [shifts]
        self.shifts = {}
        for (mat, gap, lod, hod), by_ny in self.M.items():
            nys = sorted(by_ny)
            for c, f in zip(nys, nys[1:]):
                self.shifts.setdefault((mat, lod, hod, c, f), []).append(
                    by_ny[f] / by_ny[c])
        # cross-gap ratio table: (lod, hod, ny, gap) -> {mat: ratio_vs_50}
        self.gap_ratios = {}
        for (mat, gap, lod, hod), by_ny in self.M.items():
            if gap == REF_GAP_NM:
                continue
            for ny, eta in by_ny.items():
                ref = self.M.get((mat, REF_GAP_NM, lod, hod), {}).get(ny)
                if ref:
                    self.gap_ratios.setdefault(
                        (lod, hod, ny, gap), {})[mat] = eta / ref
        # gap-form constants from measured ratios at gap < 50 nm:
        #   lin  A : least squares over points with hod <= 1.0 (the
        #            trusted-mesh zone; 1 point pre-006 -> exact)
        #   quad a,b: least squares over ALL ratio points (2 pts -> exact)
        pts = []                              # (g, h, dlog)
        for (lod, hod, ny, gap), by_mat in self.gap_ratios.items():
            if gap >= REF_GAP_NM:
                continue
            g = np.log10(gap / REF_GAP_NM)
            for ratio in by_mat.values():
                pts.append((g, hod, np.log10(ratio)))
        self.form_pts = pts
        shallow = [(g, h, d) for g, h, d in pts if h <= 1.0]
        self.lin_A = (sum(g * h * d for g, h, d in shallow)
                      / sum((g * h) ** 2 for g, h, d in shallow)
                      if shallow else None)
        if len(pts) >= 2:
            X = np.array([[g * h, g * h * h] for g, h, d in pts])
            y = np.array([d for g, h, d in pts])
            (self.quad_a, self.quad_b), *_ = np.linalg.lstsq(X, y, rcond=None)
        else:
            self.quad_a = self.quad_b = None

    def fit_report(self):
        return {
            "lin_A": self.lin_A,
            "quad_a": None if self.quad_a is None else float(self.quad_a),
            "quad_b": None if self.quad_b is None else float(self.quad_b),
            "n_form_points": len(self.form_pts),
            "mesh_shifts": {f"{m}|lod{l}|hod{h}|ny{c}->{f}":
                            [round(s, 5) for s in v]
                            for (m, l, h, c, f), v in sorted(self.shifts.items())},
            "gap_ratios": {f"lod{l}|hod{h}|ny{n}|{g}nm":
                           {m: round(r, 5) for m, r in v.items()}
                           for (l, h, n, g), v in sorted(self.gap_ratios.items())},
        }

    # ---------------------------------------------------------- components
    def _v2_eta(self, mat, lod, hod):
        e0 = self.ridge["eps0"][mat]
        p = 0.0 if e0 is None else 1.0 - (e0 - 1.0) / (e0 + 1.0)
        h, l = hod, np.log10(lod)
        feats = np.array([1, h, h * h, l, l * l, h * l, h * h * l, h * l * l,
                          p * h, p * h * h, p * h * l, p * l])
        return float(10.0 ** (feats @ np.array(self.ridge["coef"])))

    def _form_ratio(self, gap, hod):
        g = np.log10(gap / REF_GAP_NM)
        lin = 10.0 ** (g * self.lin_A * hod)
        quad = 10.0 ** (g * (self.quad_a * hod + self.quad_b * hod * hod))
        return (lin + quad) / 2.0, float(lin), float(quad)

    def _donor_shift(self, mat, lod, hod, ny_c, ny_f):
        """R1 donor: same (lod,hod,ny-pair); same material first."""
        same = self.shifts.get((mat, lod, hod, ny_c, ny_f))
        if same:
            return float(np.mean(same)), f"same-material ({mat})", "T1"
        cross = [np.mean(v) for (m, l, h, c, f), v in self.shifts.items()
                 if (l, h, c, f) == (lod, hod, ny_c, ny_f) and m != mat]
        if cross:
            return float(np.mean(cross)), "cross-material mean", "T2"
        return None, None, None

    def _smax_shift(self, mat, ny_c, ny_f):
        """R2 bracket: largest shift for this ny pair, same material
        preferred (falls back to all materials)."""
        pool = [max(v) for (m, l, h, c, f), v in self.shifts.items()
                if (c, f) == (ny_c, ny_f) and m == mat]
        if not pool:
            pool = [max(v) for (m, l, h, c, f), v in self.shifts.items()
                    if (c, f) == (ny_c, ny_f)]
        return max(pool) if pool else None

    # ------------------------------------------------- policy hooks (v3)
    def _r3_tier(self, same_material: bool) -> str:
        """v3 treated ALL measured gap-ratio transfers as T1 (the
        material-universality assumption sweep-007 falsified)."""
        return "T1"

    def _r4_supported(self, gap, hod) -> bool:
        """v3: gap-forms fitted on gap < 50 nm only; g > 0 unsupported."""
        return gap < REF_GAP_NM

    def _hod_matched_shift(self, mat, lod, hod, ny_c, ny_f):
        """v3 has no hod-matched cross-lod mesh donor (added in v3.1)."""
        return None

    # ------------------------------------------------------------- predict
    def predict(self, mat, gap, lod, hod, ny=8):
        """Return {eta, rule, tier, band, sources}."""
        def vis(key):
            return self.M.get(key, {})

        def out(eta, rule, tier, sources):
            return {"eta": float(eta), "rule": rule, "tier": tier,
                    "band": self.bands[tier], "sources": sources}

        key = (mat, gap, lod, hod)
        by_ny = vis(key)
        # R0 measured at the exact ny
        if ny in by_ny:
            return out(by_ny[ny], "R0-measured", "T0", [f"{key}+ny{ny}"])
        # R1/R2 mesh lift from the finest coarser measurement at the key
        coarser = [n for n in by_ny if n < ny]
        if coarser:
            nc = max(coarser)
            shift, donor, tier = self._donor_shift(mat, lod, hod, nc, ny)
            if shift is not None:
                return out(by_ny[nc] * shift, "R1-mesh-lift", tier,
                           [f"{key}+ny{nc}", f"shift {donor} x{shift:.5f}"])
            hb = self._hod_matched_shift(mat, lod, hod, nc, ny)
            if hb is not None:
                hshift, hdonor = hb
                return out(by_ny[nc] * hshift, "R1b-hod-matched-lift", "T2",
                           [f"{key}+ny{nc}",
                            f"shift {hdonor} x{hshift:.5f}"])
            smax = self._smax_shift(mat, nc, ny)
            if smax is not None:
                mid = 1.0 + (smax - 1.0) / 2.0
                return out(by_ny[nc] * mid, "R2-mesh-midpoint", "T2",
                           [f"{key}+ny{nc}",
                            f"bracket [1, {smax:.4f}] midpoint x{mid:.5f}"])
        if gap != REF_GAP_NM:
            ref = vis((mat, REF_GAP_NM, lod, hod))
            if ny in ref:
                # R3 measured cross-gap ratio at the same (lod, hod, ny)
                usable = self.gap_ratios.get((lod, hod, ny, gap), {})
                if usable:
                    r = (usable[mat] if mat in usable
                         else float(np.mean(list(usable.values()))))
                    src = mat if mat in usable else "cross-material mean"
                    return out(ref[ny] * r, "R3-gap-ratio",
                               self._r3_tier(mat in usable),
                               [f"({mat},{REF_GAP_NM},{lod},{hod})+ny{ny}",
                                f"measured ratio {src} x{r:.5f}"])
                # R4 fitted gap-form ensemble (v3 support: gap < 50 nm)
                if self._r4_supported(gap, hod) and self.lin_A is not None \
                        and self.quad_a is not None:
                    ratio, lin, quad = self._form_ratio(gap, hod)
                    return out(ref[ny] * ratio, "R4-gap-form", "T2",
                               [f"({mat},{REF_GAP_NM},{lod},{hod})+ny{ny}",
                                f"lin x{lin:.5f} / quad x{quad:.5f} -> mean"])
        # R5 separability across (material, lod) at fixed (gap, hod, ny).
        # Verified support ONLY: hod >= 1.3 (groove-dominated regime) and
        # a single factor-2 lod step — in the diffraction band (hod <= 1)
        # SiO2's non-monotonic lambda-response breaks separability.
        for (m2, g2, lodA, h2), by2 in sorted(
                self.M.items(), key=lambda kv: abs(np.log10(kv[0][2] / lod))):
            if hod < 1.3:
                break
            if (m2, g2, h2) != (mat, gap, hod) or lodA == lod:
                continue
            if not 0.5 - 1e-9 <= lodA / lod <= 2.0 + 1e-9:
                continue
            basis = vis((m2, g2, lodA, h2))
            if ny not in basis:
                continue
            for donor in ("Au", "Si", "SiO2"):
                if donor == mat:
                    continue
                dB = vis((donor, gap, lod, hod))
                dA = vis((donor, gap, lodA, hod))
                if ny in dB and ny in dA:
                    eta = basis[ny] * dB[ny] / dA[ny]
                    return out(eta, "R5-separability", "T1",
                               [f"({mat},{gap},{lodA},{hod})+ny{ny}",
                                f"donor {donor}: lod {lodA}->{lod} "
                                f"x{dB[ny]/dA[ny]:.5f}"])
        # R6 v2 ridge fallback
        in_box = (V2_BOX["lod"][0] <= lod <= V2_BOX["lod"][1]
                  and V2_BOX["hod"][0] <= hod <= V2_BOX["hod"][1]
                  and gap in V2_BOX["gaps"])
        return out(self._v2_eta(mat, lod, hod), "R6-v2-ridge",
                   "T3" if in_box else "T4", ["v2 ridge coefficients"])

    # ------------------------------------------------------------ metrics
    def loo(self):
        """Hybrid LOO: re-predict every measured finest-ny row with that
        entry FULLY hidden — the reduced model is rebuilt per row, so the
        mesh-shift / gap-ratio / gap-form tables cannot leak the held-out
        measurement back in (a shift derived from the hidden row would
        otherwise let it re-derive itself exactly)."""
        recs = []
        for (mat, gap, lod, hod), by_ny in sorted(self.M.items()):
            ny = max(by_ny)
            truth = by_ny[ny]
            reduced = {k: {n: e for n, e in v.items()
                           if (k, n) != ((mat, gap, lod, hod), ny)}
                       for k, v in self.M.items()}
            reduced = {k: v for k, v in reduced.items() if v}
            p = HybridV3(reduced, self.ridge).predict(mat, gap, lod, hod, ny)
            recs.append({"key": f"{mat}-{gap}nm-lod{lod}-hod{hod}-ny{ny}",
                         "eta_true": truth, "eta_pred": p["eta"],
                         "rel_err": abs(p["eta"] - truth) / truth,
                         "rule": p["rule"], "tier": p["tier"]})
        return recs


TIER_BAND_V31 = {
    "T0": "measured truth (ny16 residual ~6-9% low at h/d>=1.6)",
    "T1": "same-material measured-ratio transfer: <=5% "
          "(observed 0.3-4.6%, sweeps 006-007)",
    "T2": "cross-material ratio / hod-matched lift / bracket / form rules: "
          "per-leg thresholds 10-20% (observed 0.3-13.6%, sweeps 006-007)",
    "T3": "v2 LOO 2.2% median / 15.6% max (in-domain)",
    "T4": "NO-TRUST: outside every rule's support",
}


class HybridV31(HybridV3):
    """v3.1 — the T1-13 re-derivation after the sweep-007 gate failure.

    Every change is anchored to a sweep-007 measurement; the v3 class
    above is untouched so the frozen sweep-006 benchmark still runs.

    1. R3 tier split (the gate-failure consequence). Sweep-007 measured
       the cross-gap ratio to be MATERIAL-DEPENDENT, ordered by coupling
       strength: at (lod 0.5, corner) Au 0.730 / Si 0.844 (+15.7%); at
       (lod 0.5, hod 1.0) Au 0.899 ~ Si 0.896 / SiO2 0.961 (+7%). The
       same-material leg keeps T1 (observed 0.3-4.6%); the cross-material
       leg is DEMOTED to T2 — the uniform 7% T1 threshold was wrong for
       it (observed 0.32% / 6.6% / 13.57%). Per-leg thresholds live in
       the sweep-008 prereg gate.
    2. R4 for g > 0: the 100 nm discriminator picked the LIN form
       (err 1.8% vs quad 18.6%, flat-transfer 9.4%), so above the 50 nm
       reference v3.1 predicts with lin alone; support extends to the
       measured g <= +0.301. (Both forms auto-refit on the 2-7 pool:
       10 ratio points incl. the g=-0.699 point from the 10 nm row.)
    3. R1b hod-matched mesh lift: the measured ny8->16 shifts group by
       hod, not lod (hod 1.0: x1.020; hod 1.3: x1.077; hod 1.6:
       x1.19-1.30), so a same-material donor at the same hod and ny pair
       but different lod is a better lift than the R2 bracket midpoint
       (which is dominated by corner rows). Fires between R1 and R2,
       tier T2. First live test: the champion's ny16 ladder row.
    4. h -> hod_max: the 50 nm hod-1.8 row is now MEASURED (R0). The
       fraction anchor eta/eta_pfa = 0.457 at the min-gap floor (trend
       1.07 -> 0.98 -> 0.90 -> 0.457) is recorded for bounding OTHER
       gaps' hod_max rows, which stay T4-with-alternatives — one point
       does not make a rule.
    """

    bands = TIER_BAND_V31

    def _r3_tier(self, same_material: bool) -> str:
        return "T1" if same_material else "T2"

    def _r4_supported(self, gap, hod) -> bool:
        # g > 0 allowed lin-only, but NOT beyond the fitted hod support:
        # at hod 1.8 the measured PFA fraction collapses (0.90 -> 0.457),
        # so hod_max rows at unmeasured gaps stay in the fallback tiers
        return gap < REF_GAP_NM or hod <= 1.6

    def _form_ratio(self, gap, hod):
        mean, lin, quad = super()._form_ratio(gap, hod)
        if gap > REF_GAP_NM:
            return lin, lin, quad      # lin-only above the reference gap
        return mean, lin, quad

    def _hod_matched_shift(self, mat, lod, hod, ny_c, ny_f):
        for pool_filter, label in (
                (lambda m: m == mat, "same-material"),
                (lambda m: m != mat, "cross-material")):
            pool = [(l, float(np.mean(v)))
                    for (m, l, h, c, f), v in self.shifts.items()
                    if pool_filter(m) and h == hod and (c, f) == (ny_c, ny_f)
                    and l != lod]
            if pool:
                l, s = min(pool, key=lambda t: abs(np.log10(t[0] / lod)))
                return s, f"{label} hod-matched donor lod{l}"
        return None


# ------------------------------------------------- sweep-006 frozen benchmark
BENCH_ROWS = [                     # (mat, gap, lod, hod, ny) of the 7 preregs
    ("Si", 25, 0.5, 1.0, 8), ("Au", 25, 0.5, 0.5, 8),
    ("Au", 25, 0.5, 1.3, 8), ("Au", 25, 0.5, 1.6, 16),
    ("Au", 50, 0.25, 1.0, 16), ("SiO2", 50, 0.5, 1.6, 16),
    ("Si", 50, 0.25, 1.6, 16),
]
REPRO_TOL = 0.002                  # frozen values were rounded to 3-4 s.f.


def benchmark_sweep006(data_dir=DATA, ridge_path=RIDGE_PATH, verbose=True):
    """Rebuild the model from sweeps 2-5 ONLY, re-derive the sweep-006
    pre-registered predictions, verify them against the frozen JSON, and
    score frozen + recomputed values against sweep-006 truth."""
    model = HybridV3.from_sweeps((2, 3, 4, 5), data_dir, ridge_path)
    frozen = {}
    preds = json.loads((data_dir / "sweep-006-predictions.json").read_text())
    for p in preds["sweep_006_rows"]:
        if "eta_pred_at_this_ny" in p:
            frozen[(p["material"], p["gap_nm"], p["lam_over_d"],
                    p["h_over_d"], p.get("ny_per_lam", 8))] = \
                p["eta_pred_at_this_ny"]
    truth = {(k + (ny,)): eta
             for k, by in load_measured((6,), data_dir).items()
             for ny, eta in by.items()}
    rows, e_frozen, e_recomp = [], [], []
    for key in BENCH_ROWS:
        p = model.predict(*key)
        dev = abs(p["eta"] - frozen[key]) / frozen[key]
        ef = abs(frozen[key] - truth[key]) / truth[key]
        er = abs(p["eta"] - truth[key]) / truth[key]
        e_frozen.append(ef)
        e_recomp.append(er)
        rows.append({"row": key, "rule": p["rule"], "tier": p["tier"],
                     "recomputed": p["eta"], "frozen": frozen[key],
                     "repro_dev": dev, "eta_true": truth[key],
                     "err_frozen": ef, "err_recomputed": er})
        assert dev <= REPRO_TOL, \
            f"{key}: recomputed {p['eta']:.4f} vs frozen {frozen[key]} " \
            f"({dev:.3%} > {REPRO_TOL:.1%})"
    result = {
        "n": len(rows), "rows": rows,
        "frozen_median": float(np.median(e_frozen)),
        "frozen_max": float(np.max(e_frozen)),
        "recomputed_median": float(np.median(e_recomp)),
        "recomputed_max": float(np.max(e_recomp)),
    }
    if verbose:
        for r in rows:
            print(f"  {'-'.join(map(str, r['row'])):26s} {r['rule']:18s}"
                  f" recomputed={r['recomputed']:8.4f} frozen={r['frozen']:7.3f}"
                  f" (dev {r['repro_dev']:.3%})  true={r['eta_true']:7.4f}"
                  f"  err={r['err_frozen']:6.2%}")
        print(f"frozen prereg score:  median={result['frozen_median']:.2%} "
              f"max={result['frozen_max']:.2%}   <- the audited 3.03%/9.76%")
        print(f"recomputed score:     median={result['recomputed_median']:.2%} "
              f"max={result['recomputed_max']:.2%}")
    return result


# ------------------------------------------------ sweep-007 prereg gate rows
def prereg_sweep007(data_dir=DATA, ridge_path=RIDGE_PATH):
    """Pre-register the next-iteration gate rows from the FULL 2-6 pool.

    Trusted rows carry a per-row pass threshold; the explicit
    "doesn't-trust" row records the two competing extrapolations the
    measurement will discriminate. Gate logic in the emitted JSON.
    """
    model = HybridV3.from_sweeps((2, 3, 4, 5, 6), data_dir, ridge_path)
    trusted_spec = [
        # (mat, gap, lod, hod, ny, threshold, what it tests)
        ("Si", 25, 0.5, 1.6, 16, 0.07,
         "two-hop T1: gap-ratio(ny16, corner) x material transfer — the "
         "champion's material swap; also the highest-|E/A| candidate on "
         "the board if it lands"),
        ("SiO2", 25, 0.5, 1.0, 8, 0.07,
         "gap-ratio universality stress test on the weakest coupler "
         "(H2 verified Au->Si at 0.32%; SiO2 is the known diffraction "
         "outlier at lod<=1)"),
        ("Au", 25, 0.5, 1.3, 16, 0.15,
         "R2 bracket-midpoint row; ALSO settles the L1 lin-vs-quad "
         "mesh confound (sweep-006 verdict was quad-leaning, "
         "mesh-confounded)"),
        ("Au", 40, 0.5, 1.6, 16, 0.12,
         "gap-form interpolation between the 25/50 anchors (first "
         "never-measured gap; forms disagree by ~5% here)"),
    ]
    rows = []
    for mat, gap, lod, hod, ny, thr, tests in trusted_spec:
        p = model.predict(mat, gap, lod, hod, ny)
        rows.append({"material": mat, "gap_nm": gap, "lam_over_d": lod,
                     "h_over_d": hod, "ny_per_lam": ny,
                     "eta_pred": round(p["eta"], 4), "rule": p["rule"],
                     "tier": p["tier"], "band": p["band"],
                     "sources": p["sources"], "pass_threshold": thr,
                     "tests": tests})
    # the explicit doesn't-trust discriminator: gap ABOVE the reference
    au_corner16 = model.M[("Au", 50, 0.5, 1.6)][16]
    lin = 10.0 ** (np.log10(2.0) * model.lin_A * 1.6)
    quad = 10.0 ** (np.log10(2.0) * (model.quad_a * 1.6
                                     + model.quad_b * 2.56))
    r100 = (model.M[("Au", 100, 1, 1.0)][8]
            / model.M[("Au", 50, 1, 1.0)][8])
    no_trust_row = {
        "material": "Au", "gap_nm": 100, "lam_over_d": 0.5, "h_over_d": 1.6,
        "ny_per_lam": 16, "eta_pred": None, "tier": "T4",
        "verdict": "MODEL DOES NOT TRUST — pre-registered discriminator",
        "why": "g > 0 is outside the gap-forms' fitted support (25-50 nm) "
               "and no cross-gap ratio is measured at (0.5, 1.6) above "
               "50 nm; the alternatives below disagree by ~25%",
        "alternatives": {
            "flat-transfer (nearest measured 100/50 ratio, lod=1 hod=1.0)":
                round(float(au_corner16 * r100), 3),
            "gap-form lin (extrapolated, unsupported)":
                round(float(au_corner16 * lin), 3),
            "gap-form quad (extrapolated, unsupported)":
                round(float(au_corner16 * quad), 3),
        },
        "scoring": "score ALL alternatives; the winner defines the g>0 "
                   "rule for v3.1 — no pass/fail on this row",
    }
    return {
        "purpose": "hybrid-v3 pre-registered confirmation gate "
                   "(sweep-007 or whichever sweep next measures these)",
        "date": "2026-07-15",
        "model": "hybrid v3 (data/surrogate/eta_ridge.json 'v3' block)",
        "fit_pool": "sweeps 2-6, finest-ny, G8-benign accepted",
        "rows_trusted": rows,
        "row_no_trust": no_trust_row,
        "gate": {
            "applies_when": ">= 3 trusted rows measured (mesh-converged "
                            "where ny=16 is specified)",
            "pass": "every measured T1 row within its per-row threshold "
                    "AND median over measured trusted rows <= 6% AND "
                    "every measured trusted row <= 15%",
            "on_pass": "v3 status provisional -> confirmed in "
                       "eta_ridge.json",
            "on_T1_fail": "gap-ratio universality (or separability) is "
                          "broken: demote the failing rule to T2, keep "
                          "v3 provisional, re-derive the prereg",
            "on_T2_fail_only": "tighten/replace the failing form rule; "
                               "v3 stays provisional",
        },
        "honesty": "these are genuine pre-registrations: committed "
                   "before any of the rows is measured; thresholds "
                   "fixed now. The sweep-006 3.03%/9.76% benchmark is "
                   "frozen separately (BENCH_ROWS).",
    }


# ------------------------------------------------ sweep-008 prereg (v3.1)
def prereg_sweep008(data_dir=DATA, ridge_path=RIDGE_PATH):
    """T1-13: the re-derived confirmation gate after sweep-007's T1 fail.

    Built with :class:`HybridV31` on the full 2-7 pool. The uniform 7%
    T1 threshold is replaced by PER-LEG thresholds banded from the
    observed pre-registered errors (sweeps 006-007); every number below
    is frozen BEFORE any sweep-008 row is measured.
    """
    model = HybridV31.from_sweeps((2, 3, 4, 5, 6, 7), data_dir, ridge_path)
    thresholds = {
        "T1 same-material measured ratio": {
            "threshold": 0.07,
            "observed": "0.3-4.6% (sweep-006 preregs)"},
        "T2 R3 cross-material, hod <= 1.0": {
            "threshold": 0.12,
            "observed": "0.32% (Si), 6.6% (SiO2) at 25 nm; widened for "
                        "deeper transfers"},
        "T2 R3 cross-material, hod >= 1.3": {
            "threshold": 0.20,
            "observed": "13.57% (Si corner, the sweep-007 gate breaker)"},
        "T2 R1b hod-matched lift": {
            "threshold": 0.15,
            "observed": "new leg — no direct observation; bracketed by "
                        "the hod-grouped shift table (1.02-1.30)"},
        "T2 R2 bracket / R4 forms": {
            "threshold": 0.15,
            "observed": "0.4-9.8% (s6), 0.42%/4.65%/11.2% (s7); "
                        "g>0 lin-only observed 1.8% (n=1)"},
    }

    def row(mat, gap, lod, hod, ny, thr, leg, tests, extra=None):
        p = model.predict(mat, gap, lod, hod, ny)
        r = {"material": mat, "gap_nm": gap, "lam_over_d": lod,
             "h_over_d": hod, "ny_per_lam": ny,
             "eta_pred": round(p["eta"], 4), "rule": p["rule"],
             "tier": p["tier"], "band": p["band"], "sources": p["sources"],
             "pass_threshold": thr, "threshold_leg": leg, "tests": tests}
        if extra:
            r.update(extra)
        return r

    corner16 = model.M[("SiO2", 50, 0.5, 1.6)][16]
    au_r = model.gap_ratios[(0.5, 1.6, 16, 25)]["Au"]
    si_r = model.gap_ratios[(0.5, 1.6, 16, 25)]["Si"]
    # own-trend: SiO2's measured hod-1.0 ratio scaled by the mean measured
    # hod-1.0 -> corner ratio decay of Au and Si
    sio2_r10 = model.gap_ratios[(0.5, 1.0, 8, 25)]["SiO2"]
    decay = np.mean([au_r / model.gap_ratios[(0.5, 1.0, 8, 25)]["Au"],
                     si_r / model.gap_ratios[(0.5, 1.0, 8, 25)]["Si"]])
    rows = [
        row("Au", 10, 1.0, 1.0, 16, 0.15, "T2 R1b hod-matched lift",
            "DOUBLE DUTY: the new champion's G8 mesh ladder (no ny16 "
            "exists at 10 nm — a shift > 10% vs ny8 flags the champion "
            "row itself) AND the first live test of the v3.1 R1b leg "
            "(hod-matched donor says x1.020; the old R2 bracket midpoint "
            "would have said x1.127 — the measurement discriminates)"),
        row("Si", 10, 1.0, 1.0, 8, 0.12, "T2 R3 cross-material, hod <= 1.0",
            "the demoted leg probed at its longest transfer (50 -> 10 nm, "
            "g = -0.699) in the band where it held (hod 1.0: Au~Si to "
            "0.3%); ALSO the candidate champion-beater — Si beat Au at "
            "every corner overlap"),
        row("SiO2", 25, 0.5, 1.6, 16, 0.20, "T2 R3 cross-material, hod >= 1.3",
            "maps the material-dependence that broke the v3 gate: the "
            "corner ratio orders by coupling strength (Au 0.730 < Si "
            "0.844 at 25/50 nm) — does SiO2 (weakest coupler) continue "
            "the ordering above Si?",
            extra={"alternatives": {
                "Au-like ratio x0.72956": round(corner16 * au_r, 3),
                "Si-like ratio x0.84414": round(corner16 * si_r, 3),
                "own-trend (SiO2 hod1.0 ratio x mean measured corner "
                "decay)": round(corner16 * sio2_r10 * decay, 3)},
                "ordering_hypothesis": "eta_true >= Si-like value "
                "(coupling-strength ordering); landing at/below Au-like "
                "would falsify the ordering, not just the mean"}),
    ]
    return {
        "purpose": "hybrid-v3.1 pre-registered confirmation gate "
                   "(sweep-008 or whichever sweep next measures these)",
        "date": "2026-07-18",
        "model": "hybrid v3.1 (class HybridV31; eta_ridge.json 'v3_1')",
        "fit_pool": "sweeps 2-7, finest-ny, G8-benign accepted",
        "rederivation": {
            "trigger": "sweep-007 gate T1 FAIL (Si-25 corner 13.57% > 7%)",
            "changes": [
                "R3 tier split: same-material stays T1; cross-material "
                "demoted to T2 with per-band thresholds (the uniform 7% "
                "T1 threshold was wrong for cross-material transfers)",
                "R4 g>0: lin form alone, support extended to g<=+0.301 "
                "(sweep-007 discriminator: lin 1.8% / quad 18.6%)",
                "R1b hod-matched mesh lift added (shifts group by hod, "
                "not lod)",
                "hod_max fraction anchor recorded: eta/eta_pfa = 0.457 "
                "at the 50 nm min-gap floor (other gaps stay "
                "T4-with-alternatives)"],
            "form_refit": {"lin_A": float(model.lin_A),
                           "quad_a": float(model.quad_a),
                           "quad_b": float(model.quad_b),
                           "n_form_points": len(model.form_pts)},
        },
        "thresholds": thresholds,
        "rows_gate": rows,
        "gate": {
            "applies_when": ">= 2 gate rows measured (mesh-converged "
                            "where ny=16 is specified)",
            "pass": "every measured gate row within its per-leg "
                    "threshold AND median over measured gate rows <= 7%",
            "on_pass": "v3.1 provisional -> confirmed in eta_ridge.json",
            "on_fail": "the failing leg is demoted one tier (T2 -> "
                       "T4-with-alternatives); v3.1 stays provisional; "
                       "re-derive again — thresholds only ever move to "
                       "match measured errors, never to rescue a rule",
        },
        "honesty": "committed before any sweep-008 row is measured; "
                   "thresholds derived from sweeps 006-007 observed "
                   "errors and fixed now. The sweep-006 3.03%/9.76% and "
                   "sweep-007 gate verdicts remain frozen elsewhere.",
    }


def main() -> int:
    if "--dry" in sys.argv:
        print("hybrid v3 --dry: fit on sweeps 2-5, reproduce the "
              "sweep-006 pre-registration")
        r = benchmark_sweep006()
        ok = (abs(r["frozen_median"] - 0.0303) < 5e-4
              and abs(r["frozen_max"] - 0.0976) < 5e-4)
        print("[dry] frozen benchmark "
              + ("REPRODUCED (3.03%/9.76%)" if ok else
                 f"MISMATCH: {r['frozen_median']:.4%}/{r['frozen_max']:.4%}"))
        return 0 if ok else 1
    if "--prereg8" in sys.argv:
        out = prereg_sweep008()
        dest = DATA / "sweep-008-hybrid-prereg.json"
        if dest.exists():
            print(f"{dest.relative_to(REPO)} already exists — frozen "
                  "preregs are never overwritten; delete deliberately "
                  "if a re-derivation supersedes it")
            return 1
        dest.write_text(json.dumps(out, indent=1) + "\n")
        for r in out["rows_gate"]:
            print(f"  {r['material']:4s} {r['gap_nm']:>3}nm "
                  f"lod={r['lam_over_d']:<5g}hod={r['h_over_d']:<4g}"
                  f"ny{r['ny_per_lam']:<3} pred={r['eta_pred']:8.4f} "
                  f"[{r['rule']}/{r['tier']}] thr<={r['pass_threshold']:.0%}")
        print(f"wrote {dest.relative_to(REPO)}")
        return 0
    if "--prereg" in sys.argv:
        out = prereg_sweep007()
        dest = DATA / "sweep-007-hybrid-prereg.json"
        if dest.exists():
            print(f"{dest.relative_to(REPO)} already exists — frozen "
                  "preregs are never overwritten")
            return 1
        dest.write_text(json.dumps(out, indent=1) + "\n")
        for r in out["rows_trusted"]:
            print(f"  {r['material']:4s} {r['gap_nm']:>3}nm "
                  f"lod={r['lam_over_d']:<5g}hod={r['h_over_d']:<4g}"
                  f"ny{r['ny_per_lam']:<3} pred={r['eta_pred']:8.4f} "
                  f"[{r['rule']}/{r['tier']}] thr<={r['pass_threshold']:.0%}")
        nt = out["row_no_trust"]
        print(f"  {nt['material']:4s} {nt['gap_nm']:>3}nm "
              f"lod={nt['lam_over_d']:<5g}hod={nt['h_over_d']:<4g}"
              f"ny{nt['ny_per_lam']:<3} NO-TRUST discriminator: "
              f"{nt['alternatives']}")
        print(f"wrote {dest.relative_to(REPO)}")
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
