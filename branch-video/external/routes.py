"""FastAPI public router for @workspace/branch-video."""

from typing import List
from fastapi import APIRouter, HTTPException
from internal.engine import advance_playback, find_paths_to_endings, validate_branch_graph
from internal.models import (
    AdvanceRequest,
    BranchGraph,
    BranchValidationReport,
    PlaybackState,
)

router = APIRouter(prefix="/api/branch-video", tags=["branch-video"])


@router.post("/validate", response_model=BranchValidationReport)
async def validate_endpoint(graph: BranchGraph) -> BranchValidationReport:
    """Validate a branching video narrative graph."""
    return validate_branch_graph(graph)


@router.post("/advance", response_model=PlaybackState)
async def advance_endpoint(req: AdvanceRequest) -> PlaybackState:
    """Advance interactive playback state given a choice."""
    try:
        return advance_playback(req.graph, req.state, req.choice_id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/paths", response_model=List[List[str]])
async def paths_endpoint(graph: BranchGraph) -> List[List[str]]:
    """Find all acyclic paths from start to terminal ending nodes."""
    return find_paths_to_endings(graph)
