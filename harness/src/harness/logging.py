"""Structured run logger — every run logs config hash, git SHA, seed, artifact, result, wall-time."""

import json
import sqlite3
import time
from pathlib import Path


DB_PATH = "data/index.db"


def init_db(db_path: str = DB_PATH):
    """Initialize the SQLite run index."""
    Path(db_path).parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_path)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS runs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            config_hash TEXT NOT NULL,
            git_sha TEXT NOT NULL,
            seed INTEGER,
            artifact_path TEXT,
            result_path TEXT,
            wall_time REAL,
            status TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            module TEXT NOT NULL,
            config_json TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()


def log_run(module: str, config: dict, git_sha: str, result: dict,
            wall_time: float, status: str = "success", seed: int = None,
            db_path: str = DB_PATH) -> int:
    """Log a completed run to the SQLite index."""
    from harness.queue import config_hash

    conn = sqlite3.connect(db_path)
    cur = conn.execute(
        """INSERT INTO runs (config_hash, git_sha, seed, artifact_path, result_path,
           wall_time, status, module, config_json)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
        (
            config_hash(config),
            git_sha,
            seed,
            result.get("artifact_path"),
            result.get("result_path"),
            wall_time,
            status,
            module,
            json.dumps(config),
        )
    )
    run_id = cur.lastrowid
    conn.commit()
    conn.close()
    return run_id


def get_run(run_id: int, db_path: str = DB_PATH) -> dict:
    """Retrieve a run's metadata."""
    conn = sqlite3.connect(db_path)
    cur = conn.execute("SELECT * FROM runs WHERE id = ?", (run_id,))
    row = cur.fetchone()
    conn.close()
    if row is None:
        return {}
    cols = ["id", "config_hash", "git_sha", "seed", "artifact_path",
            "result_path", "wall_time", "status", "created_at", "module", "config_json"]
    return dict(zip(cols, row))
