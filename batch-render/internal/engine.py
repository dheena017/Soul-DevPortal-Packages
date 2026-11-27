"""Core internal engine for batch-render: preset registry, CSV parser, FFmpeg/Remotion builder, and SQLite WAL queue."""

import csv
import hashlib
import io
import json
import os
import re
import sqlite3
import tempfile
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List, Optional, Set

from .models import (
    BatchJobRecord,
    BatchRenderHealthStatus,
    BatchRenderItem,
    BatchRenderJobRequest,
    BatchRenderPlan,
    CsvBatchRequest,
    RenderPreset,
    RenderTask,
    TaskStatusUpdateRequest,
)

_PRESETS: Dict[str, RenderPreset] = {
    "1080p-landscape": RenderPreset(
        name="1080p-landscape", width=1920, height=1080, fps=30, bitrate_kbps=8000, format="mp4"
    ),
    "1080p-vertical": RenderPreset(
        name="1080p-vertical", width=1080, height=1920, fps=30, bitrate_kbps=8000, format="mp4"
    ),
    "720p-web": RenderPreset(
        name="720p-web", width=1280, height=720, fps=30, bitrate_kbps=4500, format="mp4"
    ),
    "square-1080": RenderPreset(
        name="square-1080", width=1080, height=1080, fps=30, bitrate_kbps=6000, format="mp4"
    ),
    "4k-master": RenderPreset(
        name="4k-master", width=3840, height=2160, fps=60, bitrate_kbps=25000, format="mp4"
    ),
}


def list_render_presets() -> List[RenderPreset]:
    """Return configured render output presets."""
    return list(_PRESETS.values())


def register_render_preset(preset: RenderPreset) -> RenderPreset:
    """Register or update a custom render output preset."""
    key = preset.name.strip().lower()
    if not key:
        raise ValueError("Preset name cannot be empty")
    normalized = preset.model_copy(update={"name": key})
    _PRESETS[key] = normalized
    return normalized


def _safe_slug(text: str) -> str:
    return re.sub(r"[^a-zA-Z0-9_-]+", "_", text).strip("_") or "item"


def parse_csv_to_batch_request(req: CsvBatchRequest) -> BatchRenderJobRequest:
    """Parse CSV rows (id, source_path, duration_sec, presets, and variable columns) into a BatchRenderJobRequest."""
    reader = csv.DictReader(io.StringIO(req.csv_text.strip()))
    if not reader.fieldnames:
        raise ValueError("CSV must include a header row")
    items: List[BatchRenderItem] = []
    reserved_cols = {"id", "source_path", "duration_sec", "presets"}

    for idx, row in enumerate(reader, start=1):
        clean_row = {k.strip(): (v or "").strip() for k, v in row.items() if k is not None}
        source_path = clean_row.get("source_path", "")
        if not source_path:
            raise ValueError(f"CSV row {idx} is missing required 'source_path'")
        item_id = clean_row.get("id") or f"row-{idx}"
        dur_raw = clean_row.get("duration_sec", "")
        duration_sec = float(dur_raw) if dur_raw else 10.0
        presets_raw = clean_row.get("presets", "")
        presets = (
            [p.strip() for p in re.split(r"[;|,]", presets_raw) if p.strip()]
            if presets_raw
            else list(req.default_presets)
        )
        variables = {k: v for k, v in clean_row.items() if k not in reserved_cols and v != ""}
        items.append(
            BatchRenderItem(
                id=item_id,
                source_path=source_path,
                duration_sec=duration_sec,
                variables=variables,
                presets=presets,
            )
        )

    if not items:
        raise ValueError("CSV must contain at least one data row")
    return BatchRenderJobRequest(
        job_name=req.job_name,
        items=items,
        concurrency=req.concurrency,
        output_dir=req.output_dir,
        composition_id=req.composition_id,
    )


