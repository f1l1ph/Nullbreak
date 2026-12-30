"""Reproduce the local-vs-interaction test with Python 3, NumPy and SciPy.
Run python scripts/nullbreak_local.py. All outputs have SI units of J/m^3 or Pa.

Main calculation at T=0 with identical nonmagnetic dispersive half-spaces. Based on Sopova & Ford,
arXiv:quant-ph/0504143 Eq. (8), using the iridium fit from Nullbreak 027b70c.
The model excludes spatial dispersion, roughness and tunnelling. The final
section adds temperature with fixed optical data, and a T=0 damping sweep.
All extrapolations below a few nm are diagnostic, not precision predictions.
The symmetric multilayer extension uses the reflection of the stack as viewed
from a clean vacuum gap. No claim is made for a conducting gap material.
"""

import numpy as np
from scipy.constants import c, hbar
from scipy.optimize import brentq
from scipy.special import roots_legendre


def epsilon_ir(xi, gamma=3.39944e14):
    eps = 1 + 1.36301e16**2 / (xi * (xi + gamma))
    for f, pole in zip(
        (55.6627, 17.067, 2.05994, 0.218806),
        (1.03892e15, 4.14677e15, 2.12911e16, 1.10776e17),
    ):
        eps += f / (1 + (xi / pole) ** 2)
    return eps


def add_layer(r, back, film, gap):
    """Add vacuum spacing and one film to the existing stack."""
    inside = (back * gap - r) / (1 - r * back * gap)
    return (r + inside * film) / (1 + r * inside * film)


def calculate(nm, n=200, model="Ir", alpha=None, thickness=None, periods=24):
    """Integrate with x=kappa*d, mu=xi/(c*kappa) in [0,1].
    alpha is omega_p*d/c for ideal plasma. Stack calculations evaluate
    the uppermost gap (edge) and a deep, symmetric interior gap (bulk).
    """
    if not np.isfinite(nm) or nm <= 0 or n < 1:
        raise ValueError("Use a positive finite separation and positive node count")
    if model not in ("PEC", "Ir", "plasma"):
        raise ValueError("Unknown half-space model")
    if model == "plasma" and (alpha is None or not np.isfinite(alpha) or alpha <= 0):
        raise ValueError("Plasma model needs positive finite alpha")
    if thickness is not None and (
        model != "Ir" or not np.isfinite(thickness) or thickness <= 0 or periods < 1
    ):
        raise ValueError(
            "Stack geometry requires Ir, positive thickness and at least one period"
        )
    d = nm * 1e-9
    u, w = roots_legendre(n)
    x = (u[:, None] + 1) * 24
    mu = (u + 1) / 2
    xi = x * mu * c / d
    scale = hbar * c / (2 * np.pi**2 * d**4)
    weight = scale * 12 * w[:, None] * w * x**3
    gap = np.exp(-2 * x)
    if model == "PEC":
        refl = (-1.0, 1.0)
    else:
        eps = epsilon_ir(xi) if model == "Ir" else 1 + (alpha / (x * mu)) ** 2
        h = np.sqrt(1 + (eps - 1) * mu**2)
        refl = ((1 - h) / (1 + h), (eps - h) / (eps + h))
    out = {}
    for pol, r in enumerate(refl):
        if thickness is None:
            pairs = [("pair", r, r)]
        else:
            film = np.exp(-2 * x * h * thickness / nm)
            single = add_layer(r, 0, film, gap)
            stack = r
            for _ in range(periods):
                stack = add_layer(r, stack, film, gap)
            pairs = [("edge", single, stack), ("interior", stack, stack)]
        for label, left, right in pairs:
            q = left * right * gap
            mult = q / (1 - q)
            # One-reflection contribution from isolated left and right sides.
            isolated = (1 - mu**2) * (left + right) * np.exp(-x) / 2
            # Empty-space subtraction retains single reflections. Subtracting
            # both isolated sides as well gives a different local observable.
            field = -(mu**2) * mult + isolated / (1 - q)
            interaction = (-(mu**2) + isolated) * mult
            pressure = -mult
            terms = [np.log1p(-q) / (2 * x), field, interaction, pressure]
            out.setdefault(label, np.zeros(4))
            out[label] += [np.sum(weight * term) for term in terms]
    return out


def check_models():
    target = -(np.pi**2) * hbar * c / (720 * (10e-9) ** 4)
    ref = calculate(10, model="PEC")["pair"]
    np.testing.assert_allclose(ref, target * np.array([1, 1, 1, 3]), rtol=2e-7)

    def plasma(alpha):
        return calculate(100, n=120, model="plasma", alpha=alpha)["pair"][1]

    root = brentq(plasma, 30, 200)
    print(f"PEC control passed. Plasma midpoint zero near omega_p*d/c = {root:.3f}.")
    print("All columns in J/m³. E/(A d) for edge is energy of adding one film")
    print("divided by gap size. Interior column 1 is the interaction of two stacks")
    print("across one gap, not total periodic energy per period.")
    print(
        "nm     n   geometry    E/(A d)      U_mid        U_two_body    P_z          U_mid+P_z"
    )
    for s in [0.7, 5, 10, 50, 100, 500, 1000, 3000]:
        for n in (144, 320):
            result = calculate(s, n)
            if s == 0.7:
                result.update(calculate(s, n, thickness=0.52028432828))
            for label, v in result.items():
                print(
                    f"{s:5g} {n:3} {label:9}",
                    " ".join(f"{x:+12.5e}" for x in [*v, v[1] + v[3]]),
                )

    # Derivative of energy per area when all periods expand at fixed film thickness.
    def energy(step):
        d = 0.7 + step
        return calculate(d, 170, thickness=0.52028432828, periods=48)["edge"][0] * d

    ds = 1e-4
    derivative = -(energy(ds) - energy(-ds)) / (2 * ds)
    bulk = calculate(0.7, 170, thickness=0.52028432828, periods=48)["interior"][3]
    print(f"Interior P_z at 0.7 nm {bulk:.7g}, uniform-gap derivative {derivative:.7g}")
    np.testing.assert_allclose(derivative, bulk, rtol=5e-5)


