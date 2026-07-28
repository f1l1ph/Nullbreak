"""Curvature-adaptive profile mesher for T1 free-form geometry (T1-11/T1-12).

Profiles are 1-D corrugation shapes z(y), periodic in y with period
lam = lod * d, extruded along the single periodic axis x exactly as the
validated sweep-002 ribbon protocol. All profile geometry lives in GAP
UNITS: y and z are measured in units of the mean gap d, the period is
``lod`` and the peak-to-peak depth is ``hod`` (so z spans [-hod/2,
+hod/2], keeping the MIN-GAP rule xi_max = 6/(d - h/2) unchanged).
Nanometre-scale features (corner radius, fab floors) need the physical
scale, so constructors that use them take ``gap_nm``.

Profile families (docs/t1-levelset-design.md, staged L1a/L1b):

- :func:`sinusoid` -- the reference family. In :func:`profile_geo` it is
  emitted through the LEGACY generator template, byte-identical to
  ``run_t1_sweep2.geo`` at equal (lam, nwave, lx, amp, ny, nx), so the F1
  regression row reproduces the measured eta = 2.218 geometry exactly.
- :func:`trapezoid` -- depth hod, duty f (ridge fraction at mid-height),
  sidewall angle alpha (deg from the base plane; 90 = vertical), corner
  radius r_nm. Built as an exact piecewise chain (lines + circular-arc
  fillets); infeasible parameter combinations (fillet does not fit,
  C2 lateral floors violated) raise ValueError -- constraints are encoded
  in the parameterization, never post-hoc.
- :func:`sawtooth` -- asymmetric triangle (rise fraction != 1/2), apex
  and trough filleted at r_nm. The G9 mirror-consistency probe.
- :func:`fourier` -- z(y) = sum_k a_k cos(2 pi k y / lam + phi_k),
  phi_1 = 0 (translation gauge), K <= 5 (L1b).

Curvature-adaptive sampling (:func:`sample_profile`): node spacing is
small where curvature is large. Piecewise profiles get exact per-piece
counts -- arcs at spacing <= r/elems_per_r ("minimum 4 elements per
corner radius", the ny-equivalent knob), straight pieces at the ny base
spacing lam/ny in y-projection (steep walls span little y, so flat
facets need no refinement -- the quiet advantage of squared profiles).
Smooth profiles are sampled with density along arc length proportional
to 1/h(s), h(s) = clip(rho(s)/elems_per_r, feature-floor, lam/ny).

Mesh output (:func:`profile_geo`): a gmsh .geo string -- points carrying
their local target size, a Spline through them, the same ribbon
extrusion / msh2 / Layers{Nx} as sweeps 002-007 -- plus a metadata dict
with the panel estimate and the budget verdict. Panel budget: the
sweep-007 ny16 envelope is 384 total panels (192 corr + 192 flat,
~3900 s/row measured); N^2 cost scaling to the ny16 timeout (10.8 ks)
admits ~640 total panels, the hard pre-Docker rejection cap.

Validation gates (bool + detail, wired into the batch/optimizer runners):
G-sin (:func:`g_sin_check`), G-PFA (:func:`g_pfa_check`, suspect above
1.3x the profile PFA integral), G9 (:func:`g9_check`, mirror
consistency; the counter-plate is flat so eta[z(y)] == eta[z(-y)] is an
exact physical symmetry).
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field

import numpy as np

# --- fab + protocol constants --------------------------------------------------
MIN_FEATURE_NM = 5.0     # C1 min local gap / min corner radius (hard fab floor)
MIN_LATERAL_NM = 10.0    # C2 min lateral feature: f*lam, (1-f)*lam, lam/K
MAX_FOURIER_K = 5        # L1b spectral cutoff
ELEMS_PER_R = 4          # min elements per corner radius (ny-equivalent knob)
NX = 3                   # extrusion layers (sweep-002 protocol constant)
MAX_TRUSTED_SLOPE = 8.0  # sweep-007 rule: ny8 is mesh-soft above this slope

# Panel budget: sweep-007 ny16 envelope = 384 total panels (~3900 s/row
# measured on this box); N^2 wall-time scaling from 950 s @ 192 panels
# reaches the ny16 timeout (10.8 ks) near 640 panels -> hard cap.
PANEL_CAP_TOTAL = 720  # bumped from 640 on 2026-07-27: stale after timeout raised to 21.6-43.2ks (est 3.3h at 684 panels)
ETA_SIN_REF = 2.218      # measured (Au, 50 nm, lam/d=1, h/d=1.0), sweep-002


def cost_est_s(total_panels: float) -> float:
    """Planning-aid wall-time estimate: N^2 scaling from 950 s @ 192 panels."""
    return 950.0 * (total_panels / 192.0) ** 2


# --- profile representation ----------------------------------------------------
@dataclass
class Profile:
    """A periodic corrugation profile in gap units.

    Exactly one of ``pieces`` (piecewise-exact chain for trapezoid/sawtooth)
    or ``zfn`` (smooth z(y) callable for sinusoid/fourier) is set.
    """

    kind: str
    name: str
    lod: float
    hod: float
    params: dict
    pieces: list | None = None
    zfn: object | None = None
    gap_nm: float | None = None
    _dense: tuple | None = field(default=None, repr=False, compare=False)

    def dense(self, n: int = 4096):
        """Dense (y, z) polyline over one period, endpoints included."""
        if self._dense is None:
            if self.pieces is not None:
                ys, zs = [], []
                for i, piece in enumerate(self.pieces):
                    py, pz = _sample_piece(piece, max(8, n // len(self.pieces)))
                    if i:  # drop shared joint
                        py, pz = py[1:], pz[1:]
                    ys.append(py)
                    zs.append(pz)
                self._dense = (np.concatenate(ys), np.concatenate(zs))
            else:
                y = np.linspace(0.0, self.lod, n + 1)
                self._dense = (y, np.asarray(self.zfn(y), dtype=float))
        return self._dense

    def max_z(self) -> float:
        return float(self.dense()[1].max())

    def min_z(self) -> float:
        return float(self.dense()[1].min())

    def eta_pfa(self) -> float:
        """PFA reference eta_pfa[z] = (1/lam) int dy d^3/(d - z(y))^3.

        PEC scaling, z in gap units. Midpoint rule on the dense polyline;
        vertical wall segments carry zero y-measure and drop out correctly.
        """
        y, z = self.dense()
        if z.max() >= 1.0:
            raise ValueError("profile touches the counter-plate (max z >= d)")
        dy = np.diff(y)
        zmid = 0.5 * (z[1:] + z[:-1])
        return float(np.sum(dy / (1.0 - zmid) ** 3) / self.lod)

    def max_slope(self) -> float:
        y, z = self.dense()
        dy, dz = np.diff(y), np.diff(z)
        mask = dy > 1e-12 * self.lod
        if not mask.any():
            return math.inf
        return float(np.max(np.abs(dz[mask] / dy[mask])))

    def mirror(self) -> "Profile":
        """The y -> -y mirrored profile (same eta by physical symmetry: G9)."""
        L = self.lod
        if self.pieces is not None:
            mirrored = []
            for piece in reversed(self.pieces):
                if piece[0] == "line":
                    _, p0, p1 = piece
                    mirrored.append(("line", (L - p1[0], p1[1]),
                                     (L - p0[0], p0[1])))
                else:
                    _, c, r, th0, dth = piece
                    mirrored.append(("arc", (L - c[0], c[1]), r,
                                     math.pi - th0 - dth, dth))
            geom = {"pieces": mirrored}
        else:
            zf = self.zfn
            geom = {"zfn": lambda y: zf((L - np.asarray(y)) % L)}
        return Profile(kind=self.kind, name=self.name + "~m", lod=self.lod,
                       hod=self.hod, params={**self.params, "mirrored": True},
                       gap_nm=self.gap_nm, **geom)

    def describe(self) -> dict:
        """Hash-stable description (params rounded to kill float jitter)."""
        return {"kind": self.kind, "name": self.name,
                "lod": round(self.lod, 10), "hod": round(self.hod, 10),
                "params": {k: (round(v, 10) if isinstance(v, float) else v)
                           for k, v in self.params.items()}}


def _sample_piece(piece, n):
    if piece[0] == "line":
        _, p0, p1 = piece
        t = np.linspace(0.0, 1.0, n + 1)
        return (p0[0] + t * (p1[0] - p0[0]), p0[1] + t * (p1[1] - p0[1]))
    _, c, r, th0, dth = piece
    th = th0 + np.linspace(0.0, 1.0, n + 1) * dth
    return (c[0] + r * np.cos(th), c[1] + r * np.sin(th))


def _fillet_chain(points, r, lod):
    """Fillet the interior vertices of an open polyline chain with radius r.

    ``points`` = [S, V1, ..., Vk, E]; S and E must lie on straight
    continuations across the period seam (no corner there). Returns the
    piece list; raises ValueError when a fillet does not fit its segments.
    """
    pts = [np.asarray(p, dtype=float) for p in points]
    pieces, cur = [], pts[0]
    for i in range(1, len(pts) - 1):
        a, v, b = pts[i - 1], pts[i], pts[i + 1]
        u1 = (v - a) / np.linalg.norm(v - a)
        u2 = (b - v) / np.linalg.norm(b - v)
        cosang = float(np.clip(np.dot(u1, u2), -1.0, 1.0))
        turn = math.acos(cosang)
        if turn < 1e-9:            # collinear: no corner
            continue
        tdist = r * math.tan(turn / 2.0)
        if tdist > np.linalg.norm(v - cur) + 1e-12:
            raise ValueError(
                f"corner radius {r!r} (gap units) does not fit: tangent "
                f"offset {tdist:.4g} exceeds inbound segment "
                f"{np.linalg.norm(v - cur):.4g} at vertex {i}")
        if tdist > np.linalg.norm(b - v) + 1e-12:
            raise ValueError(
                f"corner radius {r!r} (gap units) does not fit: tangent "
                f"offset {tdist:.4g} exceeds outbound segment "
                f"{np.linalg.norm(b - v):.4g} at vertex {i}")
        t1, t2 = v - u1 * tdist, v + u2 * tdist
        cross = u1[0] * u2[1] - u1[1] * u2[0]
        n_hat = (np.array([-u1[1], u1[0]]) if cross > 0
                 else np.array([u1[1], -u1[0]]))
        centre = t1 + r * n_hat
        th1 = math.atan2(t1[1] - centre[1], t1[0] - centre[0])
        th2 = math.atan2(t2[1] - centre[1], t2[0] - centre[0])
        dth = th2 - th1
        while dth > math.pi:
            dth -= 2 * math.pi
        while dth < -math.pi:
            dth += 2 * math.pi
        if np.linalg.norm(t1 - cur) > 1e-12 * lod:
            pieces.append(("line", tuple(cur), tuple(t1)))
        pieces.append(("arc", tuple(centre), r, th1, dth))
        cur = t2
    end = pts[-1]
    if float(np.dot(end - cur, end - pts[-2])) < -1e-12:
        raise ValueError("fillets overran the period end segment")
    if np.linalg.norm(end - cur) > 1e-12 * lod:
        pieces.append(("line", tuple(cur), tuple(end)))
    return pieces


# --- profile constructors ------------------------------------------------------
def sinusoid(hod: float, lod: float) -> Profile:
    """Reference sinusoid z = (hod/2) sin(2 pi y / lod).

    Meshed via the legacy sweep-002 generator template in
    :func:`profile_geo` (byte-identical geometry at equal parameters).
    """
    h2 = hod / 2.0
    return Profile(kind="sinusoid", name=f"sin-hod{hod:g}", lod=lod, hod=hod,
                   params={"hod": hod},
                   zfn=lambda y: h2 * np.sin(2.0 * np.pi * np.asarray(y) / lod))


def trapezoid(hod: float, lod: float, f: float, alpha_deg: float,
              r_nm: float, gap_nm: float = 50.0) -> Profile:
    """Trapezoid family (L1a): depth hod, duty f, sidewall alpha, fillet r.

    Duty f is the ridge fraction measured at mid-height (f = 0.5 with
    alpha -> 90 is the square wave of the design-doc PFA table). One
    period starts at the bottom-flat midpoint so the seam is corner-free.
    Raises ValueError for parameter sets violating C2 fab floors or whose
    fillets do not fit -- manufacturable-by-construction search space.
    """
    lam_nm = lod * gap_nm
    if r_nm < MIN_FEATURE_NM - 1e-9:
        raise ValueError(f"corner radius {r_nm} nm < {MIN_FEATURE_NM} nm floor")
    if f * lam_nm < MIN_LATERAL_NM - 1e-9 or (1 - f) * lam_nm < MIN_LATERAL_NM - 1e-9:
        raise ValueError(f"C2: duty {f} at lam={lam_nm:g} nm violates the "
                         f"{MIN_LATERAL_NM} nm lateral floor")
    if not 0.0 < alpha_deg <= 90.0:
        raise ValueError(f"sidewall angle {alpha_deg} deg outside (0, 90]")
    L, h2 = lod, hod / 2.0
    a = math.radians(alpha_deg)
    w = 0.0 if alpha_deg == 90.0 else hod / math.tan(a)
    top = f * L - w
    b = ((1 - f) * L - w) / 2.0
    if top <= 0 or b <= 0:
        raise ValueError(f"sidewall angle {alpha_deg} deg leaves no flat at "
                         f"duty {f} (run w={w:.4g}, top={top:.4g}, half-bottom"
                         f"={b:.4g} gap units)")
    r_g = r_nm / gap_nm
    chain = [(0.0, -h2), (b, -h2), (b + w, h2), (b + w + top, h2),
             (b + 2 * w + top, -h2), (L, -h2)]
    pieces = _fillet_chain(chain, r_g, L)
    return Profile(kind="trapezoid",
                   name=f"trap-hod{hod:g}-f{f:g}-a{alpha_deg:g}-r{r_nm:g}",
                   lod=lod, hod=hod,
                   params={"hod": hod, "f": f, "alpha_deg": alpha_deg,
                           "r_nm": r_nm, "gap_nm": gap_nm},
                   pieces=pieces, gap_nm=gap_nm)


def sawtooth(hod: float, lod: float, rise: float = 0.75,
             r_nm: float = MIN_FEATURE_NM, gap_nm: float = 50.0) -> Profile:
    """Asymmetric triangle: rises over ``rise`` of the period, falls over
    the rest; apex and trough filleted at r_nm. The G9 mirror probe."""
    if not 0.0 < rise < 1.0 or rise == 0.5:
        raise ValueError(f"rise fraction {rise} must be in (0,1), != 0.5 "
                         "(0.5 is a symmetric triangle, not a sawtooth)")
    L, h2 = lod, hod / 2.0
    r_g = r_nm / gap_nm
    # period starts mid-rise at z = 0: seam is on a straight segment
    chain = [(0.0, 0.0), (rise * L / 2.0, h2), (L - rise * L / 2.0, -h2),
             (L, 0.0)]
    pieces = _fillet_chain(chain, r_g, L)
    return Profile(kind="sawtooth", name=f"saw-hod{hod:g}-rise{rise:g}",
                   lod=lod, hod=hod,
                   params={"hod": hod, "rise": rise, "r_nm": r_nm,
                           "gap_nm": gap_nm},
                   pieces=pieces, gap_nm=gap_nm)


def fourier(coeffs, lod: float, gap_nm: float | None = None) -> Profile:
    """Fourier profile (L1b): z(y) = sum_k a_k cos(2 pi k y / lod + phi_k).

    ``coeffs`` is a sequence of a_k (phi_k = 0) or (a_k, phi_k) pairs,
    k = 1..K <= 5, amplitudes in gap units. phi_1 must be 0 (translation
    gauge). C2 spectral floor lam/K >= 10 nm enforced when gap_nm given.
    """
    parsed = []
    for c in coeffs:
        parsed.append((float(c), 0.0) if np.isscalar(c)
                      else (float(c[0]), float(c[1])))
    if not 1 <= len(parsed) <= MAX_FOURIER_K:
        raise ValueError(f"need 1..{MAX_FOURIER_K} Fourier coefficients, "
                         f"got {len(parsed)}")
    if abs(parsed[0][1]) > 1e-12:
        raise ValueError("phi_1 must be 0 (translation gauge)")
    if gap_nm is not None:
        lam_nm = lod * gap_nm
        if lam_nm / len(parsed) < MIN_LATERAL_NM - 1e-9:
            raise ValueError(f"C2 spectral floor: lam/K = "
                             f"{lam_nm / len(parsed):.3g} nm < {MIN_LATERAL_NM} nm")

    def zfn(y):
        y = np.asarray(y, dtype=float)
        return sum(a * np.cos(2.0 * np.pi * (k + 1) * y / lod + phi)
                   for k, (a, phi) in enumerate(parsed))

    zf = zfn(np.linspace(0.0, lod, 4097))
    prof = Profile(kind="fourier", name=f"fourier-K{len(parsed)}",
                   lod=lod, hod=float(zf.max() - zf.min()),
                   params={"coeffs": [list(c) for c in parsed]},
                   zfn=zfn, gap_nm=gap_nm)
    return prof


# --- constraint validation (C1/C2, reported not silently clipped) --------------
def validate_constraints(profile: Profile, gap_nm: float) -> tuple[bool, dict]:
    """C1 min local gap + slope-trust report for a profile at a physical gap."""
    min_gap_nm = (1.0 - profile.max_z()) * gap_nm
    detail = {"min_gap_nm": min_gap_nm, "max_slope": profile.max_slope(),
              "slope_trust_bound": MAX_TRUSTED_SLOPE}
    ok = min_gap_nm >= MIN_FEATURE_NM - 1e-9
    if not ok:
        detail["violation"] = (f"C1: min local gap {min_gap_nm:.2f} nm < "
                               f"{MIN_FEATURE_NM} nm")
    return ok, detail


# --- curvature-adaptive sampling ----------------------------------------------
def sample_profile(profile: Profile, ny: int = 8,
                   elems_per_r: int = ELEMS_PER_R,
                   gap_nm: float | None = None):
    """Adaptive samples over ONE period: (y, z, lc) arrays in gap units.

    lc is the local target element size handed to gmsh (average distance
    to the neighbouring samples). Endpoints y=0 and y=lod are included.
    """
    L = profile.lod
    base = L / ny
    gap_nm = gap_nm if gap_nm is not None else profile.gap_nm
    if profile.pieces is not None:
        py_all, pz_all = [], []
        first = True
        for piece in profile.pieces:
            if piece[0] == "line":
                _, p0, p1 = piece
                dy, dz = p1[0] - p0[0], p1[1] - p0[1]
                n = max(1, math.ceil(abs(dy) / base))
                if abs(dz) > abs(dy):          # steep wall: floor of 2
                    n = max(2, n)
            else:
                _, _c, r, _th0, dth = piece
                arclen = r * abs(dth)
                n = max(elems_per_r, math.ceil(arclen * elems_per_r / r))
            py, pz = _sample_piece(piece, n)
            if not first:
                py, pz = py[1:], pz[1:]
            py_all.append(py)
            pz_all.append(pz)
            first = False
        y = np.concatenate(py_all)
        z = np.concatenate(pz_all)
    else:
        m = 4096
        yf = np.linspace(0.0, L, m + 1)
        zf = np.asarray(profile.zfn(yf), dtype=float)
        dz = np.gradient(zf, yf)
        d2z = np.gradient(dz, yf)
        kappa = np.abs(d2z) / (1.0 + dz ** 2) ** 1.5
        rho = 1.0 / np.maximum(kappa, 1e-12)
        floor = ((MIN_FEATURE_NM / gap_nm) / elems_per_r
                 if gap_nm else base / 8.0)
        h = np.clip(rho / elems_per_r, floor, base)
        ds = np.sqrt(1.0 + dz ** 2)
        mu = np.concatenate([[0.0], np.cumsum(
            0.5 * (ds[1:] / h[1:] + ds[:-1] / h[:-1]) * np.diff(yf))])
        n_elem = max(ny, math.ceil(mu[-1]))
        y = np.interp(np.linspace(0.0, mu[-1], n_elem + 1), mu, yf)
        y[0], y[-1] = 0.0, L
        z = np.asarray(profile.zfn(y), dtype=float)
    # Sliver merge (2026-07-18 F4 incident): fillet tangents can leave a
    # sub-nm residual straight whose sample points sit nearly coincident
    # with the arc endpoints — the extruded panels are degenerate slivers
    # and scuff's panel integration grinds (FIPPI irregularities, a >10x
    # slowdown measured on duty-0.7). Drop interior points closer than
    # half the corner target spacing to their kept predecessor; geometry
    # deviation is below the 5 nm fab floor by construction.
    eps = 0.5 * ((MIN_FEATURE_NM / gap_nm) / elems_per_r if gap_nm
                 else base / (2 * elems_per_r))
    keep = [0]
    for i in range(1, len(y) - 1):
        if math.hypot(y[i] - y[keep[-1]], z[i] - z[keep[-1]]) >= eps:
            keep.append(i)
    keep.append(len(y) - 1)
    if len(keep) >= 3 and math.hypot(y[keep[-2]] - y[-1],
                                     z[keep[-2]] - z[-1]) < eps:
        keep.pop(-2)
    y, z = y[keep], z[keep]
    seg = np.sqrt(np.diff(y) ** 2 + np.diff(z) ** 2)
    lc = np.empty_like(y)
    lc[0], lc[-1] = seg[0], seg[-1]
    lc[1:-1] = 0.5 * (seg[1:] + seg[:-1])
    return y, z, lc


# --- .geo generation -----------------------------------------------------------
def _legacy_sinusoid_geo(lam_um, nwave, lx_um, amp_um, ny_per_lam=8, nx=NX):
    """The sweep-002 generator template, byte-identical to run_t1_sweep2.geo."""
    ly = nwave * lam_um
    ny = ny_per_lam * nwave
    return f"""Mesh.MshFileVersion = 2.2;