def plan_batch_render(req: BatchRenderJobRequest) -> BatchRenderPlan:
    """Expand items x presets into deduplicated FFmpeg/Remotion render tasks with wall-clock ETA."""
    tasks: List[RenderTask] = []
    seen_keys: Set[str] = set()
    deduped_count = 0
    total_cpu_sec = 0.0

    for item in req.items:
        for preset_name in item.presets:
            key = preset_name.strip().lower()
            if key not in _PRESETS:
                raise ValueError(f"Unknown render preset '{preset_name}'.")
            preset = _PRESETS[key]

            sig_raw = f"{item.source_path}|{preset.name}|{sorted(item.variables.items())}"
            sig_hash = hashlib.sha256(sig_raw.encode("utf-8")).hexdigest()[:12]
            if sig_hash in seen_keys:
                deduped_count += 1
                continue
            seen_keys.add(sig_hash)

            out_name = f"{_safe_slug(item.id)}_{preset.name}_{sig_hash[:6]}.{preset.format}"
            out_path = f"{req.output_dir.rstrip('/')}/{out_name}"
            vf = (
                f"scale={preset.width}:{preset.height}:force_original_aspect_ratio=decrease,"
                f"pad={preset.width}:{preset.height}:(ow-iw)/2:(oh-ih)/2"
            )
            ffmpeg_args = [
                "-i",
                item.source_path,
                "-vf",
                vf,
                "-r",
                str(preset.fps),
                "-b:v",
                f"{preset.bitrate_kbps}k",
                "-y",
                out_path,
            ]
            remotion_args: List[str] = []
            if req.composition_id:
                remotion_args = [
                    "npx",
                    "remotion",
                    "render",
                    item.source_path,
                    req.composition_id,
                    out_path,
                    "--codec",
                    preset.codec,
                    "--props",
                    json.dumps(item.variables, sort_keys=True),
                ]

            pixel_mult = (preset.width * preset.height) / (1920 * 1080)
            est_sec = round(max(1.0, item.duration_sec * 0.4 * pixel_mult), 2)
            total_cpu_sec += est_sec

            tasks.append(
                RenderTask(
                    task_id=f"{item.id}__{preset.name}",
                    item_id=item.id,
                    preset_name=preset.name,
                    output_path=out_path,
                    resolved_variables=item.variables,
                    ffmpeg_args=ffmpeg_args,
                    remotion_args=remotion_args,
                    estimated_duration_sec=est_sec,
                )
            )

    wall_clock = round(total_cpu_sec / req.concurrency, 2) if tasks else 0.0
    return BatchRenderPlan(
        job_name=req.job_name,
        total_tasks=len(tasks),
        deduped_count=deduped_count,
        concurrency=req.concurrency,
        estimated_wall_clock_sec=wall_clock,
        tasks=tasks,
    )


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


