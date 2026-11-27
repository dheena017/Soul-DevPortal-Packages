"""Core internal engine for version-history (content-addressed snapshots, structural diff, SemVer)."""

import hashlib
import json
import re
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional
from .models import (
    CreateSnapshotRequest,
    ProjectSnapshot,
    SemVerPart,
    SemVerResult,
    SnapshotDiffItem,
    SnapshotDiffReport,
)

_SEMVER_RE = re.compile(r"^v?(\d+)\.(\d+)\.(\d+)$")


def _canonical_hash(payload: Dict[str, Any]) -> str:
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def bump_semver(version: str, part: SemVerPart = "patch") -> SemVerResult:
    """Parse and increment a semantic version string (major.minor.patch)."""
    match = _SEMVER_RE.match(version.strip())
    if not match:
        raise ValueError(f"Invalid semantic version: '{version}'")
    major, minor, patch = (int(g) for g in match.groups())
    if part == "major":
        major += 1
        minor = 0
        patch = 0
    elif part == "minor":
        minor += 1
        patch = 0
    else:
        patch += 1
    next_v = f"{major}.{minor}.{patch}"
    return SemVerResult(
        previous=version.strip().lstrip("v"),
        next_version=next_v,
        major=major,
        minor=minor,
        patch=patch,
    )


def diff_snapshots(base: Dict[str, Any], target: Dict[str, Any], prefix: str = "") -> SnapshotDiffReport:
    """Compute a recursive structural diff between two JSON-like dictionaries."""
    items: List[SnapshotDiffItem] = []

    def _walk(a: Any, b: Any, path: str) -> None:
        if isinstance(a, dict) and isinstance(b, dict):
            keys = sorted(set(a.keys()) | set(b.keys()))
            for k in keys:
                sub = f"{path}.{k}" if path else str(k)
                if k not in a:
                    items.append(SnapshotDiffItem(path=sub, kind="added", after=b[k]))
                elif k not in b:
                    items.append(SnapshotDiffItem(path=sub, kind="removed", before=a[k]))
                else:
                    _walk(a[k], b[k], sub)
        elif a != b:
            items.append(SnapshotDiffItem(path=path or "$", kind="changed", before=a, after=b))

    _walk(base, target, prefix)
    return SnapshotDiffReport(total_changes=len(items), items=items)


class VersionHistoryStore:
    """In-memory content-addressed snapshot store with parent lineage."""

    def __init__(self) -> None:
        self._snapshots: Dict[str, ProjectSnapshot] = {}
        self._by_project: Dict[str, List[str]] = {}

    def create_snapshot(self, req: CreateSnapshotRequest) -> ProjectSnapshot:
        if req.parent_id and req.parent_id not in self._snapshots:
            raise ValueError(f"Unknown parent_id: '{req.parent_id}'")

        existing_ids = self._by_project.get(req.project_id, [])
        if req.version:
            ver = req.version
        elif existing_ids:
            last = self._snapshots[existing_ids[-1]]
            ver = bump_semver(last.version, "patch").next_version
        else:
            ver = "0.1.0"

        content_hash = _canonical_hash(req.payload)
        snap_id = f"snap_{content_hash[:12]}"
        snap = ProjectSnapshot(
            snapshot_id=snap_id,
            project_id=req.project_id,
            parent_id=req.parent_id or (existing_ids[-1] if existing_ids else None),
            author=req.author,
            message=req.message,
            version=ver,
            content_hash=content_hash,
            payload=req.payload,
            created_at=datetime.now(timezone.utc).isoformat(),
        )
        self._snapshots[snap_id] = snap
        self._by_project.setdefault(req.project_id, []).append(snap_id)
        return snap

    def list_snapshots(self, project_id: str) -> List[ProjectSnapshot]:
        return [self._snapshots[sid] for sid in self._by_project.get(project_id, [])]

    def get_snapshot(self, snapshot_id: str) -> Optional[ProjectSnapshot]:
        return self._snapshots.get(snapshot_id)
