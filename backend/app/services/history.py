"""Saves every analysis to a local SQLite file so results survive restarts."""
import json
import sqlite3
from contextlib import closing
from datetime import datetime, timezone
from pathlib import Path

from app.config import settings


def _connect():
    path = Path(settings.DB_PATH)
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(path))
    conn.execute(
        "CREATE TABLE IF NOT EXISTS analyses ("
        "id INTEGER PRIMARY KEY, created_at TEXT, prompt TEXT, result TEXT)"
    )
    return conn


def save(prompt: str, result: dict) -> None:
    with closing(_connect()) as conn, conn:
        conn.execute(
            "INSERT INTO analyses (created_at, prompt, result) VALUES (?, ?, ?)",
            (datetime.now(timezone.utc).isoformat(), prompt, json.dumps(result)),
        )


def recent(limit: int = 10) -> list:
    with closing(_connect()) as conn:
        rows = conn.execute(
            "SELECT created_at, prompt, result FROM analyses ORDER BY id DESC LIMIT ?", (limit,)
        ).fetchall()
    return [{"created_at": c, "prompt": p, **json.loads(r)} for c, p, r in rows]
