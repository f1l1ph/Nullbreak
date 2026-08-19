#!/usr/bin/env python
"""
N5 — driven-cavity local redistribution (Q-3, 2026-08-06).

Question (theorist report 2026-08-05 §N5): can a driven/squeezed 1D cavity
hold the TIME-AVERAGED local energy density rho(x0) below the static-cavity
Casimir baseline at x0?  Global average may go up (DCE); the question is
purely about sustained local redistribution.

Model
-----
Massless scalar on [0, L], Dirichlet ends, quantized in the static modes
f_n(x) = sqrt(2/L) sin(n pi x / L), omega_n = n pi / L  (hbar = c = 1).
Quadratures a_n = (x_n + i p_n)/sqrt(2):

    phi(x) = sum_n f_n(x) x_n / sqrt(omega_n)
    pi(x)  = sum_n f_n(x) sqrt(omega_n) p_n

Drive: a modulated dielectric slab (Laehteenmaeki-class DCE hardware),
eps(x, t) = 1 + delta0 * g(x) * s(t) with g a Gaussian bump and
s(t) = sin(w_d t + phi_d).  To first order in delta0:

    H(t) = H0 - (delta0 s(t) / 2) * Integral g(x) pi(x)^2 dx
         = (1/2) [ x^T B x + p^T A(t) p ]
    B = diag(omega),   A(t) = diag(omega) - delta0 s(t) K
    K_jk = sqrt(omega_j omega_k) G_jk c_j c_k,   G_jk = Integral g f_j f_k

c_j = exp(-(omega_j/Omega_c)^2) is a UV rolloff modelling the finite
bandwidth of any physical modulation (a real material cannot be modulated
at frequencies far above its electronic response; without the rolloff a
nondispersive eps(t) quench pumps every mode equally and the mode sum for
rho at a point is cutoff-dominated — unphysical).

Observable: rho(x, t) = <:T00(x):> normal-ordered against the STATIC cavity
vacuum, i.e. exactly the excess over the static Casimir baseline:

    rho(x,t) = 1/2 [ u(x)^T (Vpp - I/2) u(x) + v(x)^T (Vxx - I/2) v(x) ]
    u_j = sqrt(omega_j) f_j(x),  v_j = f_j'(x)/sqrt(omega_j)

rho is LINEAR in the covariance matrix V, so any time average of rho is
rho evaluated on the time-averaged V.

Exact invariant (hard gate, F3-class): Integral rho dx = <:H0:> >= 0 for
every physical state — redistribution is allowed, creation of net negative
total energy is a bug.

Dynamics: Gaussian states are closed under quadratic H(t) (+ linear
damping), so everything is exact symplectic covariance evolution:

    dV/dt = M(t) V + V M(t)^T + D,   M = [[ -k/2 I, A(t)],[-B, -k/2 I]]
    D = kappa/2 I  (vacuum bath; kappa = 0 -> D = 0)

Floquet: integrate the propagator Phi(t) and inhomogeneous term C(t) over
one drive period; long-time behaviour from powers of the period map.

Free-evolution theorem (proved in the report, checked numerically here):
with no drive the infinite-time average of rho(x0) is
sum_n Nbar_n w_n(x0) with w_n(x0) = (omega_n f_n^2 + f_n'^2/omega_n)/2 > 0,
so NO initial state (however squeezed) sustains rho_bar(x0) < 0.  Only a
drive can, via DC components of anomalous correlators — the open question
N5 asks about, answered numerically below.

CPU-only.  No Docker.
"""

from __future__ import annotations

import argparse
import json
import time
from dataclasses import dataclass, asdict, replace
from pathlib import Path

import numpy as np
from numpy import pi
from scipy.integrate import solve_ivp
from scipy.linalg import eig, sqrtm, solve_discrete_lyapunov

REPO = Path(__file__).resolve().parents[1]
OUTDIR = REPO / "data" / "artifacts" / "n5"
OUTDIR6 = REPO / "data" / "artifacts" / "n6"

# ----------------------------------------------------------------------
# Cavity
# ----------------------------------------------------------------------

@dataclass
class Cavity:
    N: int = 40
    L: float = 1.0

    @property
    def omega(self) -> np.ndarray:
        return np.arange(1, self.N + 1) * pi / self.L

    def f(self, xs: np.ndarray) -> np.ndarray:
        """Mode functions, shape (N, nx)."""
        n = np.arange(1, self.N + 1)[:, None]
        return np.sqrt(2.0 / self.L) * np.sin(n * pi * np.atleast_1d(xs)[None, :] / self.L)

    def fp(self, xs: np.ndarray) -> np.ndarray:
        """d/dx mode functions, shape (N, nx)."""
        n = np.arange(1, self.N + 1)[:, None]
        k = n * pi / self.L
        return np.sqrt(2.0 / self.L) * k * np.cos(k * np.atleast_1d(xs)[None, :])


@dataclass
class Drive:
    delta0: float = 0.1          # modulation depth of eps
    wd: float = 2.35 * pi        # drive angular frequency (omega_1 = pi)
    phi_d: float = 0.0           # drive phase
    x_c: float = 0.2             # slab centre
    w: float = 0.08              # slab Gaussian width
    Omega_c: float = 10.0 * pi   # UV rolloff of the modulation coupling
    kappa: float = 0.0           # cavity damping rate of mode 1 (T = 0 bath)
    kappa_exp: float = 0.0       # kappa_n = kappa * (omega_n/omega_1)^kappa_exp


def slab_g(xs: np.ndarray, drv: Drive) -> np.ndarray:
    return np.exp(-((xs - drv.x_c) ** 2) / (2.0 * drv.w ** 2))


def damping_shape(cav: Cavity, drv: Drive) -> np.ndarray:
    """kappa_n / kappa over the 2N quadratures (x_1..x_N, p_1..p_N).

    kappa_exp = 0 -> uniform loss (all modes leak at the same rate, the N5
    convention).  kappa_exp = 1 -> "ohmic" Q-constant loss (kappa_n ~ omega_n),
    the other physically natural mirror-transmission scaling.
    """
    s = (cav.omega / cav.omega[0]) ** drv.kappa_exp
    return np.concatenate([s, s])


def build_K(cav: Cavity, drv: Drive, nx: int = 4001) -> np.ndarray:
    """K_jk = sqrt(w_j w_k) * Int g f_j f_k dx * c_j c_k."""
    xs = np.linspace(0.0, cav.L, nx)
    F = cav.f(xs)                          # (N, nx)
    g = slab_g(xs, drv)
    G = np.trapezoid(F[:, None, :] * F[None, :, :] * g[None, None, :], xs, axis=2)
    w = cav.omega
    c = np.exp(-((w / drv.Omega_c) ** 2))
    return np.sqrt(np.outer(w, w)) * G * np.outer(c, c)


# ----------------------------------------------------------------------
# Floquet covariance dynamics
# ----------------------------------------------------------------------

def sympl_form(N: int) -> np.ndarray:
    """Omega = [[0, I], [-I, 0]] for ordering (x_1..x_N, p_1..p_N)."""
    O = np.zeros((2 * N, 2 * N))
    O[:N, N:] = np.eye(N)
    O[N:, :N] = -np.eye(N)
    return O


def drift(t: float, cav: Cavity, drv: Drive, K: np.ndarray) -> np.ndarray:
    """M(t) such that dR/dt = M R (plus noise for V)."""
    N = cav.N
    A = np.diag(cav.omega) - drv.delta0 * np.sin(drv.wd * t + drv.phi_d) * K
    M = np.zeros((2 * N, 2 * N))
    M[:N, N:] = A
    M[N:, :N] = -np.diag(cav.omega)
    if drv.kappa:
        M -= 0.5 * drv.kappa * np.diag(damping_shape(cav, drv))
    return M


