"""FastAPI public router for @workspace/version-history."""

from typing import List
from fastapi import APIRouter, HTTPException
from internal.engine import VersionHistoryStore, bump_semver, diff_snapshots
from internal.models import (
    CreateSnapshotRequest,
    ProjectSnapshot,
    SemVerBumpRequest,
    SemVerResult,
    SnapshotDiffReport,
    SnapshotDiffRequest,
)

router = APIRouter(prefix="/api/version-history", tags=["version-history"])
_store = VersionHistoryStore()


@router.post("/snapshots", response_model=ProjectSnapshot, status_code=201)
async def create_snapshot_endpoint(req: CreateSnapshotRequest) -> ProjectSnapshot:
    """Create a content-addressed project snapshot."""
    try:
        return _store.create_snapshot(req)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.get("/snapshots/{project_id}", response_model=List[ProjectSnapshot])
async def list_snapshots_endpoint(project_id: str) -> List[ProjectSnapshot]:
    """List snapshots for a project in chronological order."""
    return _store.list_snapshots(project_id)


@router.post("/diff", response_model=SnapshotDiffReport)
async def diff_endpoint(req: SnapshotDiffRequest) -> SnapshotDiffReport:
    """Compute a recursive structural diff between two snapshot payloads."""
    return diff_snapshots(req.base_payload, req.target_payload)


@router.post("/semver/bump", response_model=SemVerResult)
async def bump_semver_endpoint(req: SemVerBumpRequest) -> SemVerResult:
    """Bump a semantic version string."""
    try:
        return bump_semver(req.version, req.part)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