def frequency_check(nm, temperature=0.0, n=144, gamma=3.39944e14):
    """Second integration with a=xi*d/c and x=kappa*d=a+v.
    For T>0 use Eq. (9), Drude zero mode (TE=0, TM=1), and add blackbody
    stress to compare to the empty zero-temperature vacuum. Material parameters
    are held fixed, even when the temperature changes. Half-spaces only.
    """
    from scipy.constants import Boltzmann as kb

    if (
        not np.isfinite([nm, temperature, gamma]).all()
        or nm <= 0
        or temperature < 0
        or gamma <= 0
    ):
        raise ValueError(
            "Use finite positive separation and damping, and nonnegative temperature"
        )
    d = nm * 1e-9
    u, w = roots_legendre(n)
    v = 24 * (u + 1)
    if temperature == 0:
        # Split the frequency axis to resolve the narrow low-frequency region.
        edges = np.array([0, 0.0001, 0.001, 0.01, 0.1, 1, 10, 48])
        half = np.diff(edges)[:, None] / 2
        a = (edges[:-1, None] + half * (1 + u)).flatten()
        wa = (half * w).flatten()
    else:
        step = 2 * np.pi * kb * temperature * d / (hbar * c)
        if step < 48 / 2_000_000:
            raise ValueError(
                "Matsubara grid exceeds two million nodes. Use T=0 for the cold limit."
            )
        a = np.arange(0.0, 48.0, step)
        wa = np.full(a.size, step)
        wa[0] /= 2
    sums = np.zeros(2)
    for start in range(0, len(a), 256):
        z = a[start : start + 256, None]
        x = z + v
        wt = wa[start : start + 256, None] * 24 * w
        eps = epsilon_ir(np.where(z == 0, 1.0, z * c / d), gamma)
        h = np.sqrt(x * x + (eps - 1) * z * z)
        te = (x - h) / (x + h)
        tm = np.where(z == 0, 1.0, (eps * x - h) / (eps * x + h))
        for r in (te, tm):
            q = r * r * np.exp(-2 * x)
            sums[0] += np.sum(
                wt * ((x * x - z * z) * r * np.exp(-x) - z * z * q) / (1 - q)
            )
            sums[1] -= np.sum(wt * x * x * q / (1 - q))
    thermal = np.pi**2 * (kb * temperature) ** 4 / (15 * (hbar * c) ** 3)
    return sums * hbar * c / (2 * np.pi**2 * d**4) + thermal * np.array([1.0, 1 / 3])


def check_frequency():
    print("Independent frequency integral. Half-spaces, idealized material fit.")
    for d in (0.7, 5.0, 100.0, 1000.0, 8400.0):
        ref = calculate(d, 380)["pair"][[1, 3]]
        alt = frequency_check(d)
        print(f"{d:g} nm max relative change {max(abs(alt / ref - 1)):.3g}")
        np.testing.assert_allclose(alt, ref, rtol=3e-4)
    for label, func, lo, hi in [
        ("midpoint field energy", lambda d: frequency_check(d)[0], 3000, 15000),
        ("normal null combination", lambda d: sum(frequency_check(d)), 500, 1500),
    ]:
        print(f"T=0 {label} zero in bracket at {brentq(func, lo, hi):.4g} nm")
    print("Fixed-response temperature check, including the thermal bath")
    for d in (1000.0, 8400.0, 10600.0):
        for T in (0.0, 4.0, 77.0, 300.0):
            a, p = frequency_check(d, T)
            print(f"{d:g} nm {T:g} K    U {a:+.6g}    U+P_z {a + p:+.6g} J/m³")

    print("Sensitivity test only. Change Drude damping at T=0, all other inputs fixed.")
    for factor in (0.01, 0.1, 1.0, 3.0):

        def probe(d, factor=factor):
            return frequency_check(d, gamma=3.39944e14 * factor)

        root_u = brentq(lambda d: probe(d)[0], 100, 100000)
        root_z = brentq(lambda d: sum(probe(d)), 100, 100000)
        print(
            f"gamma x{factor:g}   U at 0.7 nm {probe(0.7)[0]:+.5g} J/m³, "
            f"U root {root_u:.4g} nm, U+P_z root {root_z:.4g} nm"
        )


if __name__ == "__main__":
    check_models()
    check_frequency()
