"""SQLite WAL & system FFmpeg helpers for @workspace/core."""

from __future__ import annotations

import shutil
import sqlite3
from pathlib import Path


def has_ffmpeg() -> bool:
    """Return True if the system ffmpeg binary is available on PATH."""
    return shutil.which("ffmpeg") is not None


def configure_sqlite_wal(db_path: str | Path) -> str:
    """Ensure SQLite database file exists and is configured with WAL mode."""
    path = Path(db_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(path))
    try:
        conn.execute("PRAGMA journal_mode=WAL;")
        conn.execute("PRAGMA synchronous=NORMAL;")
        conn.execute("PRAGMA foreign_keys=ON;")
        mode = conn.execute("PRAGMA journal_mode;").fetchone()
        return str(mode[0] if mode else "wal")
    finally:
        conn.close()