def floquet_period(cav: Cavity, drv: Drive, K: np.ndarray, M_samples: int = 32,
                   rtol: float = 1e-12, atol: float = 1e-14) -> dict:
    """Integrate the propagator Phi and inhomogeneity C over one drive period.

    Returns partial (Phi_j, C_j) at M_samples times spanning [0, T_d]
    (last sample = full period map).  V(t_j + k T_d) = Phi_j Fk V0 Fk^T Phi_j^T + ...
    """
    N2 = 2 * cav.N
    Td = 2.0 * pi / drv.wd
    # The diffusion matrix is D = kappa/2 * diag(shape); at small kappa its
    # entries are O(kappa) and scipy's per-component error control (atol +
    # rtol*|y|) then delivers only ~atol ABSOLUTE accuracy on C.  Because
    # rho = Tr(Q(V - I/2)) is a difference of two O(1e3) numbers, that error
    # is amplified catastrophically once C is accumulated over ~1/(kappa T)
    # periods.  So integrate the SCALED inhomogeneity Chat = C/kappa (entries
    # O(T)) and rescale at the end: relative accuracy ~rtol at every kappa.
    D = 0.5 * np.diag(damping_shape(cav, drv)) if drv.kappa else None

    def rhs(t, y):
        M = drift(t, cav, drv, K)
        Phi = y[: N2 * N2].reshape(N2, N2)
        dPhi = M @ Phi
        if D is None:
            return dPhi.ravel()
        C = y[N2 * N2:].reshape(N2, N2)
        dC = M @ C + C @ M.T + D
        return np.concatenate([dPhi.ravel(), dC.ravel()])

    y0 = np.eye(N2).ravel()
    if D is not None:
        y0 = np.concatenate([y0, np.zeros(N2 * N2)])
    # DOP853 at tight tolerance: the sustained dips of interest are O(1e-6)
    # and RK45 at rtol=1e-10 leaves symplectic error ~4e-8 that aliases into
    # spurious rho ~ 1e-5 (found 2026-08-06; see report §methods).
    t_eval = np.linspace(0.0, Td, M_samples + 1)[1:]        # exclude t=0
    wmax = cav.omega[-1]
    sol = solve_ivp(rhs, (0.0, Td), y0, t_eval=t_eval, rtol=rtol, atol=atol,
                    max_step=min(Td, 2 * pi / wmax) / 8.0, method="DOP853")
    if not sol.success:
        raise RuntimeError(f"Floquet integration failed: {sol.message}")
    Phis = [sol.y[: N2 * N2, i].reshape(N2, N2) for i in range(sol.y.shape[1])]
    Cs = ([drv.kappa * sol.y[N2 * N2:, i].reshape(N2, N2) for i in range(sol.y.shape[1])]
          if D is not None else [np.zeros((N2, N2))] * len(Phis))
    Phi_T, C_T = Phis[-1], Cs[-1]
    mu = np.linalg.eigvals(Phi_T)
    return {
        "Td": Td, "Phis": Phis, "Cs": Cs, "Phi_T": Phi_T, "C_T": C_T,
        "mu_max": float(np.max(np.abs(mu))),
        "stable": bool(np.max(np.abs(mu)) < 1.0 + 1e-7),
    }


def floquet_invariant_state(fl: dict, N: int, tol: float = 1e-7) -> np.ndarray:
    """kappa = 0: Gaussian state invariant under the period map (the 'Floquet
    vacuum').  V = sum_k Re(u_k u_k^dag) over one representative per conjugate
    eigenpair of Phi_T, normalized -i u^dag Omega u = 1."""
    Phi = fl["Phi_T"]
    O = sympl_form(N)
    lam, U = eig(Phi)
    if np.max(np.abs(np.abs(lam) - 1.0)) > 1e-6:
        raise RuntimeError("Phi_T not stable/unitary-spectrum; no invariant state")
    V = np.zeros_like(Phi)
    count = 0
    for k in range(len(lam)):
        u = U[:, k]
        nu = float(np.real(-1j * (np.conj(u) @ (O @ u))))
        if nu > tol:
            u = u / np.sqrt(nu)
            V += np.real(np.outer(u, np.conj(u)))
            count += 1
    if count != N:
        raise RuntimeError(f"symplectic pairing failed: {count} modes != {N}")
    err = float(np.max(np.abs(Phi @ V @ Phi.T - V)))
    if err > 1e-6 * max(1.0, float(np.max(np.abs(V)))):
        raise RuntimeError(f"invariant-state residual too large: {err:.3e}")
    return V


def periodic_steady_state(fl: dict) -> np.ndarray:
    """kappa > 0: unique fixed point of V -> Phi V Phi^T + C."""
    return solve_discrete_lyapunov(fl["Phi_T"], fl["C_T"])


def period_averaged_V(fl: dict, V0: np.ndarray) -> np.ndarray:
    """Average of V(t) over one period of the drive, starting from V0 at t=0
    (V0 must be the periodic state for this to equal the long-time average)."""
    acc = np.zeros_like(V0)
    for Phi_j, C_j in zip(fl["Phis"], fl["Cs"]):
        acc += Phi_j @ V0 @ Phi_j.T + C_j
    return acc / len(fl["Phis"])


def longtime_averaged_V(fl: dict, V0: np.ndarray, K_periods: int) -> np.ndarray:
    """Average of V over K_periods drive periods from an ARBITRARY V0
    (transients not discarded; used for vacuum-start experiments)."""
    Phi_T, C_T = fl["Phi_T"], fl["C_T"]
    acc = np.zeros_like(V0)
    V = V0.copy()
    for _ in range(K_periods):
        acc += period_averaged_V(fl, V)
        V = Phi_T @ V @ Phi_T.T + C_T
    return acc / K_periods


# ----------------------------------------------------------------------
# Observables
# ----------------------------------------------------------------------

def rho_profile(cav: Cavity, V: np.ndarray, xs: np.ndarray) -> np.ndarray:
    """<:T00(x):> relative to the static cavity vacuum. Linear in V."""
    N = cav.N
    w = cav.omega
    u = np.sqrt(w)[:, None] * cav.f(xs)          # (N, nx)
    v = cav.fp(xs) / np.sqrt(w)[:, None]
    dVpp = V[N:, N:] - 0.5 * np.eye(N)
    dVxx = V[:N, :N] - 0.5 * np.eye(N)
    return 0.5 * (np.einsum("jx,jk,kx->x", u, dVpp, u)
                  + np.einsum("jx,jk,kx->x", v, dVxx, v))


def total_energy(cav: Cavity, V: np.ndarray) -> float:
    """Integral rho dx = <:H0:> (exact; must be >= 0 for physical states)."""
    N = cav.N
    return float(0.5 * np.sum(cav.omega * (np.diag(V)[:N] + np.diag(V)[N:] - 1.0)))


def mode_occupations(cav: Cavity, V: np.ndarray) -> np.ndarray:
    N = cav.N
    return 0.5 * (np.diag(V)[:N] + np.diag(V)[N:] - 1.0)


def w_weights(cav: Cavity, xs: np.ndarray) -> np.ndarray:
    """w_n(x) = (omega_n f_n^2 + f_n'^2/omega_n)/2 > 0 — the free-theorem weights."""
    w = cav.omega[:, None]
    return 0.5 * (w * cav.f(xs) ** 2 + cav.fp(xs) ** 2 / w)


# ----------------------------------------------------------------------
# States
# ----------------------------------------------------------------------

def vacuum_V(N: int) -> np.ndarray:
    return 0.5 * np.eye(2 * N)


def squeezed_V(N: int, r: np.ndarray, theta: np.ndarray) -> np.ndarray:
    """Product of single-mode squeezed vacua, V = S (I/2) S^T."""
    S = np.eye(2 * N)
    for n in range(N):
        c, s = np.cos(theta[n] / 2), np.sin(theta[n] / 2)
        R = np.array([[c, -s], [s, c]])
        Sq = R @ np.diag([np.exp(r[n]), np.exp(-r[n])]) @ R.T
        idx = np.array([n, N + n])
        S[np.ix_(idx, idx)] = Sq
    return 0.5 * S @ S.T


def two_mode_squeeze(N: int, i: int, j: int, r: float) -> np.ndarray:
    """Symplectic TMS_{ij}(r)."""
    S = np.eye(2 * N)
    c, s = np.cosh(r), np.sinh(r)
    S[i, i] = S[j, j] = c
    S[i, j] = S[j, i] = s
    S[N + i, N + i] = S[N + j, N + j] = c
    S[N + i, N + j] = S[N + j, N + i] = -s
    return S


def check_physical(V: np.ndarray, N: int, tol: float = 1e-9) -> float:
    """min eig of V + i Omega/2 (>= -tol for a physical Gaussian state)."""
    O = sympl_form(N)
    return float(np.min(np.linalg.eigvalsh(V + 0.5j * O)))


# ----------------------------------------------------------------------
# Free evolution (no drive) — analytic rotations
# ----------------------------------------------------------------------

def free_rotation(cav: Cavity, t: float) -> np.ndarray:
    """Symplectic propagator of H0: per-mode rotation by omega_n t."""
    N = cav.N
    c = np.cos(cav.omega * t)
    s = np.sin(cav.omega * t)
    R = np.zeros((2 * N, 2 * N))
    R[:N, :N] = np.diag(c)
    R[:N, N:] = np.diag(s)
    R[N:, :N] = -np.diag(s)
    R[N:, N:] = np.diag(c)
    return R


def free_window_avg_rho(cav: Cavity, V0: np.ndarray, x0: float, T: float,
                        nt: int = 800) -> float:
    """Finite-window time average of rho(x0) under free evolution."""
    ts = (np.arange(nt) + 0.5) * (T / nt)
    acc = 0.0
    for t in ts:
        R = free_rotation(cav, t)
        acc += rho_profile(cav, R @ V0 @ R.T, np.array([x0]))[0]
    return acc / nt


# ----------------------------------------------------------------------
# Static comparison: ground state of a cavity with a static dielectric bump
# ----------------------------------------------------------------------

