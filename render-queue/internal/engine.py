"""Core internal engine for render-queue (SQLite WAL priority queue & retry state machine)."""

import json
import sqlite3
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import List, Optional
from .models import JobStatus, RenderJob, RenderJobCreate


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


class RenderQueueStore:
    """SQLite WAL-backed render job queue with priority ordering and automatic retry."""

    def __init__(self, db_path: str | Path = ":memory:") -> None:
        self._conn = sqlite3.connect(str(db_path), check_same_thread=False)
        self._conn.row_factory = sqlite3.Row
        self._conn.execute("PRAGMA journal_mode=WAL;")
        self._conn.execute("PRAGMA synchronous=NORMAL;")
        self._conn.execute(
            """
            CREATE TABLE IF NOT EXISTS render_jobs (
                job_id TEXT PRIMARY KEY,
                project_id TEXT NOT NULL,
                preset TEXT NOT NULL,
                priority INTEGER NOT NULL,
                status TEXT NOT NULL,
                attempts INTEGER NOT NULL DEFAULT 0,
                max_retries INTEGER NOT NULL DEFAULT 2,
                payload_json TEXT NOT NULL,
                output_uri TEXT,
                last_error TEXT,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            );
            """
        )
        self._conn.execute(
            "CREATE INDEX IF NOT EXISTS idx_render_jobs_queue ON render_jobs(status, priority DESC, created_at ASC);"
        )
        self._conn.commit()

    def close(self) -> None:
        self._conn.close()

    def _row_to_job(self, row: sqlite3.Row) -> RenderJob:
        return RenderJob(
            job_id=row["job_id"],
            project_id=row["project_id"],
            preset=row["preset"],
            priority=row["priority"],
            status=row["status"],
            attempts=row["attempts"],
            max_retries=row["max_retries"],
            payload=json.loads(row["payload_json"]),
            output_uri=row["output_uri"],
            last_error=row["last_error"],
            created_at=row["created_at"],
            updated_at=row["updated_at"],
        )

    def enqueue(self, req: RenderJobCreate) -> RenderJob:
        job_id = f"job_{uuid.uuid4().hex[:12]}"
        now = _utc_now()
        self._conn.execute(
            """
            INSERT INTO render_jobs (
                job_id, project_id, preset, priority, status, attempts, max_retries,
                payload_json, output_uri, last_error, created_at, updated_at
            ) VALUES (?, ?, ?, ?, 'queued', 0, ?, ?, NULL, NULL, ?, ?)
            """,
            (
                job_id,
                req.project_id,
                req.preset,
                req.priority,
                req.max_retries,
                json.dumps(req.payload),
                now,
                now,
            ),
        )
        self._conn.commit()
        return self.get_job(job_id)  # type: ignore[return-value]

    def get_job(self, job_id: str) -> Optional[RenderJob]:
        row = self._conn.execute("SELECT * FROM render_jobs WHERE job_id = ?", (job_id,)).fetchone()
        return self._row_to_job(row) if row else None

    def list_jobs(self, status: Optional[JobStatus] = None) -> List[RenderJob]:
        if status is not None:
            rows = self._conn.execute(
                "SELECT * FROM render_jobs WHERE status = ? ORDER BY priority DESC, created_at ASC",
                (status,),
            ).fetchall()
        else:
            rows = self._conn.execute(
                "SELECT * FROM render_jobs ORDER BY priority DESC, created_at ASC"
            ).fetchall()
        return [self._row_to_job(r) for r in rows]

    def claim_next(self) -> Optional[RenderJob]:
        """Atomically claim the highest-priority queued job and transition it to running."""
        with self._conn:
            row = self._conn.execute(
                """
                SELECT job_id FROM render_jobs
                WHERE status = 'queued'
                ORDER BY priority DESC, created_at ASC
                LIMIT 1
                """
            ).fetchone()
            if row is None:
                return None
            now = _utc_now()
            self._conn.execute(
                """
                UPDATE render_jobs
                SET status = 'running', attempts = attempts + 1, updated_at = ?
                WHERE job_id = ? AND status = 'queued'
                """,
                (now, row["job_id"]),
            )
        return self.get_job(row["job_id"])

    def complete_job(self, job_id: str, output_uri: Optional[str] = None) -> RenderJob:
        job = self.get_job(job_id)
        if job is None:
            raise ValueError(f"Unknown job_id: {job_id}")
        if job.status != "running":
            raise ValueError(f"Cannot complete job in status '{job.status}'")
        now = _utc_now()
        self._conn.execute(
            "UPDATE render_jobs SET status = 'completed', output_uri = ?, updated_at = ? WHERE job_id = ?",
            (output_uri, now, job_id),
        )
        self._conn.commit()
        return self.get_job(job_id)  # type: ignore[return-value]

    def fail_job(self, job_id: str, error: str) -> RenderJob:
        """Mark a running job failed, or re-queue if attempts <= max_retries."""
        job = self.get_job(job_id)
        if job is None:
            raise ValueError(f"Unknown job_id: {job_id}")
        if job.status != "running":
            raise ValueError(f"Cannot fail job in status '{job.status}'")
        next_status: JobStatus = "queued" if job.attempts <= job.max_retries else "failed"
        now = _utc_now()
        self._conn.execute(
            "UPDATE render_jobs SET status = ?, last_error = ?, updated_at = ? WHERE job_id = ?",
            (next_status, error, now, job_id),
        )
        self._conn.commit()
        return self.get_job(job_id)  # type: ignore[return-value]

    def cancel_job(self, job_id: str) -> RenderJob:
        job = self.get_job(job_id)
        if job is None:
            raise ValueError(f"Unknown job_id: {job_id}")
        if job.status in ("completed", "failed", "cancelled"):
            raise ValueError(f"Cannot cancel terminal job in status '{job.status}'")
        now = _utc_now()
        self._conn.execute(
            "UPDATE render_jobs SET status = 'cancelled', updated_at = ? WHERE job_id = ?",
            (now, job_id),
        )
        self._conn.commit()
        return self.get_job(job_id)  # type: ignore[return-value]
