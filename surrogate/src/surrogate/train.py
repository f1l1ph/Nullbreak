"""Training loop for the Casimir surrogate MLP (Task J).

Adam + cosine decay on MSE in log10|E/A| space; per-interval metrics
(log-space loss/MAE and linear-space median relative error) appended to a
JSONL training log for provenance.

Usage:
    python -m surrogate.train --data data/t1_surrogate/sweep-001.jsonl \\
        --out data/surrogate/params.json \\
        --log data/surrogate/training-log.jsonl
"""

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

import jax
import jax.numpy as jnp
import numpy as np
import optax

from surrogate.data import load_sweep
from surrogate.model import apply, init_params, save_params


def train(X, y, steps=2000, lr=3e-3, seed=0, hidden=(32, 32),
          log_path=None, log_every=100, log_extra=None):
    """Train the MLP; returns (params, history)."""
    X = jnp.asarray(X, dtype=jnp.float32)
    y = jnp.asarray(y, dtype=jnp.float32)
    params = init_params(jax.random.PRNGKey(seed), hidden=hidden)
    schedule = optax.cosine_decay_schedule(lr, steps, 0.01)
    optimizer = optax.adam(schedule)
    opt_state = optimizer.init(params)

    def loss_fn(p):
        return jnp.mean((apply(p, X) - y) ** 2)

    @jax.jit
    def step(p, s):
        loss, grads = jax.value_and_grad(loss_fn)(p)
        updates, s = optimizer.update(grads, s, p)
        return optax.apply_updates(p, updates), s, loss

    log_file = Path(log_path) if log_path else None
    if log_file:
        log_file.parent.mkdir(parents=True, exist_ok=True)

    history = []
    for i in range(steps):
        params, opt_state, loss = step(params, opt_state)
        if i % log_every == 0 or i == steps - 1:
            pred = apply(params, X)
            mae_log = float(jnp.mean(jnp.abs(pred - y)))
            # linear-space relative error: |10^pred - 10^y| / 10^y
            rel = np.abs(10.0 ** np.array(pred) - 10.0 ** np.array(y)) / 10.0 ** np.array(y)
            rec = {
                "step": i,
                "loss": float(loss),
                "mae_log10": mae_log,
                "median_rel_err": float(np.median(rel)),
                "n_train": int(X.shape[0]),
                "timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                **(log_extra or {}),
            }
            history.append(rec)
            if log_file:
                with log_file.open("a") as fh:
                    fh.write(json.dumps(rec) + "\n")
    return params, history


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Train the T1 Casimir surrogate")
    ap.add_argument("--data", type=Path,
                    default=Path("data/t1_surrogate/sweep-001.jsonl"))
    ap.add_argument("--out", type=Path, default=Path("data/surrogate/params.json"))
    ap.add_argument("--log", type=Path,
                    default=Path("data/surrogate/training-log.jsonl"))
    ap.add_argument("--steps", type=int, default=2000)
    ap.add_argument("--seed", type=int, default=0)
    args = ap.parse_args(argv)

    ds = load_sweep(args.data)
    params, history = train(ds["X"], ds["y"], steps=args.steps, seed=args.seed,
                            log_path=args.log,
                            log_extra={"data": str(args.data),
                                       "git_sha": ds["rows"][0].get("git_sha")})
    args.out.parent.mkdir(parents=True, exist_ok=True)
    save_params(params, args.out)
    last = history[-1]
    print(f"trained on {last['n_train']} rows: loss={last['loss']:.3e} "
          f"mae_log10={last['mae_log10']:.4f} "
          f"median_rel_err={last['median_rel_err']:.2%}")
    print(f"wrote {args.out} and {args.log}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
