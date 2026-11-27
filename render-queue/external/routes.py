"""FastAPI public router for @workspace/render-queue."""

from typing import List, Optional
from fastapi import APIRouter, HTTPException
from internal.engine import RenderQueueStore
from internal.models import (
    JobCompleteRequest,
    JobFailRequest,
    JobStatus,
    RenderJob,
    RenderJobCreate,
)

router = APIRouter(prefix="/api/render-queue", tags=["render-queue"])
_store = RenderQueueStore()


@router.post("/jobs", response_model=RenderJob, status_code=201)
async def enqueue_endpoint(req: RenderJobCreate) -> RenderJob:
    """Enqueue a new render job."""
    return _store.enqueue(req)


@router.get("/jobs", response_model=List[RenderJob])
async def list_jobs_endpoint(status: Optional[JobStatus] = None) -> List[RenderJob]:
    """List render jobs ordered by priority."""
    return _store.list_jobs(status=status)


@router.post("/jobs/claim", response_model=Optional[RenderJob])
async def claim_next_endpoint() -> Optional[RenderJob]:
    """Claim the next highest-priority queued render job."""
    return _store.claim_next()


@router.post("/jobs/{job_id}/complete", response_model=RenderJob)
async def complete_job_endpoint(job_id: str, req: JobCompleteRequest) -> RenderJob:
    """Mark a running job as completed."""
    try:
        return _store.complete_job(job_id, req.output_uri)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/jobs/{job_id}/fail", response_model=RenderJob)
async def fail_job_endpoint(job_id: str, req: JobFailRequest) -> RenderJob:
    """Report a job failure (re-queues if retries remain, else marks failed)."""
    try:
        return _store.fail_job(job_id, req.error)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/jobs/{job_id}/cancel", response_model=RenderJob)
async def cancel_job_endpoint(job_id: str) -> RenderJob:
    """Cancel a queued or running job."""
    try:
        return _store.cancel_job(job_id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
