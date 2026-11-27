"""Core internal engine for frame-review (SMPTE timecode math & SQLite WAL comment store)."""

import math
import re
import sqlite3
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import List, Optional
from .models import (
    CommentStatus,
    FrameComment,
    FrameCommentCreate,
    FrameCommentUpdate,
    TimecodeResult,
)

_TC_RE = re.compile(r"^(\d{2}):(\d{2}):(\d{2})[:;](\d{2})$")


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _drop_frames_per_minute(fps: float) -> int:
    if abs(fps - 29.97) < 0.05 or abs(fps - 30000 / 1001) < 0.05:
        return 2
    if abs(fps - 59.94) < 0.05 or abs(fps - 60000 / 1001) < 0.05:
        return 4
    return 0


def timecode_to_frame(timecode: str, fps: float = 24.0, drop_frame: bool = False) -> TimecodeResult:
    """Convert SMPTE timecode (HH:MM:SS:FF or HH:MM:SS;FF) to a 0-based frame index."""
    match = _TC_RE.match(timecode.strip())
    if not match:
        raise ValueError(f"Invalid SMPTE timecode format: '{timecode}'")
    hh, mm, ss, ff = (int(g) for g in match.groups())
    nominal_fps = round(fps)
    if mm >= 60 or ss >= 60 or ff >= nominal_fps:
        raise ValueError(f"Timecode component out of range for {fps} fps: '{timecode}'")

    total_minutes = hh * 60 + mm
    if drop_frame:
        df = _drop_frames_per_minute(fps)
        if df == 0:
            raise ValueError(f"Drop-frame timecode is only valid for 29.97/59.94 fps, got {fps}")
        dropped = df * (total_minutes - (total_minutes // 10))
        frame_index = ((hh * 3600 + mm * 60 + ss) * nominal_fps + ff) - dropped
    else:
        frame_index = (hh * 3600 + mm * 60 + ss) * nominal_fps + ff

    return TimecodeResult(
        frame_index=frame_index,
        timecode=timecode.strip(),
        fps=fps,
        drop_frame=drop_frame,
        seconds=round(frame_index / fps, 4),
    )


def frame_to_timecode(frame_index: int, fps: float = 24.0, drop_frame: bool = False) -> TimecodeResult:
    """Convert a 0-based frame index to SMPTE timecode (HH:MM:SS:FF or HH:MM:SS;FF)."""
    if frame_index < 0:
        raise ValueError("frame_index must be >= 0")
    nominal_fps = round(fps)

    if drop_frame:
        df = _drop_frames_per_minute(fps)
        if df == 0:
            raise ValueError(f"Drop-frame timecode is only valid for 29.97/59.94 fps, got {fps}")
        frames_per_10min = nominal_fps * 600 - df * 9
        frames_per_min = nominal_fps * 60 - df
        d = frame_index // frames_per_10min
        m = frame_index % frames_per_10min
        if m >= nominal_fps * 60:
            adjusted = frame_index + df * 9 * d + df * ((m - nominal_fps * 60) // frames_per_min + 1)
        else:
            adjusted = frame_index + df * 9 * d
        sep = ";"
    else:
        adjusted = frame_index
        sep = ":"

    ff = adjusted % nominal_fps
    total_sec = adjusted // nominal_fps
    ss = total_sec % 60
    mm = (total_sec // 60) % 60
    hh = (total_sec // 3600) % 24
    tc = f"{hh:02d}:{mm:02d}:{ss:02d}{sep}{ff:02d}"

    return TimecodeResult(
        frame_index=frame_index,
        timecode=tc,
        fps=fps,
        drop_frame=drop_frame,
        seconds=round(frame_index / fps, 4),
    )


class FrameCommentStore:
    """SQLite WAL-backed CRUD store for frame-accurate review comments."""

    def __init__(self, db_path: str | Path = ":memory:") -> None:
        self._db_path = str(db_path)
        self._conn = sqlite3.connect(self._db_path, check_same_thread=False)
        self._conn.row_factory = sqlite3.Row
        self._conn.execute("PRAGMA journal_mode=WAL;")
        self._conn.execute("PRAGMA synchronous=NORMAL;")
        self._conn.execute(
            """
            CREATE TABLE IF NOT EXISTS frame_comments (
                id TEXT PRIMARY KEY,
                asset_id TEXT NOT NULL,
                frame_index INTEGER NOT NULL,
                timecode TEXT NOT NULL,
                author TEXT NOT NULL,
                body TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'open',
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            );
            """
        )
        self._conn.execute(
            "CREATE INDEX IF NOT EXISTS idx_frame_comments_asset ON frame_comments(asset_id, frame_index);"
        )
        self._conn.commit()

    def close(self) -> None:
        self._conn.close()

    def _row_to_model(self, row: sqlite3.Row) -> FrameComment:
        return FrameComment(
            id=row["id"],
            asset_id=row["asset_id"],
            frame_index=row["frame_index"],
            timecode=row["timecode"],
            author=row["author"],
            body=row["body"],
            status=row["status"],
            created_at=row["created_at"],
            updated_at=row["updated_at"],
        )

    def create_comment(self, req: FrameCommentCreate) -> FrameComment:
        tc = frame_to_timecode(req.frame_index, fps=req.fps).timecode
        cid = f"cmt_{uuid.uuid4().hex[:12]}"
        now = _utc_now()
        self._conn.execute(
            """
            INSERT INTO frame_comments (id, asset_id, frame_index, timecode, author, body, status, created_at, updated_at)
            VALUES (?, ?, ?, ?, ?, ?, 'open', ?, ?)
            """,
            (cid, req.asset_id, req.frame_index, tc, req.author, req.body, now, now),
        )
        self._conn.commit()
        return self.get_comment(cid)  # type: ignore[return-value]

    def get_comment(self, comment_id: str) -> Optional[FrameComment]:
        row = self._conn.execute("SELECT * FROM frame_comments WHERE id = ?", (comment_id,)).fetchone()
        return self._row_to_model(row) if row else None

    def list_comments(
        self,
        asset_id: str,
        status: Optional[CommentStatus] = None,
        min_frame: Optional[int] = None,
        max_frame: Optional[int] = None,
    ) -> List[FrameComment]:
        query = "SELECT * FROM frame_comments WHERE asset_id = ?"
        params: list[object] = [asset_id]
        if status is not None:
            query += " AND status = ?"
            params.append(status)
        if min_frame is not None:
            query += " AND frame_index >= ?"
            params.append(min_frame)
        if max_frame is not None:
            query += " AND frame_index <= ?"
            params.append(max_frame)
        query += " ORDER BY frame_index ASC, created_at ASC"
        rows = self._conn.execute(query, params).fetchall()
        return [self._row_to_model(r) for r in rows]

    def update_comment(self, comment_id: str, req: FrameCommentUpdate) -> Optional[FrameComment]:
        existing = self.get_comment(comment_id)
        if existing is None:
            return None
        new_body = req.body if req.body is not None else existing.body
        new_status = req.status if req.status is not None else existing.status
        now = _utc_now()
        self._conn.execute(
            "UPDATE frame_comments SET body = ?, status = ?, updated_at = ? WHERE id = ?",
            (new_body, new_status, now, comment_id),
        )
        self._conn.commit()
        return self.get_comment(comment_id)

    def delete_comment(self, comment_id: str) -> bool:
        cur = self._conn.execute("DELETE FROM frame_comments WHERE id = ?", (comment_id,))
        self._conn.commit()
        return cur.rowcount > 0