lam={lam_um!r}; Ny={ny}; Ly={ly!r}; Nx={nx}; Lx={lx_um!r};
pi=3.14159265358979;
For j In {{0:Ny}}
  y=j*Ly/Ny;
  Point(1+j)={{0, y, ({amp_um!r})*Sin(2*pi*y/lam), 1.0}};
EndFor
For j In {{0:Ny-1}}
  Line(1+j)={{1+j,2+j}};
EndFor
Extrude {{Lx,0,0}}{{ Line{{1:Ny}}; Layers{{Nx}}; }}
"""


def flat_geo(gap_nm, lod, nwave=2, ny=8, nx=NX):
    """Flat counter-plate / baseline mesh (legacy template, amp = 0)."""
    d_um = gap_nm / 1000.0
    lam_um = lod * d_um
    return _legacy_sinusoid_geo(lam_um, nwave, 2.0 * d_um, 0.0, ny, nx)


def profile_geo(profile: Profile, gap_nm: float, nwave: int = 2, ny: int = 8,
                nx: int = NX, elems_per_r: int = ELEMS_PER_R,
                lx_um: float | None = None):
    """Generate the corrugated-surface .geo string + mesh metadata.

    Sinusoids take the LEGACY path (byte-identical to run_t1_sweep2.geo);
    everything else is adaptively sampled and emitted as a gmsh Spline
    through points carrying their local target size, then extruded with
    the standard ribbon protocol. Returns (geo_text, meta); meta carries
    the panel estimate and the pre-Docker budget verdict.
    """
    d_um = gap_nm / 1000.0
    lam_um = profile.lod * d_um
    if lx_um is None:
        lx_um = 2.0 * d_um
    if profile.kind == "sinusoid":
        amp_um = (profile.hod * d_um) / 2.0
        txt = _legacy_sinusoid_geo(lam_um, nwave, lx_um, amp_um, ny, nx)
        n_elem, n_pts, path = ny * nwave, ny * nwave + 1, "legacy"
    else:
        y1, z1, lc1 = sample_profile(profile, ny, elems_per_r, gap_nm)
        ys = [y1[:-1] + p * profile.lod for p in range(nwave)]
        y = np.concatenate(ys + [[nwave * profile.lod]]) * d_um
        z = np.concatenate([z1[:-1]] * nwave + [[z1[-1]]]) * d_um
        lc = np.concatenate([lc1[:-1]] * nwave + [[lc1[-1]]]) * d_um
        n_pts = len(y)
        n_elem = n_pts - 1
        lines = ["Mesh.MshFileVersion = 2.2;",
                 f"// NULLBREAK adaptive profile: {profile.name} "
                 f"(ny={ny}, elems_per_r={elems_per_r}, nwave={nwave})",
                 f"Lx={float(lx_um)!r}; Nx={nx};"]
        for i in range(n_pts):
            lines.append(f"Point({i + 1})={{0, {float(y[i])!r}, "
                         f"{float(z[i])!r}, {float(lc[i])!r}}};")
        lines.append(f"Spline(1)={{1:{n_pts}}};")
        lines.append("Extrude {Lx,0,0}{ Line{1}; Layers{Nx}; }")
        txt, path = "\n".join(lines) + "\n", "spline"
    panels_corr = 2 * nx * n_elem
    panels_flat = 2 * nx * ny * nwave
    total = panels_corr + panels_flat
    meta = {"profile": profile.describe(), "path": path, "ny": ny,
            "nwave": nwave, "nx": nx, "elems_per_r": elems_per_r,
            "n_pts": n_pts, "n_elem_corr": n_elem,
            "panels_corr_est": panels_corr, "panels_flat": panels_flat,
            "panels_total_est": total, "panel_cap_total": PANEL_CAP_TOTAL,
            "within_budget": total <= PANEL_CAP_TOTAL,
            "cost_est_s": round(cost_est_s(total), 1)}
    return txt, meta


def count_msh_triangles(msh_text: str) -> int:
    """Count type-2 (triangle) elements in a gmsh msh2 file's text."""
    elems = msh_text.split("$Elements")[1].splitlines()
    return sum(1 for ln in elems
               if len(ln.split()) >= 8 and ln.split()[1] == "2")