def static_ground_V(cav: Cavity, K: np.ndarray, delta_st: float) -> np.ndarray:
    """Ground-state covariance of H = 1/2 (p^T A p + x^T B x),
    A = diag(w) - delta_st K, B = diag(w)."""
    N = cav.N
    A = np.diag(cav.omega) - delta_st * K
    B = np.diag(cav.omega)
    if np.min(np.linalg.eigvalsh(A)) <= 0:
        raise ValueError("A not positive definite — delta_st too large")
    A12 = np.real(sqrtm(A))
    B12 = np.real(sqrtm(B))
    Vxx = 0.5 * A12 @ np.real(sqrtm(np.linalg.inv(A12 @ B @ A12))) @ A12
    Vpp = 0.5 * B12 @ np.real(sqrtm(np.linalg.inv(B12 @ A @ B12))) @ B12
    V = np.zeros((2 * N, 2 * N))
    V[:N, :N] = Vxx
    V[N:, N:] = Vpp
    return V


# ----------------------------------------------------------------------
# Time series + QI gate
# ----------------------------------------------------------------------

def rho_time_series(cav: Cavity, fl: dict, V0: np.ndarray, x0s: np.ndarray,
                    K_periods: int) -> tuple[np.ndarray, np.ndarray]:
    """rho(x0, t) sampled M times per period over K periods, from V0."""
    M = len(fl["Phis"])
    Td = fl["Td"]
    ts, rows = [], []
    V = V0.copy()
    for k in range(K_periods):
        for j, (Phi_j, C_j) in enumerate(zip(fl["Phis"], fl["Cs"])):
            Vt = Phi_j @ V @ Phi_j.T + C_j
            rows.append(rho_profile(cav, Vt, x0s))
            ts.append(k * Td + (j + 1) * Td / M)
        V = fl["Phi_T"] @ V @ fl["Phi_T"].T + fl["C_T"]
    return np.array(ts), np.array(rows)          # (nt,), (nt, nx0)


def flanagan_bound(sigma: float) -> float:
    """Optimal 1+1D massless-scalar worldline QI (Flanagan, PRD 56, 4922),
    Gaussian sampling f = exp(-t^2/2 sigma^2), normalized average:
    <rho>_f >= -1/(24 pi sigma^2)   (hbar = c = 1)."""
    return -1.0 / (24.0 * pi * sigma ** 2)


def qi_scan(ts: np.ndarray, rho_t: np.ndarray, sigmas: np.ndarray) -> list[dict]:
    """Worst normalized Gaussian-smeared value vs the Flanagan bound, per sigma.

    Applicability: a HARD gate only for undriven (static-cavity) evolution.
    With the drive on, the background is time-dependent and the Minkowski-form
    bound need not apply — reported as a diagnostic there (see report §QI).
    """
    dt = ts[1] - ts[0]
    out = []
    for sig in sigmas:
        if sig < 3 * dt or sig > (ts[-1] - ts[0]) / 8:
            continue
        half = int(np.ceil(4 * sig / dt))
        kern = np.exp(-((np.arange(-half, half + 1) * dt) ** 2) / (2 * sig ** 2))
        kern /= kern.sum()
        worst = np.inf
        for col in range(rho_t.shape[1]):
            sm = np.convolve(rho_t[:, col], kern, mode="valid")
            worst = min(worst, float(np.min(sm)))
        b = flanagan_bound(sig)
        out.append({"sigma": float(sig), "worst_smeared": worst, "bound": b,
                    "ok": bool(worst >= b - 1e-12 + b * 1e-6)})
    return out


# ----------------------------------------------------------------------
# High-level runs
# ----------------------------------------------------------------------

def outside_mask(xs: np.ndarray, drv: Drive, margin_sigmas: float = 3.0,
                 wall: float = 0.06) -> np.ndarray:
    return (np.abs(xs - drv.x_c) > margin_sigmas * drv.w) & (xs > wall) & (xs < 1.0 - wall)


def run_point(cav: Cavity, drv: Drive, xs: np.ndarray, K: np.ndarray | None = None,
              M_samples: int = 32) -> dict:
    """One drive configuration -> sustained rho_bar profile + diagnostics."""
    if K is None:
        K = build_K(cav, drv)
    fl = floquet_period(cav, drv, K, M_samples=M_samples)
    row = {"delta0": drv.delta0, "wd_over_w1": drv.wd / pi, "kappa": drv.kappa,
           "x_c": drv.x_c, "w": drv.w, "mu_max": fl["mu_max"], "stable": fl["stable"]}
    if not fl["stable"]:
        row.update({"rho_bar": None, "note": "parametric instability zone"})
        return row
    V0 = periodic_steady_state(fl) if drv.kappa else floquet_invariant_state(fl, cav.N)
    Vbar = period_averaged_V(fl, V0)
    prof = rho_profile(cav, Vbar, xs)
    m_out = outside_mask(xs, drv)
    E = total_energy(cav, Vbar)
    row.update({
        "phys_minEig": check_physical(V0, cav.N),
        "E_total": E,
        # hard validity gates: state must be quantum-physical and the exact
        # invariant Int rho dx = <:H0:> >= 0 must hold (F3-class if violated)
        "valid": bool(check_physical(V0, cav.N) >= -1e-6 and E >= -1e-8),
        "rho_min_all": float(prof.min()), "x_at_min_all": float(xs[prof.argmin()]),
        "rho_min_outside": float(prof[m_out].min()),
        "x_at_min_outside": float(xs[m_out][prof[m_out].argmin()]),
        "rho_max": float(prof.max()),
    })
    row["_profile"] = prof
    row["_V0"] = V0
    row["_fl"] = fl
    return row


# ----------------------------------------------------------------------
# CLI experiments
# ----------------------------------------------------------------------

def exp_validate(args) -> None:
    """Engine validation: symplectic checks, free theorem, DCE growth anchor,
    QuTiP Fock-space cross-check."""
    rng = np.random.default_rng(7)
    rep = {}

    # V1: no drive -> Floquet vacuum == bare vacuum, rho == 0
    cav = Cavity(N=12)
    drv = Drive(delta0=0.0, wd=2.35 * pi)
    K = build_K(cav, drv)
    fl = floquet_period(cav, drv, K)
    O = sympl_form(cav.N)
    sympl_err = float(np.max(np.abs(fl["Phi_T"].T @ O @ fl["Phi_T"] - O)))
    Vinv = floquet_invariant_state(fl, cav.N)
    xs = np.linspace(0.02, 0.98, 97)
    rho0 = rho_profile(cav, period_averaged_V(fl, Vinv), xs)
    rep["V1_symplectic_err"] = sympl_err
    rep["V1_vacuum_rho_max"] = float(np.max(np.abs(rho0)))
    # numerical floor: propagator rtol amplified by sqrt(omega)-weighted forms
    assert sympl_err < 1e-7 and rep["V1_vacuum_rho_max"] < 1e-6

    # V2: free-evolution theorem — window-averaged rho -> sum N_n w_n
    cav = Cavity(N=10)
    r = 0.6 * rng.standard_normal(cav.N)
    th = 2 * pi * rng.random(cav.N)
    V0 = squeezed_V(cav.N, r, th)
    V0 = two_mode_squeeze(cav.N, 0, 2, 0.4) @ V0 @ two_mode_squeeze(cav.N, 0, 2, 0.4).T
    x0 = 0.63
    pred = float(np.sum(mode_occupations(cav, V0) * w_weights(cav, np.array([x0]))[:, 0]))
    # NB: the cavity spectrum is commensurate (all frequencies multiples of
    # pi), so integer windows average exactly; use incommensurate windows to
    # exhibit the generic ~1/T convergence to the theorem value.
    errs = {}
    for T in (3.7, 17.3, 71.9):
        got = free_window_avg_rho(cav, V0, x0, T, nt=int(400 * T))
        errs[T] = abs(got - pred) / pred
    rep["V2_theorem_relerrs"] = {str(k): float(v) for k, v in errs.items()}
    rep["V2_pred_positive"] = pred > 0
    assert errs[71.9] < 2e-2 and errs[71.9] < errs[3.7]

    # V3: DCE parametric-resonance growth-rate anchor (single mode)
    cav1 = Cavity(N=1)
    drv1 = Drive(delta0=0.04, wd=2.0 * pi, x_c=0.5, w=0.2, Omega_c=100 * pi)
    K1 = build_K(cav1, drv1)
    fl1 = floquet_period(cav1, drv1, K1)
    lam_meas = np.log(fl1["mu_max"]) / fl1["Td"]
    lam_pred = drv1.delta0 * K1[0, 0] / 4.0
    rep["V3_dce_rate_meas"] = float(lam_meas)
    rep["V3_dce_rate_pred"] = float(lam_pred)
    rep["V3_relerr"] = float(abs(lam_meas - lam_pred) / lam_pred)
    assert rep["V3_relerr"] < 0.05

    # V4: energy invariant on a driven stable point
    cav = Cavity(N=24)
    drv = Drive(delta0=0.15, wd=2.35 * pi)
    row = run_point(cav, drv, np.linspace(0.02, 0.98, 193))
    rep["V4_E_total"] = row["E_total"]
    rep["V4_phys_minEig"] = row["phys_minEig"]
    assert row["E_total"] >= -1e-10 and row["phys_minEig"] > -1e-7

    # V5: QuTiP Fock-space cross-check of the covariance engine (2 modes)
    rep.update(qutip_crosscheck())
    assert rep["V5_max_absdiff"] < 5e-3

    OUTDIR.mkdir(parents=True, exist_ok=True)
    (OUTDIR / "validate.json").write_text(json.dumps(rep, indent=2))
    print(json.dumps(rep, indent=2))
    print("VALIDATE: ALL PASS")


