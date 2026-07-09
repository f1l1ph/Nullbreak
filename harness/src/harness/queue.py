"""Redis/rq queue interface for compute job scheduling."""

import json
import hashlib


def enqueue_run(module: str, config: dict, git_sha: str, seed: int = None) -> int:
    """Enqueue a compute run via the harness queue.

    TODO: implement when redis + rq are set up.
    """
    raise NotImplementedError("Harness queue not yet implemented")


def config_hash(config: dict) -> str:
    """SHA256 hash of a config dict for reproducibility tracking."""
    return hashlib.sha256(
        json.dumps(config, sort_keys=True).encode()
    ).hexdigest()
