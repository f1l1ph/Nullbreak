"""Training loop for the JAX surrogate model."""

import jax
import jax.numpy as jnp
import optax

from surrogate.model import CasimirMLP


def train(X_train, y_train, X_val, y_val, epochs=1000, lr=1e-3):
    """Train the Casimir MLP surrogate.

    Uses Adam with cosine decay.
    """
    model = CasimirMLP(input_dim=X_train.shape[1])
    params = model.params

    schedule = optax.cosine_decay_schedule(lr, epochs, 0.01)
    optimizer = optax.adam(schedule)
    opt_state = optimizer.init(params)

    def loss_fn(params, X, y):
        pred = CasimirMLP.forward(params, X)
        return jnp.mean((pred - y) ** 2)

    grad_fn = jax.grad(loss_fn)

    for epoch in range(epochs):
        grads = grad_fn(params, X_train, y_train)
        updates, opt_state = optimizer.update(grads, opt_state, params)
        params = optax.apply_updates(params, updates)

        if epoch % 100 == 0:
            train_loss = loss_fn(params, X_train, y_train)
            val_loss = loss_fn(params, X_val, y_val)
            print(f"Epoch {epoch}: train={train_loss:.6f}, val={val_loss:.6f}")

    return params
