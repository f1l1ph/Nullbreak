"""JAX model definitions for the Casimir energy surrogate.

Stage 1: MLP on geometry descriptors.
Stage 2: Neural operator (FNO/DeepONet) on mesh/field input.
"""

from functools import partial

import jax
import jax.numpy as jnp


class CasimirMLP:
    """Stage 1: MLP mapping geometry parameters → Casimir energy density.

    Input: geometry descriptor vector (gap, material params, shape params)
    Output: energy density (J/m³), total energy per unit area (J/m²)
    """

    def __init__(self, input_dim: int = 8, hidden_dims: list[int] = None):
        self.input_dim = input_dim
        self.hidden_dims = hidden_dims or [128, 128, 64, 32]
        self.params = self._init_params()

    def _init_params(self) -> dict:
        """Initialize network parameters."""
        params = {}
        dims = [self.input_dim] + self.hidden_dims + [2]  # 2 outputs: density + total/area
        key = jax.random.PRNGKey(42)

        for i in range(len(dims) - 1):
            key, subkey = jax.random.split(key)
            w = jax.random.normal(subkey, (dims[i], dims[i + 1])) * 0.01
            b = jnp.zeros(dims[i + 1])
            params[f"W{i}"] = w
            params[f"b{i}"] = b

        return params

    @staticmethod
    def forward(params: dict, x: jnp.ndarray) -> jnp.ndarray:
        """Forward pass: geometry descriptor → [energy_density, total_energy_per_area]."""
        n_layers = len([k for k in params if k.startswith("W")])
        h = x
        for i in range(n_layers):
            h = jnp.dot(h, params[f"W{i}"]) + params[f"b{i}"]
            if i < n_layers - 1:
                h = jax.nn.gelu(h)
        return h