# --- validation gates (bool + detail) -----------------------------------------
def g_sin_check(eta_measured: float, tol: float = 0.05):
    """G-sin: generator regression vs the measured sinusoid anchor 2.218."""
    dev = abs(eta_measured - ETA_SIN_REF) / ETA_SIN_REF
    return dev <= tol, {"gate": "G-sin", "eta": eta_measured,
                        "ref": ETA_SIN_REF, "dev": dev, "tol": tol}


def g_pfa_check(profile: Profile, eta_measured: float,
                suspect_factor: float = 1.3):
    """G-PFA: measured eta vs the profile PFA integral; suspect above 1.3x."""
    ep = profile.eta_pfa()
    ratio = eta_measured / ep
    ok = 0.0 < eta_measured and ratio <= suspect_factor
    return ok, {"gate": "G-PFA", "eta": eta_measured, "eta_pfa": ep,
                "ratio": ratio, "suspect_above": suspect_factor}


def g9_check(eta_forward: float, eta_mirror: float, tol: float = 0.05):
    """G9: mirror consistency eta[z(y)] == eta[z(-y)] (flat counter-plate)."""
    dev = abs(eta_forward - eta_mirror) / abs(eta_forward)
    return dev <= tol, {"gate": "G9", "eta_forward": eta_forward,
                        "eta_mirror": eta_mirror, "dev": dev, "tol": tol}