def qutip_crosscheck() -> dict:
    """Evolve the identical 2-mode driven Hamiltonian in QuTiP Fock space
    (the R2 stack) and compare second moments against the covariance engine."""
    import qutip as qt

    cav = Cavity(N=2)
    drv = Drive(delta0=0.05, wd=2.3 * pi, x_c=0.35, w=0.15, Omega_c=100 * pi)
    K = build_K(cav, drv)

    dim = 14
    a1 = qt.tensor(qt.destroy(dim), qt.qeye(dim))
    a2 = qt.tensor(qt.qeye(dim), qt.destroy(dim))
    ann = [a1, a2]
    xops = [(a + a.dag()) / np.sqrt(2) for a in ann]
    pops = [1j * (a.dag() - a) / np.sqrt(2) for a in ann]
    H0 = sum(cav.omega[i] * (ann[i].dag() * ann[i]) for i in range(2))
    H1 = -0.5 * sum(K[i, j] * pops[i] * pops[j] for i in range(2) for j in range(2))
    H = [H0, [H1, f"{drv.delta0} * sin({drv.wd} * t)"]]
    psi0 = qt.tensor(qt.basis(dim, 0), qt.basis(dim, 0))
    Td = 2 * pi / drv.wd
    tlist = np.linspace(0.0, 3 * Td, 25)
    res = qt.sesolve(H, psi0, tlist, options={"atol": 1e-11, "rtol": 1e-9})

    # covariance engine, same times: integrate Phi directly over [0, 3 Td]
    N2 = 4

    def rhs(t, y):
        return (drift(t, cav, drv, K) @ y.reshape(N2, N2)).ravel()

    sol = solve_ivp(rhs, (0.0, tlist[-1]), np.eye(N2).ravel(), t_eval=tlist,
                    rtol=1e-11, atol=1e-13)
    V0 = vacuum_V(2)
    quad = xops + pops
    worst = 0.0
    for i_t in range(len(tlist)):
        Phi = sol.y[:, i_t].reshape(N2, N2)
        V = Phi @ V0 @ Phi.T
        psi = res.states[i_t]
        for a_i in range(4):
            for b_i in range(a_i, 4):
                op = 0.5 * (quad[a_i] * quad[b_i] + quad[b_i] * quad[a_i])
                got = float(np.real(qt.expect(op, psi)))
                worst = max(worst, abs(got - V[a_i, b_i]))
    return {"V5_max_absdiff": worst, "V5_fock_dim": dim}


def exp_scan(args) -> None:
    """Sustained rho_bar vs drive frequency and depth (the main experiment)."""
    cav = Cavity(N=args.N)
    xs = np.linspace(0.02, 0.98, 385)
    OUTDIR.mkdir(parents=True, exist_ok=True)
    out = OUTDIR / f"scan_kappa{args.kappa:g}.jsonl"
    wds = np.arange(0.30, 6.001, 0.05) * pi
    deltas = [0.02, 0.05, 0.10, 0.20]
    drv0 = Drive(kappa=args.kappa)
    K = build_K(cav, drv0)
    t0 = time.time()
    with out.open("w") as fh:
        for d0 in deltas:
            for wd in wds:
                drv = replace(drv0, delta0=d0, wd=float(wd))
                try:
                    row = run_point(cav, drv, xs, K=K, M_samples=24)
                except RuntimeError as e:
                    row = {"delta0": d0, "wd_over_w1": wd / pi, "kappa": args.kappa,
                           "stable": False, "note": f"failed: {e}"}
                row = {k: v for k, v in row.items() if not k.startswith("_")}
                fh.write(json.dumps(row) + "\n")
                fh.flush()
    print(f"scan done in {time.time()-t0:.0f}s -> {out}")


