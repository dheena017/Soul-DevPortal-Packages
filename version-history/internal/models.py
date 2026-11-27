"""Pydantic schemas for version-history (snapshot DAG, structural diff, SemVer)."""

from typing import Any, Dict, List, Literal, Optional
from pydantic import BaseModel, Field

DiffKind = Literal["added", "removed", "changed"]
SemVerPart = Literal["major", "minor", "patch"]


class CreateSnapshotRequest(BaseModel):
    project_id: str = Field(..., min_length=1)
    author: str = Field(..., min_length=1)
    message: str = Field(..., min_length=1)
    payload: Dict[str, Any]
    parent_id: Optional[str] = None
    version: Optional[str] = None


class ProjectSnapshot(BaseModel):
    snapshot_id: str
    project_id: str
    parent_id: Optional[str] = None
    author: str
    message: str
    version: str
    content_hash: str
    payload: Dict[str, Any]
    created_at: str


class SnapshotDiffItem(BaseModel):
    path: str
    kind: DiffKind
    before: Any = None
    after: Any = None


class SnapshotDiffRequest(BaseModel):
    base_payload: Dict[str, Any]
    target_payload: Dict[str, Any]


class SnapshotDiffReport(BaseModel):
    total_changes: int
    items: List[SnapshotDiffItem]


class SemVerBumpRequest(BaseModel):
    version: str
    part: SemVerPart = "patch"


class SemVerResult(BaseModel):
    previous: str
    next_version: str
    major: int
    minor: int
    patch: int
