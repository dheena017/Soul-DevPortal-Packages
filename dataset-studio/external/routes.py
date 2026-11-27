"""FastAPI public router for @workspace/dataset-studio."""

from typing import List
from fastapi import APIRouter, HTTPException
from internal.engine import compute_dataset_stats, curate_and_split_dataset, get_health
from internal.models import (
    DatasetHealthStatus,
    DatasetRecord,
    DatasetStats,
    SplitRequest,
    SplitResult,
)

router = APIRouter(prefix="/api/dataset-studio", tags=["dataset-studio"])


@router.get("/health", response_model=DatasetHealthStatus)
async def health_check() -> DatasetHealthStatus:
    """Report dataset-studio service status."""
    return get_health()


@router.post("/stats", response_model=DatasetStats)
async def stats_endpoint(records: List[DatasetRecord]) -> DatasetStats:
    """Profile dataset records for duplicates, empty text, and label distribution."""
    return compute_dataset_stats(records)


@router.post("/split", response_model=SplitResult)
async def split_endpoint(req: SplitRequest) -> SplitResult:
    """Deduplicate and deterministically split dataset into train/val/test."""
    try:
        return curate_and_split_dataset(req.records, req.config)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