class BatchRenderStore:
    """SQLite WAL job queue & task tracker for batch-render."""

    def __init__(self, db_path: str | Path | None = None) -> None:
        if db_path is None:
            db_path = Path(tempfile.gettempdir()) / "soul_devportal_batch_render.db"
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_schema()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(str(self.db_path), isolation_level=None, timeout=10.0)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA journal_mode=WAL;")
        conn.execute("PRAGMA synchronous=NORMAL;")
        return conn

    def _init_schema(self) -> None:
        conn = self._connect()
        try:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS batch_jobs (
                    job_id TEXT PRIMARY KEY,
                    job_name TEXT NOT NULL,
                    status TEXT NOT NULL,
                    total_tasks INTEGER NOT NULL,
                    deduped_count INTEGER NOT NULL,
                    concurrency INTEGER NOT NULL,
                    estimated_wall_clock_sec REAL NOT NULL,
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                );
                """
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS batch_tasks (
                    job_id TEXT NOT NULL,
                    task_id TEXT NOT NULL,
                    item_id TEXT NOT NULL,
                    preset_name TEXT NOT NULL,
                    output_path TEXT NOT NULL,
                    resolved_variables_json TEXT NOT NULL,
                    ffmpeg_args_json TEXT NOT NULL,
                    remotion_args_json TEXT NOT NULL,
                    estimated_duration_sec REAL NOT NULL,
                    status TEXT NOT NULL,
                    error_message TEXT,
                    PRIMARY KEY (job_id, task_id)
                );
                """
            )
        finally:
            conn.close()

    def _build_job_record(
        self, conn: sqlite3.Connection, jrow: sqlite3.Row, include_tasks: bool = True
    ) -> BatchJobRecord:
        trows = conn.execute(
            "SELECT * FROM batch_tasks WHERE job_id = ? ORDER BY rowid ASC",
            (jrow["job_id"],),
        ).fetchall()
        tasks = [
            RenderTask(
                task_id=r["task_id"],
                item_id=r["item_id"],
                preset_name=r["preset_name"],
                output_path=r["output_path"],
                resolved_variables=json.loads(r["resolved_variables_json"]),
                ffmpeg_args=json.loads(r["ffmpeg_args_json"]),
                remotion_args=json.loads(r["remotion_args_json"]),
                estimated_duration_sec=float(r["estimated_duration_sec"]),
                status=r["status"],
                error_message=r["error_message"],
            )
            for r in trows
        ]
        completed = sum(1 for t in tasks if t.status == "completed")
        failed = sum(1 for t in tasks if t.status == "failed")
        total = int(jrow["total_tasks"])
        progress = round((completed / total) * 100.0, 2) if total > 0 else 100.0
        return BatchJobRecord(
            job_id=jrow["job_id"],
            job_name=jrow["job_name"],
            status=jrow["status"],
            total_tasks=total,
            completed_tasks=completed,
            failed_tasks=failed,
            deduped_count=int(jrow["deduped_count"]),
            concurrency=int(jrow["concurrency"]),
            progress_pct=progress,
            estimated_wall_clock_sec=float(jrow["estimated_wall_clock_sec"]),
            created_at=jrow["created_at"],
            updated_at=jrow["updated_at"],
            tasks=tasks if include_tasks else [],
        )

    def _recompute_job_status(self, conn: sqlite3.Connection, job_id: str, now: str) -> None:
        statuses = [
            r["status"]
            for r in conn.execute("SELECT status FROM batch_tasks WHERE job_id = ?", (job_id,)).fetchall()
        ]
        if not statuses:
            new_status = "completed"
        elif all(s == "cancelled" for s in statuses):
            new_status = "cancelled"
        elif any(s == "running" for s in statuses):
            new_status = "running"
        elif any(s == "pending" for s in statuses):
            new_status = "pending"
        elif any(s == "failed" for s in statuses):
            new_status = "failed"
        else:
            new_status = "completed"
        conn.execute(
            "UPDATE batch_jobs SET status = ?, updated_at = ? WHERE job_id = ?",
            (new_status, now, job_id),
        )

    def enqueue_job(self, req: BatchRenderJobRequest) -> BatchJobRecord:
        plan = plan_batch_render(req)
        job_id = f"job_{uuid.uuid4().hex[:12]}"
        now = _utc_now()
        conn = self._connect()
        try:
            conn.execute("BEGIN IMMEDIATE;")
            conn.execute(
                """
                INSERT INTO batch_jobs (
                    job_id, job_name, status, total_tasks, deduped_count,
                    concurrency, estimated_wall_clock_sec, created_at, updated_at
                )
                VALUES (?, ?, 'pending', ?, ?, ?, ?, ?, ?)
                """,
                (
                    job_id,
                    plan.job_name,
                    plan.total_tasks,
                    plan.deduped_count,
                    plan.concurrency,
                    plan.estimated_wall_clock_sec,
                    now,
                    now,
                ),
            )
            for t in plan.tasks:
                conn.execute(
                    """
                    INSERT INTO batch_tasks (
                        job_id, task_id, item_id, preset_name, output_path,
                        resolved_variables_json, ffmpeg_args_json, remotion_args_json,
                        estimated_duration_sec, status, error_message
                    )
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 'pending', NULL)
                    """,
                    (
                        job_id,
                        t.task_id,
                        t.item_id,
                        t.preset_name,
                        t.output_path,
                        json.dumps(t.resolved_variables),
                        json.dumps(t.ffmpeg_args),
                        json.dumps(t.remotion_args),
                        t.estimated_duration_sec,
                    ),
                )
            jrow = conn.execute("SELECT * FROM batch_jobs WHERE job_id = ?", (job_id,)).fetchone()
            conn.execute("COMMIT;")
            return self._build_job_record(conn, jrow, include_tasks=True)
        except Exception:
            if conn.in_transaction:
                conn.execute("ROLLBACK;")
            raise
        finally:
            conn.close()

    def get_job(self, job_id: str) -> BatchJobRecord:
        conn = self._connect()
        try:
            jrow = conn.execute("SELECT * FROM batch_jobs WHERE job_id = ?", (job_id,)).fetchone()
            if jrow is None:
                raise KeyError(f"Batch job '{job_id}' not found")
            return self._build_job_record(conn, jrow, include_tasks=True)
        finally:
            conn.close()

    def list_jobs(self, limit: int = 50) -> List[BatchJobRecord]:
        conn = self._connect()
        try:
            jrows = conn.execute(
                "SELECT * FROM batch_jobs ORDER BY created_at DESC LIMIT ?",
                (limit,),
            ).fetchall()
            return [self._build_job_record(conn, r, include_tasks=False) for r in jrows]
        finally:
            conn.close()

    def update_task_status(
        self, job_id: str, task_id: str, req: TaskStatusUpdateRequest
    ) -> BatchJobRecord:
        now = _utc_now()
        conn = self._connect()
        try:
            conn.execute("BEGIN IMMEDIATE;")
            cur = conn.execute(
                """
                UPDATE batch_tasks
                SET status = ?, error_message = ?
                WHERE job_id = ? AND task_id = ?
                """,
                (req.status, req.error_message, job_id, task_id),
            )
            if cur.rowcount == 0:
                conn.execute("ROLLBACK;")
                raise KeyError(f"Task '{task_id}' not found in job '{job_id}'")
            self._recompute_job_status(conn, job_id, now)
            jrow = conn.execute("SELECT * FROM batch_jobs WHERE job_id = ?", (job_id,)).fetchone()
            conn.execute("COMMIT;")
            return self._build_job_record(conn, jrow, include_tasks=True)
        except Exception:
            if conn.in_transaction:
                conn.execute("ROLLBACK;")
            raise
        finally:
            conn.close()

    def cancel_job(self, job_id: str) -> BatchJobRecord:
        now = _utc_now()
        conn = self._connect()
        try:
            conn.execute("BEGIN IMMEDIATE;")
            jrow = conn.execute("SELECT * FROM batch_jobs WHERE job_id = ?", (job_id,)).fetchone()
            if jrow is None:
                conn.execute("ROLLBACK;")
                raise KeyError(f"Batch job '{job_id}' not found")
            conn.execute(
                "UPDATE batch_tasks SET status = 'cancelled' WHERE job_id = ? AND status = 'pending'",
                (job_id,),
            )
            self._recompute_job_status(conn, job_id, now)
            updated = conn.execute("SELECT * FROM batch_jobs WHERE job_id = ?", (job_id,)).fetchone()
            conn.execute("COMMIT;")
            return self._build_job_record(conn, updated, include_tasks=True)
        except Exception:
            if conn.in_transaction:
                conn.execute("ROLLBACK;")
            raise
        finally:
            conn.close()

    def retry_failed_tasks(self, job_id: str) -> BatchJobRecord:
        now = _utc_now()
        conn = self._connect()
        try:
            conn.execute("BEGIN IMMEDIATE;")
            jrow = conn.execute("SELECT * FROM batch_jobs WHERE job_id = ?", (job_id,)).fetchone()
            if jrow is None:
                conn.execute("ROLLBACK;")
                raise KeyError(f"Batch job '{job_id}' not found")
            conn.execute(
                """
                UPDATE batch_tasks
                SET status = 'pending', error_message = NULL
                WHERE job_id = ? AND status = 'failed'
                """,
                (job_id,),
            )
            self._recompute_job_status(conn, job_id, now)
            updated = conn.execute("SELECT * FROM batch_jobs WHERE job_id = ?", (job_id,)).fetchone()
            conn.execute("COMMIT;")
            return self._build_job_record(conn, updated, include_tasks=True)
        except Exception:
            if conn.in_transaction:
                conn.execute("ROLLBACK;")
            raise
        finally:
            conn.close()


_default_store: Optional[BatchRenderStore] = None


def get_default_batch_store() -> BatchRenderStore:
    global _default_store
    if _default_store is None:
        db_override = os.environ.get("BATCH_RENDER_DB_PATH")
        _default_store = BatchRenderStore(db_override)
    return _default_store


def get_health() -> BatchRenderHealthStatus:
    """Return service health metadata for batch-render."""
    return BatchRenderHealthStatus()
