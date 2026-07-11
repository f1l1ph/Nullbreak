"""JAX MLP surrogate for the T1 Casimir sweep (Task J scaffold).

Maps (gap, material, geometry) descriptors to the parallel-plate Casimir
energy per unit area. Design notes:

* **Log target.** |E/A| spans ~6 decades over the sweep (1e-10..1e-4 J/m^2),
  so the network predicts ``log10|E/A|`` and the sign (always negative for
  these geometries) is restored on output. Training on linear energy would
  just fit the largest-magnitude points.
* **Features** (input_dim = 6): ``log10(gap_nm)``, one-hot material
  ``[PEC, Au, Si, SiO2]``, and a geometry id (constant 0 for parallel plates
  — the sweep's only geometry; the slot exists so later sweeps with new
  geometries extend the space instead of reshaping it). The task's
  ``geometry_hash`` is provenance, not a feature: a hash carries no metric
  structure, so it maps to the geometry-id slot.
* Pure-functional params (dict of jnp arrays): ``init_params`` / ``apply`` /
  ``save_params`` / ``load_params``. Fully differentiable — the point of the
  surrogate is Phase-4 adjoint optimization through it.

This is a SEED scaffold: with ~18 training rows the network interpolates the
sweep, it does not generalize. Holdout evaluation becomes meaningful once
sweep-002+ adds geometry variation.
"""

import json
from pathlib import Path

import jax
import jax.numpy as jnp

MATERIALS = ("PEC", "Au", "Si", "SiO2")
# log10(gap) + one-hot + geometry_id + corrugation descriptors (sweep-002:
# h_over_d linear — analytic in even powers near h=0, keeps h->0 == flat
# exact; log10(lambda_over_d) — PFA validity is a multiplicative threshold).
# Flat rows carry (0, 0) in the new slots by convention.
INPUT_DIM = 4 + len(MATERIALS)
DEFAULT_HIDDEN = (32, 32)


def featurize(gap_nm: float, material: str, geometry_id: int = 0,
              h_over_d: float = 0.0, log10_lambda_over_d: float = 0.0) -> jnp.ndarray:
    """Descriptor vector for one configuration (flat defaults = sweep-001)."""
    if material not in MATERIALS:
        raise ValueError(f"unknown material {material!r}; known: {MATERIALS}")
    onehot = [1.0 if material == m else 0.0 for m in MATERIALS]
    return jnp.array([jnp.log10(gap_nm), *onehot, float(geometry_id),
                      float(h_over_d), float(log10_lambda_over_d)])


def init_params(key, hidden=DEFAULT_HIDDEN, input_dim=INPUT_DIM) -> dict:
    """He-initialized MLP parameters."""
    sizes = (input_dim, *hidden, 1)
    params = {}
    for i, (n_in, n_out) in enumerate(zip(sizes[:-1], sizes[1:])):
        key, sub = jax.random.split(key)
        params[f"w{i}"] = jax.random.normal(sub, (n_in, n_out)) * jnp.sqrt(2.0 / n_in)
        params[f"b{i}"] = jnp.zeros(n_out)
    return params


def apply(params: dict, x: jnp.ndarray) -> jnp.ndarray:
    """Forward pass -> predicted log10|E/A| (scalar per row)."""
    n_layers = len(params) // 2
    h = x
    for i in range(n_layers):
        h = h @ params[f"w{i}"] + params[f"b{i}"]
        if i < n_layers - 1:
            h = jax.nn.gelu(h)
    return h.squeeze(-1)


def predict_energy(params: dict, gap_nm: float, material: str,
                   geometry_id: int = 0) -> float:
    """Predicted E/A in J/m^2 (negative; sign restored from the log model)."""
    x = featurize(gap_nm, material, geometry_id)[None, :]
    return -float(10.0 ** apply(params, x)[0])


def save_params(params: dict, path) -> None:
    Path(path).write_text(json.dumps(
        {k: v.tolist() for k, v in params.items()}) + "\n")


def load_params(path) -> dict:
    raw = json.loads(Path(path).read_text())
    return {k: jnp.array(v) for k, v in raw.items()}