def exp_deep(args) -> None:
    """Deep-dive on one configuration: profile, mode occupations, static-slab
    comparison, delta0^2 scaling, N-, M-, and Omega_c-convergence."""
    cav = Cavity(N=args.N)
    drv = Drive(delta0=args.delta0, wd=args.wd_over_w1 * pi, kappa=args.kappa)
    xs = np.linspace(0.02, 0.98, 385)
    row = run_point(cav, drv, xs)
    if not row["stable"]:
        print(json.dumps({k: v for k, v in row.items() if not k.startswith("_")}, indent=2))
        return
    prof = row.pop("_profile")
    V0 = row.pop("_V0")
    row.pop("_fl")

    # delta0^2 scaling
    scaling = []
    for d in (args.delta0 / 4, args.delta0 / 2, args.delta0):
        r2 = run_point(cav, replace(drv, delta0=d), xs)
        scaling.append({"delta0": d, "rho_min_outside": r2["rho_min_outside"],
                        "E_total": r2["E_total"]})

    # static-slab ground state with matched coupling for shape comparison
    K = build_K(cav, drv)
    Vst = static_ground_V(cav, K, drv.delta0)
    prof_st = rho_profile(cav, Vst, xs)

    # convergence: N, M_samples, Omega_c
    conv = {}
    for N2 in (args.N // 2, args.N, args.N + 16):
        c2 = Cavity(N=N2)
        r2 = run_point(c2, drv, xs)
        conv[f"N={N2}"] = r2["rho_min_outside"]
    for M2 in (16, 32, 64):
        r2 = run_point(cav, drv, xs, M_samples=M2)
        conv[f"M={M2}"] = r2["rho_min_outside"]
    for oc in (8.0, 10.0, 12.0):
        r2 = run_point(cav, replace(drv, Omega_c=oc * pi), xs)
        conv[f"Omega_c={oc}w1"] = r2["rho_min_outside"]

    rep = {**row, "scaling_delta0": scaling, "convergence": conv,
           "static_slab": {"delta_st": drv.delta0,
                           "rho_min_outside": float(prof_st[outside_mask(xs, drv)].min()),
                           "rho_min_all": float(prof_st.min()),
                           "E_total": total_energy(cav, Vst)},
           "occupations_first8": mode_occupations(cav, V0)[:8].tolist(),
           "profile_xs": xs.tolist(), "profile_rho": prof.tolist(),
           "profile_rho_static": prof_st.tolist()}
    OUTDIR.mkdir(parents=True, exist_ok=True)
    tag = f"deep_wd{args.wd_over_w1:g}_d{args.delta0:g}_k{args.kappa:g}"
    (OUTDIR / f"{tag}.json").write_text(json.dumps(rep, indent=2))
    small = {k: v for k, v in rep.items() if not k.startswith("profile_")}
    print(json.dumps(small, indent=2))


def exp_qi(args) -> None:
    """QI gate.  (a) HARD: undriven squeezed states must obey the Flanagan
    1+1D bound (any violation = F3 bug).  (b) diagnostic: driven steady state
    smeared values vs the same bound (Minkowski form; background is
    time-dependent, so failures there are findings to check, not bugs a priori)."""
    rep = {}
    # (a) undriven, strongly squeezed — hard gate
    cav = Cavity(N=16)
    rng = np.random.default_rng(3)
    V0 = squeezed_V(cav.N, 1.2 * np.ones(cav.N) * rng.choice([-1, 1], cav.N),
                    2 * pi * rng.random(cav.N))
    x0s = np.array([0.31, 0.5, 0.77])
    dt = 0.004
    ts = np.arange(0.0, 60.0, dt)
    rows = []
    for t in ts:
        R = free_rotation(cav, t)
        rows.append(rho_profile(cav, R @ V0 @ R.T, x0s))
    rho_t = np.array(rows)
    sig = np.array([0.05, 0.1, 0.2, 0.5, 1.0, 2.0, 4.0])
    gate_a = qi_scan(ts, rho_t, sig)
    rep["undriven_gate"] = gate_a
    viol = [g for g in gate_a if not g["ok"]]
    if viol:
        rep["F3"] = "VIOLATION — bug per F3, stop"
        print(json.dumps(rep, indent=2))
        raise SystemExit("F3: worldline-QI violation in the UNDRIVEN gate — bug")

    # (b) driven steady state — diagnostic
    cav = Cavity(N=args.N)
    drv = Drive(delta0=args.delta0, wd=args.wd_over_w1 * pi, kappa=args.kappa)
    K = build_K(cav, drv)
    fl = floquet_period(cav, drv, K, M_samples=64)
    V0 = periodic_steady_state(fl) if drv.kappa else floquet_invariant_state(fl, cav.N)
    xs_probe = np.array([0.5, 0.62, 0.7, 0.8, 0.9])
    ts, rho_t = rho_time_series(cav, fl, V0, xs_probe, K_periods=80)
    gate_b = qi_scan(ts, rho_t, sig)
    rep["driven_diagnostic"] = gate_b
    rep["driven_sustained_min"] = float(np.min(np.mean(rho_t, axis=0)))
    OUTDIR.mkdir(parents=True, exist_ok=True)
    (OUTDIR / "qi_gate.json").write_text(json.dumps(rep, indent=2))
    print(json.dumps(rep, indent=2))


def window_form(cav: Cavity, x0: float, T: float, nt: int = 4000) -> np.ndarray:
    """W such that (1/T) Int_0^T rho(x0, t) dt = Tr(W (V0 - I/2)) for free
    evolution from V0.  rho is linear in V, so precompute the time-averaged
    rotated quadratic form once; optimizer evals become O(N^2)."""
    N = cav.N
    w = cav.omega
    u = (np.sqrt(w)[:, None] * cav.f(np.array([x0])))[:, 0]
    v = (cav.fp(np.array([x0])) / np.sqrt(w)[:, None])[:, 0]
    Q = np.zeros((2 * N, 2 * N))
    Q[N:, N:] = 0.5 * np.outer(u, u)
    Q[:N, :N] = 0.5 * np.outer(v, v)
    ts = (np.arange(nt) + 0.5) * (T / nt)
    c = np.cos(np.outer(ts, w))          # (nt, N)
    s = np.sin(np.outer(ts, w))
    # R(t) = [[diag(c), diag(s)], [-diag(s), diag(c)]]; W = avg R^T Q R
    Rts = np.zeros((nt, 2 * N, 2 * N))
    idx = np.arange(N)
    Rts[:, idx, idx] = c
    Rts[:, idx, N + idx] = s
    Rts[:, N + idx, idx] = -s
    Rts[:, N + idx, N + idx] = c
    return np.einsum("tji,jk,tkl->il", Rts, Q, Rts) / nt


def exp_freewindow(args) -> None:
    """Optimize initial squeezing (free evolution, NO drive) for the most
    negative finite-window average at x0, vs window length T — quantifies the
    transient-only headroom and its decay (QI-consistent)."""
    from scipy.optimize import minimize

    cav = Cavity(N=12)
    x0 = 0.5
    Nopt = 6
    rep = []
    for T in (0.25, 0.5, 1.0, 2.0, 4.0, 8.0, 16.0):
        W = window_form(cav, x0, T, nt=max(2000, int(1000 * T)))
        I2 = 0.5 * np.eye(2 * cav.N)

        def J(p):
            r = np.zeros(cav.N)
            th = np.zeros(cav.N)
            r[:Nopt] = np.clip(p[:Nopt], -1.5, 1.5)
            th[:Nopt] = p[Nopt:]
            return float(np.sum(W * (squeezed_V(cav.N, r, th) - I2)))

        best = None
        for seed in range(4):
            rng = np.random.default_rng(seed)
            p0 = np.concatenate([0.5 * rng.standard_normal(Nopt),
                                 2 * pi * rng.random(Nopt)])
            res = minimize(J, p0, method="Nelder-Mead",
                           options={"maxiter": 4000, "maxfev": 8000,
                                    "fatol": 1e-13, "xatol": 1e-9})
            if best is None or res.fun < best:
                best = float(res.fun)
        rep.append({"T": T, "min_avg_rho": best,
                    "flanagan_at_sigma=T/4": flanagan_bound(T / 4)})
        print(rep[-1])
    OUTDIR.mkdir(parents=True, exist_ok=True)
    (OUTDIR / "freewindow.json").write_text(json.dumps(rep, indent=2))


def exp_optimize(args) -> None:
    """Optimize drive parameters for the most negative SUSTAINED rho_bar at a
    fixed observation point x0 (outside the slab)."""
    from scipy.optimize import differential_evolution

    cav = Cavity(N=args.N)
    x0 = np.array([args.x0])
    kappa = args.kappa

    def J(p):
        d0, wd_r, x_c, w = p
        drv = Drive(delta0=d0, wd=wd_r * pi, x_c=x_c, w=w, kappa=kappa)
        if abs(x0[0] - x_c) < 3 * w:      # keep the probe outside the slab
            return 1.0
        try:
            K = build_K(cav, drv, nx=1501)
            fl = floquet_period(cav, drv, K, M_samples=16, rtol=1e-8, atol=1e-10)
            if not fl["stable"]:
                return 1.0
            V0 = periodic_steady_state(fl) if kappa else floquet_invariant_state(fl, cav.N)
            Vbar = period_averaged_V(fl, V0)
            return float(rho_profile(cav, Vbar, x0)[0])
        except Exception:
            return 1.0

    bounds = [(0.01, 0.30), (0.3, 6.0), (0.08, 0.92), (0.04, 0.16)]
    res = differential_evolution(J, bounds, seed=11, maxiter=args.maxiter,
                                 popsize=12, tol=1e-10, polish=False,
                                 updating="deferred", workers=args.workers)
    d0, wd_r, x_c, w = res.x
    best = {"x0": args.x0, "kappa": kappa, "delta0": float(d0),
            "wd_over_w1": float(wd_r), "x_c": float(x_c), "w": float(w),
            "rho_bar_x0": float(res.fun), "nfev": int(res.nfev)}
    # re-evaluate the winner at full fidelity
    drv = Drive(delta0=d0, wd=wd_r * pi, x_c=x_c, w=w, kappa=kappa)
    row = run_point(cav, drv, np.linspace(0.02, 0.98, 385))
    best["refined"] = {k: v for k, v in row.items() if not k.startswith("_")}
    OUTDIR.mkdir(parents=True, exist_ok=True)
    (OUTDIR / f"optimize_x0{args.x0:g}_k{kappa:g}.json").write_text(
        json.dumps(best, indent=2))
    print(json.dumps(best, indent=2))


# ======================================================================
# N6 — coherence budget (Q-8, 2026-08-06)
#
# Question (N5 report §8, first bullet): starting from the LOSSLESS Floquet
# vacuum, how many drive periods does the sustained sub-baseline dip survive
# contact with a T = 0 Markovian bath, as a function of Q?
#
# The N5 kappa > 0 result only read off the t -> inf steady state.  Here the
# transient is resolved exactly.  Two structural facts make it closed-form:
#
#   (i) rho is AFFINE in V, and the one-period map is affine:
#       V_{n+1} = Phi V_n Phi^T + C.  Hence
#       V_n = Phi^n V_F (Phi^n)^T + C_n,  C_n = sum_{k<n} Phi^k C (Phi^k)^T.
#  (ii) for uniform loss Phi = e^{-kappa T/2} Phi_0 with Phi_0 the LOSSLESS
#       period map, and Phi_0 V_F Phi_0^T = V_F exactly, so
#       Phi^n V_F (Phi^n)^T = e^{-kappa n T} V_F  —  the coherent dip decays
#       as a pure exponential and the ONLY other term is bath-fed.
#
# C_n is summed in closed form in the eigenbasis of Phi_0 (geometric series),
# which avoids accumulating propagator error over ~1/(kappa T) periods.  That
# accumulation is not academic: iterating the map naively returns a NEGATIVE
# drive-heated steady state below kappa*T_d ~ 1e-5 (see the report's methods
# section) — i.e. a spurious "the dip survives forever at high Q".
# ======================================================================

def outside_mask_n6(xs: np.ndarray, drv: Drive,
                    margin_sigmas: float = 3.0) -> np.ndarray:
    """Observation region for the N6 rows: outside the slab AND at least two
    modulation-bandwidth lengths from either mirror.

    N5's `outside_mask` uses a FIXED 0.06 wall guard.  That is fine at the
    default geometry (the dip minimum sits at x = 0.44) but for a narrow slab
    it lets the reported minimum migrate to x ~ 0.08, i.e. inside the
    near-wall zone whose structure is set entirely by the modulation cutoff
    Omega_c: there rho and even the SIGN of the drive-heated floor swing by
    an order of magnitude under a +-20% change of Omega_c.  Those rows are
    cutoff artifacts, not physics.  The resolution length of a drive with UV
    rolloff Omega_c is l_c = pi/Omega_c; require 2 l_c of clearance.
    """
    lc = 2.0 * pi / drv.Omega_c
    return ((np.abs(xs - drv.x_c) > margin_sigmas * drv.w)
            & (xs > lc) & (xs < 1.0 - lc))


def pick_probe(cav: Cavity, drv: Drive, K: np.ndarray,
               xs: np.ndarray | None = None) -> tuple[float, float, dict]:
    """Deepest sustained (lossless) dip inside the N6 observation region."""
    if xs is None:
        xs = np.linspace(0.02, 0.98, 385)
    row = run_point(cav, replace(drv, kappa=0.0), xs, K=K)
    if not row["stable"]:
        raise RuntimeError("lossless Floquet point unstable")
    m = outside_mask_n6(xs, drv)
    prof = row["_profile"]
    return (float(xs[m][prof[m].argmin()]), float(prof[m].min()),
            {k: v for k, v in row.items() if not k.startswith("_")})


def rho_point_form(cav: Cavity, x0: float) -> np.ndarray:
    """Q with rho(x0; V) = Tr(Q V) - Tr(Q)/2  (rho_profile written as a form)."""
    N = cav.N
    w = cav.omega
    u = (np.sqrt(w)[:, None] * cav.f(np.array([x0])))[:, 0]
    v = (cav.fp(np.array([x0])) / np.sqrt(w)[:, None])[:, 0]
    Q = np.zeros((2 * N, 2 * N))
    Q[:N, :N] = 0.5 * np.outer(v, v)
    Q[N:, N:] = 0.5 * np.outer(u, u)
    return Q


def period_avg_form(fl: dict, Q: np.ndarray) -> tuple[np.ndarray, float]:
    """(G, c) such that the period-average of rho(x0) starting from V equals
    Tr(G V) + c.  Exact: rho is affine and the intra-period maps are affine."""
    M = len(fl["Phis"])
    G = sum(P.T @ Q @ P for P in fl["Phis"]) / M
    c = float(sum(np.trace(Q @ Cj) for Cj in fl["Cs"]) / M - 0.5 * np.trace(Q))
    return G, c


def regularized_spectrum(Phi0: np.ndarray, tol: float = 1e-8) -> dict:
    """Eigen-decomposition of the LOSSLESS period map with the multipliers
    projected onto the unit circle.

    Justification: for a stable symplectic Floquet map the multipliers lie on
    the unit circle exactly and come in reciprocal (here complex-conjugate)
    pairs; LAPACK returns exact conjugate pairs for a real matrix, so after
    normalization lam_a * lam_abar = 1 EXACTLY.  Those are precisely the
    resonant denominators 1 - e^{-kappa T} lam_a lam_b of the geometric sum,
    which carry the whole drive-heated steady state and are amplified by
    1/(kappa T).  Using raw numerical multipliers there (residual |lam| error
    ~2e-10) destroys rho at kappa*T <~ 1e-4.  Gated, not assumed.
    """
    lam, U = eig(Phi0)
    dev = float(np.max(np.abs(np.abs(lam) - 1.0)))
    if dev > tol:
        raise RuntimeError(f"multipliers off the unit circle by {dev:.2e} "
                           "(marginal/unstable Floquet point) — refusing")
    lam_n = lam / np.abs(lam)
    Uinv = np.linalg.inv(U)
    cond = float(np.linalg.cond(U))
    if cond > 1e3:
        raise RuntimeError(f"near-defective period map (cond U = {cond:.2e})")
    Phi_reg = np.real(U @ np.diag(lam_n) @ Uinv)
    return {"lam": lam_n, "U": U, "Uinv": Uinv, "cond_U": cond,
            "mult_dev": dev, "Phi_reg": Phi_reg,
            "reg_shift": float(np.max(np.abs(Phi_reg - Phi0)))}


class DampedFloquetEvolution:
    """Exact closed-form V(n) for the damped driven cavity started in the
    LOSSLESS Floquet vacuum.  Uniform loss only (kappa_exp = 0)."""

    def __init__(self, cav: Cavity, drv: Drive, K: np.ndarray,
                 M_samples: int = 32):
        if drv.kappa_exp != 0.0:
            raise ValueError("closed form assumes uniform loss (kappa_exp=0)")
        if drv.kappa <= 0.0:
            raise ValueError("kappa must be > 0")
        self.cav, self.drv = cav, drv
        drv0 = replace(drv, kappa=0.0)
        self.fl0 = floquet_period(cav, drv0, K, M_samples=M_samples)
        if not self.fl0["stable"]:
            raise RuntimeError("lossless Floquet point unstable")
        self.VF = floquet_invariant_state(self.fl0, cav.N)
        self.spec = regularized_spectrum(self.fl0["Phi_T"])
        self.fl = floquet_period(cav, drv, K, M_samples=M_samples)
        self.Td = self.fl["Td"]
        self.kTd = drv.kappa * self.Td
        # geometric-sum kernel  1/(1 - z_ab),  z_ab = e^{-kappa T} lam_a lam_b
        lam = self.spec["lam"]
        self.z = np.exp(-self.kTd) * np.outer(lam, lam)
        self.Cp = self.spec["Uinv"] @ self.fl["C_T"] @ self.spec["Uinv"].T

    def V(self, n: int) -> np.ndarray:
        """Covariance at the START of drive period n+1 (n periods elapsed)."""
        Cn = self.spec["U"] @ (self.Cp * (1.0 - self.z ** n) / (1.0 - self.z)) \
            @ self.spec["U"].T
        return np.exp(-self.kTd * n) * self.VF + np.real(Cn)

    def V_steady(self) -> np.ndarray:
        Cinf = self.spec["U"] @ (self.Cp / (1.0 - self.z)) @ self.spec["U"].T
        return np.real(Cinf)


def coherence_curve(ev: DampedFloquetEvolution, G: np.ndarray, c: float,
                    ns: np.ndarray) -> np.ndarray:
    """Period-averaged rho(x0) over drive period n+1, for each n in ns."""
    return np.array([float(np.trace(G @ ev.V(int(n))) + c) for n in ns])


def crossover_period(ev: DampedFloquetEvolution, G: np.ndarray, c: float,
                     n_max: int = 1 << 30) -> int:
    """Largest integer n_hold such that the period-average over EVERY drive
    period up to n_hold stays below the static Casimir baseline (rho < 0).
    Bisection is valid because the curve is monotone (verified per row)."""
    f = lambda n: float(np.trace(G @ ev.V(int(n))) + c)
    if f(0) >= 0.0:
        return 0
    lo, hi = 0, 1
    while f(hi) < 0.0:
        lo, hi = hi, hi * 2
        if hi > n_max:
            return -1                 # never buried: flagged by the caller
    while hi - lo > 1:
        mid = (lo + hi) // 2
        (lo, hi) = (mid, hi) if f(mid) < 0.0 else (lo, mid)
    return lo + 1


def coherence_row(cav: Cavity, drv: Drive, K: np.ndarray, x0: float,
                  M_samples: int = 32, n_curve: int = 24) -> dict:
    """One (drive, kappa) point: dip, drive-heated floor, hold time, gates."""
    ev = DampedFloquetEvolution(cav, drv, K, M_samples=M_samples)
    Q = rho_point_form(cav, x0)
    G0, c0 = period_avg_form(ev.fl0, Q)           # lossless forms
    G, c = period_avg_form(ev.fl, Q)              # damped forms
    rho_F = float(np.trace(G0 @ ev.VF) + c0)      # sustained dip, kappa = 0
    Vss = ev.V_steady()
    rho_ss = float(np.trace(G @ Vss) + c)         # drive-heated floor
    r = -rho_F / rho_ss if rho_ss > 0 else float("nan")
    n_hold = crossover_period(ev, G, c) if rho_F < 0 else 0
    n_pred = np.log1p(r) / ev.kTd + 0.5 if r > 0 else float("nan")
    # hard gates: physicality + exact energy invariant, sampled along the run
    n_top = max(2, 2 * max(n_hold, 1)) if n_hold > 0 else int(20 / ev.kTd)
    ns = np.unique(np.round(np.geomspace(1, n_top, n_curve)).astype(int))
    minEig, Emin = 1e9, 1e9
    for n in ns:
        Vn = ev.V(int(n))
        minEig = min(minEig, check_physical(Vn, cav.N))
        Emin = min(Emin, total_energy(cav, period_averaged_V(ev.fl, Vn)))
    minEig = min(minEig, check_physical(Vss, cav.N), check_physical(ev.VF, cav.N))
    Emin = min(Emin, total_energy(cav, Vss),
               total_energy(cav, period_averaged_V(ev.fl0, ev.VF)))
    curve = coherence_curve(ev, G, c, ns)
    # negative-energy-time budget actually delivered at x0 (units hbar/L)
    budget = float(rho_ss / drv.kappa * (r - np.log1p(r))) if r > 0 else 0.0
    return {
        "delta0": drv.delta0, "wd_over_w1": drv.wd / pi, "x_c": drv.x_c,
        "w": drv.w, "kappa": drv.kappa, "kappa_exp": drv.kappa_exp,
        "Q1": pi / drv.kappa, "Qd": drv.wd / drv.kappa, "x0": x0,
        "kappa_Td": ev.kTd, "rho_F": rho_F, "rho_ss": rho_ss, "r": r,
        "n_hold": int(n_hold), "n_pred": float(n_pred),
        "t_hold_over_L_c": float(n_hold * ev.Td),
        "budget_hbar_over_L": budget,
        "phys_minEig": float(minEig), "E_min": float(Emin),
        "valid": bool(minEig >= -1e-6 and Emin >= -1e-8),
        "heated_floor_negative": bool(rho_ss <= 0.0),
        "mult_dev": ev.spec["mult_dev"], "cond_U": ev.spec["cond_U"],
        "reg_shift": ev.spec["reg_shift"],
        "curve_n": ns.tolist(), "curve_rho": curve.tolist(),
    }


def dressed_bath_check(cav: Cavity, drv: Drive, K: np.ndarray,
                       M_samples: int = 16) -> dict:
    """Diagnostic: replace the BARE-vacuum bath D = kappa/2 I by a bath in
    equilibrium with the DRESSED (Floquet) vacuum, D(t) = kappa V_F(t).  Then
    V_F is an exact steady state and the dip never decays — proving the whole
    coherence budget is about WHICH vacuum the bath sits in, not about loss
    per se.  (No such bath exists for a real cavity: nothing modulates the
    field outside it.)"""
    drv0 = replace(drv, kappa=0.0)
    fl0 = floquet_period(cav, drv0, K, M_samples=M_samples)
    VF = floquet_invariant_state(fl0, cav.N)
    N2 = 2 * cav.N
    Td = 2.0 * pi / drv.wd

    # integrate Phi_0 and C together: V_F(t) = Phi_0(t) V_F Phi_0(t)^T
    def rhs2(t, y):
        M0 = drift(t, cav, drv0, K)
        Mk = drift(t, cav, drv, K)
        P0 = y[: N2 * N2].reshape(N2, N2)
        C = y[N2 * N2:].reshape(N2, N2)
        VFt = P0 @ VF @ P0.T
        return np.concatenate([(M0 @ P0).ravel(),
                               (Mk @ C + C @ Mk.T + drv.kappa * VFt).ravel()])

    y0 = np.concatenate([np.eye(N2).ravel(), np.zeros(N2 * N2)])
    sol = solve_ivp(rhs2, (0.0, Td), y0, t_eval=[Td], rtol=1e-12, atol=1e-14,
                    max_step=min(Td, 2 * pi / cav.omega[-1]) / 8.0, method="DOP853")
    if not sol.success:
        raise RuntimeError(sol.message)
    C_T = sol.y[N2 * N2:, -1].reshape(N2, N2)
    Phi_k = np.exp(-0.5 * drv.kappa * Td) * fl0["Phi_T"]
    resid = float(np.max(np.abs(Phi_k @ VF @ Phi_k.T + C_T - VF)))
    return {"kappa": drv.kappa, "invariance_residual": resid,
            "scale": float(np.max(np.abs(VF)))}


def exp_coherence(args) -> None:
    """N6 main scan: hold time vs Q at fixed drive, plus the r-scan over drive
    parameters and the loss-model robustness rows."""
    cav = Cavity(N=args.N)
    base = Drive(delta0=args.delta0, wd=args.wd_over_w1 * pi)
    K = build_K(cav, base)
    xs = np.linspace(0.02, 0.98, 385)

    # locate the deepest sustained dip in the N6 observation region (kappa = 0)
    x0, rho_dip, row0 = pick_probe(cav, base, K, xs)
    print(f"lossless dip {rho_dip:.4e} at x0 = {x0:.4f}", flush=True)

    rep = {"config": {"N": cav.N, "delta0": base.delta0,
                      "wd_over_w1": base.wd / pi, "x_c": base.x_c, "w": base.w,
                      "Omega_c_over_w1": base.Omega_c / pi, "x0": x0},
           "lossless": row0}

    # ---- Q scan -------------------------------------------------------
    rows = []
    for Q1 in args.Q1:
        drv = replace(base, kappa=pi / Q1)
        t0 = time.time()
        row = coherence_row(cav, drv, K, x0, M_samples=args.M)
        row["wall_s"] = round(time.time() - t0, 1)
        rows.append(row)
        print(f"Q1={Q1:>10.4g} kTd={row['kappa_Td']:.2e} rho_F={row['rho_F']:+.4e} "
              f"rho_ss={row['rho_ss']:+.4e} r={row['r']:.5f} n_hold={row['n_hold']:>7d} "
              f"n_pred={row['n_pred']:.2f} valid={row['valid']} "
              f"({row['wall_s']}s)", flush=True)
    rep["q_scan"] = rows

    # ---- cross-validation: naive map iteration vs the closed form ------
    Qxv = args.Q1[min(1, len(args.Q1) - 1)]
    drv = replace(base, kappa=pi / Qxv)
    ev = DampedFloquetEvolution(cav, drv, K, M_samples=args.M)
    Q = rho_point_form(cav, x0)
    G, c = period_avg_form(ev.fl, Q)
    V = ev.VF.copy()
    naive = []
    for n in range(40):
        naive.append(float(np.trace(G @ V) + c))
        V = ev.fl["Phi_T"] @ V @ ev.fl["Phi_T"].T + ev.fl["C_T"]
    closed = coherence_curve(ev, G, c, np.arange(40))
    xv = float(np.max(np.abs(np.array(naive) - closed)))
    rep["xvalidate_naive_vs_closed"] = {"Q1": Qxv, "max_abs_dev": xv,
                                        "n_periods": 40}
    print(f"cross-check (40 periods, Q1={Qxv:g}): closed form vs direct "
          f"iteration max dev {xv:.2e}", flush=True)

    # ---- dressed-bath diagnostic --------------------------------------
    rep["dressed_bath"] = dressed_bath_check(cav, replace(base, kappa=1e-3), K)
    print(f"dressed-bath invariance residual "
          f"{rep['dressed_bath']['invariance_residual']:.2e}", flush=True)

    # ---- ohmic loss robustness (kappa_n ~ omega_n), direct solve -------
    ohm = []
    for Q1 in args.Q1[:2]:
        drv = replace(base, kappa=pi / Q1, kappa_exp=1.0)
        fl = floquet_period(cav, drv, K, M_samples=args.M)
        Vss = periodic_steady_state(fl)
        G, c = period_avg_form(fl, Q)
        rss = float(np.trace(G @ Vss) + c)
        ohm.append({"Q1": Q1, "rho_ss": rss, "r": -rows[0]["rho_F"] / rss,
                    "phys_minEig": check_physical(Vss, cav.N),
                    "E": total_energy(cav, period_averaged_V(fl, Vss))})
        print(f"ohmic Q1={Q1:g}: rho_ss={rss:+.4e} r={ohm[-1]['r']:.5f}", flush=True)
    rep["ohmic"] = ohm

    OUTDIR6.mkdir(parents=True, exist_ok=True)
    (OUTDIR6 / "coherence_scan.json").write_text(json.dumps(rep, indent=2))
    print(f"-> {OUTDIR6/'coherence_scan.json'}")


def exp_rscan(args) -> None:
    """Is r = |rho_F| / rho_ss (the coherence-budget prefactor) improvable?
    Scan drive depth, drive frequency and slab geometry at a fixed kappa."""
    Q1 = args.Q1
    out = []
    configs = []
    for d0 in (0.05, 0.1, 0.2, 0.3):
        configs.append(dict(delta0=d0, wd=0.3074 * pi, x_c=0.2, w=0.08))
    for wr in (0.107, 0.507, 0.807):
        configs.append(dict(delta0=0.2, wd=wr * pi, x_c=0.2, w=0.08))
    for wslab in (0.04, 0.05, 0.06, 0.12):
        configs.append(dict(delta0=0.2, wd=0.3074 * pi, x_c=0.2, w=wslab))
    configs.append(dict(delta0=0.2, wd=0.3074 * pi, x_c=0.5, w=0.08))
    # modulation-bandwidth brackets (Omega_c is a hardware parameter, not a
    # convergence knob) at the default and at the narrow-slab champion
    for wslab in (0.08, 0.05, 0.04):
        for oc in (8.0, 12.0):
            configs.append(dict(delta0=0.2, wd=0.3074 * pi, x_c=0.2, w=wslab,
                                Omega_c=oc * pi))
    configs.append(dict(delta0=0.2, wd=0.3074 * pi, x_c=0.2, w=0.05, _N=56))
    xs = np.linspace(0.02, 0.98, 385)
    for cfg in configs:
        cfg = dict(cfg)
        cav = Cavity(N=int(cfg.pop("_N", args.N)))
        base = Drive(**cfg)
        K = build_K(cav, base)
        try:
            x0, _, row0 = pick_probe(cav, base, K, xs)
        except RuntimeError as e:
            print("skipped:", cfg, e, flush=True)
            continue
        drv = replace(base, kappa=pi / Q1)
        row = coherence_row(cav, drv, K, x0, M_samples=args.M)
        row["x_at_min_outside"] = x0
        row["N"] = cav.N
        row["Omega_c_over_w1"] = base.Omega_c / pi
        out.append(row)
        print(f"d0={cfg['delta0']:.2f} wd={cfg['wd']/pi:.4f} x_c={cfg['x_c']:.2f} "
              f"w={cfg['w']:.3f} Oc={base.Omega_c/pi:.0f} N={cav.N} | "
              f"rho_F={row['rho_F']:+.4e} rho_ss={row['rho_ss']:+.4e} "
              f"r={row['r']:.5f} n_hold={row['n_hold']} valid={row['valid']}", flush=True)
    OUTDIR6.mkdir(parents=True, exist_ok=True)
    (OUTDIR6 / "rscan.json").write_text(json.dumps(out, indent=2))
    print(f"-> {OUTDIR6/'rscan.json'}")


def exp_ocbracket(args) -> None:
    """Modulation-bandwidth (Omega_c) bracket at a FIXED observation point.

    In `rscan` the probe is re-chosen per row as the deepest dip in the
    guarded region, so an Omega_c change moves the probe as well as the
    physics.  This isolates the bandwidth effect."""
    out = []
    for w, x0 in ((0.08, 0.4425), (0.05, 0.3525)):
        for oc in args.Omega_c:
            cav = Cavity(N=args.N)
            base = Drive(delta0=args.delta0, wd=args.wd_over_w1 * pi,
                         x_c=0.2, w=w, Omega_c=oc * pi)
            K = build_K(cav, base)
            drv = replace(base, kappa=pi / args.Q1)
            row = coherence_row(cav, drv, K, x0, M_samples=args.M)
            row.pop("curve_n"), row.pop("curve_rho")
            row["Omega_c_over_w1"] = oc
            out.append(row)
            print(f"w={w} Omega_c={oc:g}w1 x0={x0}: rho_F={row['rho_F']:+.4e} "
                  f"rho_ss={row['rho_ss']:+.4e} r={row['r']:.5f} "
                  f"n_hold={row['n_hold']} valid={row['valid']}", flush=True)
    OUTDIR6.mkdir(parents=True, exist_ok=True)
    (OUTDIR6 / "omega_c_bracket.json").write_text(json.dumps(out, indent=2))
    print(f"-> {OUTDIR6/'omega_c_bracket.json'}")


def exp_cohqi(args) -> None:
    """F3 gate on the time-resolved damped trajectory: instantaneous
    rho(x0, t) from the Floquet vacuum through the crossover, smeared against
    the optimal 1+1D Flanagan worldline bound."""
    cav = Cavity(N=args.N)
    base = Drive(delta0=args.delta0, wd=args.wd_over_w1 * pi, x_c=args.x_c,
                 w=args.w)
    K = build_K(cav, base)
    xs = np.linspace(0.02, 0.98, 385)
    x0, rho_dip, row0 = pick_probe(cav, base, K, xs)
    rep = {"x0": x0, "delta0": base.delta0, "wd_over_w1": base.wd / pi,
           "x_c": base.x_c, "w": base.w, "rho_F": rho_dip,
           "sigma_star_flanagan": float(np.sqrt(-1.0 / (24 * pi * rho_dip))),
           "scans": []}
    x_probe = np.array([x0, 0.6, 0.75, 0.9])
    for Q1 in args.Q1:
        for M in args.M:
            drv = replace(base, kappa=pi / Q1)
            ev = DampedFloquetEvolution(cav, drv, K, M_samples=M)
            Q = rho_point_form(cav, x0)
            G, c = period_avg_form(ev.fl, Q)
            n_hold = crossover_period(ev, G, c)
            # always run well past the hold so the smearing kernels also see
            # the drive-heated positive tail that follows it
            n_run = int(max(64, min(250, 6 * n_hold)))
            ts, rho_t = [], []
            for n in range(n_run):
                Vn = ev.V(n)
                for j, (Pj, Cj) in enumerate(zip(ev.fl["Phis"], ev.fl["Cs"])):
                    Vt = Pj @ Vn @ Pj.T + Cj
                    rho_t.append(rho_profile(cav, Vt, x_probe))
                    ts.append((n + (j + 1) / M) * ev.Td)
            ts = np.array(ts)
            rho_t = np.array(rho_t)
            sig = np.array([0.05, 0.1, 0.2, 0.5, 1.0, 2.0, 5.0, 10.0, 20.0,
                            50.0])
            scan = qi_scan(ts, rho_t, sig)
            worst_ratio = max(
                [(-g["worst_smeared"]) / (-g["bound"]) for g in scan] or [0.0])
            rep["scans"].append({
                "Q1": Q1, "M": M, "n_hold": n_hold, "n_run": n_run,
                "dt": float(ts[1] - ts[0]),
                "inst_rho_min": float(rho_t.min()),
                "period_avg_min": float(min(coherence_curve(
                    ev, G, c, np.arange(min(n_run, 200))))),
                "flanagan_scan": scan,
                "worst_over_bound": worst_ratio,
                "sigma_cross": next((g["sigma"] for g in scan if not g["ok"]),
                                    None),
            })
            print(f"Q1={Q1:g} M={M}: n_hold={n_hold} inst_min={rho_t.min():.3e} "
                  f"worst/bound={worst_ratio:.3f} "
                  f"sigma_cross={rep['scans'][-1]['sigma_cross']}", flush=True)
    OUTDIR6.mkdir(parents=True, exist_ok=True)
    fn = OUTDIR6 / f"coherence_qi_{args.tag}.json"
    fn.write_text(json.dumps(rep, indent=2))
    print(f"-> {fn}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)

    sub.add_parser("validate")

    p = sub.add_parser("scan")
    p.add_argument("--N", type=int, default=40)
    p.add_argument("--kappa", type=float, default=0.0)

    p = sub.add_parser("deep")
    p.add_argument("--N", type=int, default=40)
    p.add_argument("--delta0", type=float, default=0.2)
    p.add_argument("--wd-over-w1", type=float, default=2.35)
    p.add_argument("--kappa", type=float, default=0.0)

    p = sub.add_parser("qi")
    p.add_argument("--N", type=int, default=40)
    p.add_argument("--delta0", type=float, default=0.2)
    p.add_argument("--wd-over-w1", type=float, default=2.35)
    p.add_argument("--kappa", type=float, default=0.0)

    sub.add_parser("freewindow")

    p = sub.add_parser("optimize")
    p.add_argument("--N", type=int, default=32)
    p.add_argument("--x0", type=float, default=0.7)
    p.add_argument("--kappa", type=float, default=0.0)
    p.add_argument("--maxiter", type=int, default=25)
    p.add_argument("--workers", type=int, default=4)

    p = sub.add_parser("coherence", help="N6: hold time vs Q (Q-8)")
    p.add_argument("--N", type=int, default=40)
    p.add_argument("--M", type=int, default=32)
    p.add_argument("--delta0", type=float, default=0.2)
    p.add_argument("--wd-over-w1", type=float, default=0.3074)
    p.add_argument("--Q1", type=float, nargs="+",
                   default=[1.6e3, 6e3, 2e4, 6e4, 2e5, 6e5, 2e6, 6e6, 2e7])

    p = sub.add_parser("rscan", help="N6: is the prefactor r improvable?")
    p.add_argument("--N", type=int, default=40)
    p.add_argument("--M", type=int, default=32)
    p.add_argument("--Q1", type=float, default=2e5)

    p = sub.add_parser("ocbracket", help="N6: Omega_c bracket at fixed probe")
    p.add_argument("--N", type=int, default=40)
    p.add_argument("--M", type=int, default=32)
    p.add_argument("--delta0", type=float, default=0.2)
    p.add_argument("--wd-over-w1", type=float, default=0.3074)
    p.add_argument("--Q1", type=float, default=2e5)
    p.add_argument("--Omega-c", type=float, nargs="+", default=[8.0, 10.0, 12.0])

    p = sub.add_parser("cohqi", help="N6: F3 worldline-QI gate, damped run")
    p.add_argument("--N", type=int, default=40)
    p.add_argument("--M", type=int, nargs="+", default=[128, 256])
    p.add_argument("--delta0", type=float, default=0.2)
    p.add_argument("--wd-over-w1", type=float, default=0.3074)
    p.add_argument("--x-c", type=float, default=0.2)
    p.add_argument("--w", type=float, default=0.08)
    p.add_argument("--tag", type=str, default="default")
    p.add_argument("--Q1", type=float, nargs="+", default=[2e3, 2e4, 2e5])

    args = ap.parse_args()
    {"validate": exp_validate, "scan": exp_scan, "deep": exp_deep,
     "qi": exp_qi, "freewindow": exp_freewindow, "optimize": exp_optimize,
     "coherence": exp_coherence, "rscan": exp_rscan,
     "ocbracket": exp_ocbracket, "cohqi": exp_cohqi}[args.cmd](args)


if __name__ == "__main__":
    main()
