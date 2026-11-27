"""FastAPI public router for @workspace/batch-render."""

from typing import List
from fastapi import APIRouter, HTTPException, Query

from internal.engine import (
    get_default_batch_store,
    get_health,
    list_render_presets,
    parse_csv_to_batch_request,
    plan_batch_render,
    register_render_preset,
)
from internal.models import (
    BatchJobRecord,
    BatchRenderHealthStatus,
    BatchRenderJobRequest,
    BatchRenderPlan,
    CsvBatchRequest,
    RenderPreset,
    TaskStatusUpdateRequest,
)

router = APIRouter(prefix="/api/batch-render", tags=["batch-render"])


@router.get("/health", response_model=BatchRenderHealthStatus)
async def health_check() -> BatchRenderHealthStatus:
    """Report batch-render service status."""
    return get_health()


@router.get("/presets", response_model=List[RenderPreset])
async def get_presets() -> List[RenderPreset]:
    """List configured render output presets."""
    return list_render_presets()


@router.post("/presets", response_model=RenderPreset)
async def add_preset(preset: RenderPreset) -> RenderPreset:
    """Register or update a custom render output preset."""
    try:
        return register_render_preset(preset)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/parse-csv", response_model=BatchRenderJobRequest)
async def parse_csv(req: CsvBatchRequest) -> BatchRenderJobRequest:
    """Parse CSV rows into a BatchRenderJobRequest."""
    try:
        return parse_csv_to_batch_request(req)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/plan", response_model=BatchRenderPlan)
async def create_batch_plan(req: BatchRenderJobRequest) -> BatchRenderPlan:
    """Expand items x presets into deduplicated FFmpeg/Remotion render tasks."""
    try:
        return plan_batch_render(req)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@router.post("/jobs", response_model=BatchJobRecord)
async def enqueue_job(req: BatchRenderJobRequest) -> BatchJobRecord:
    """Plan and enqueue a batch render job in SQLite WAL."""
    try:
        return get_default_batch_store().enqueue_job(req)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@router.post("/jobs/from-csv", response_model=BatchJobRecord)
async def enqueue_job_from_csv(req: CsvBatchRequest) -> BatchJobRecord:
    """Parse CSV text and enqueue a batch render job in SQLite WAL."""
    try:
        job_req = parse_csv_to_batch_request(req)
        return get_default_batch_store().enqueue_job(job_req)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.get("/jobs", response_model=List[BatchJobRecord])
async def list_jobs(limit: int = Query(50, ge=1, le=200)) -> List[BatchJobRecord]:
    """List queued and completed batch render jobs."""
    return get_default_batch_store().list_jobs(limit=limit)


@router.get("/jobs/{job_id}", response_model=BatchJobRecord)
async def get_job(job_id: str) -> BatchJobRecord:
    """Get a batch render job and all its tasks."""
    try:
        return get_default_batch_store().get_job(job_id)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.patch("/jobs/{job_id}/tasks/{task_id}", response_model=BatchJobRecord)
async def update_task(job_id: str, task_id: str, body: TaskStatusUpdateRequest) -> BatchJobRecord:
    """Update a single render task's status and recompute job progress."""
    try:
        return get_default_batch_store().update_task_status(job_id, task_id, body)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.post("/jobs/{job_id}/cancel", response_model=BatchJobRecord)
async def cancel_job(job_id: str) -> BatchJobRecord:
    """Cancel all pending tasks in a batch render job."""
    try:
        return get_default_batch_store().cancel_job(job_id)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.post("/jobs/{job_id}/retry", response_model=BatchJobRecord)
async def retry_job(job_id: str) -> BatchJobRecord:
    """Re-queue failed tasks in a batch render job back to pending."""
    try:
        return get_default_batch_store().retry_failed_tasks(job_id)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
