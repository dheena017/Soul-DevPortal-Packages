"""FastAPI public router for @workspace/dam-search."""

from typing import List
from fastapi import APIRouter, HTTPException

from internal.engine import DEFAULT_INDEX
from internal.models import (
    HybridSearchRequest,
    MediaAssetRecord,
    SQLiteIndexStats,
    ScoredAssetResult,
)

router = APIRouter(prefix="/api/dam-search", tags=["dam-search"])


@router.get("/stats", response_model=SQLiteIndexStats)
async def get_stats() -> SQLiteIndexStats:
    """Return SQLite WAL index statistics."""
    return DEFAULT_INDEX.stats()


@router.post("/assets", response_model=SQLiteIndexStats)
async def upsert_asset(asset: MediaAssetRecord) -> SQLiteIndexStats:
    """Upsert a media asset and its embedding into the SQLite index."""
    DEFAULT_INDEX.upsert_asset(asset)
    return DEFAULT_INDEX.stats()


@router.post("/search", response_model=List[ScoredAssetResult])
async def search_assets(req: HybridSearchRequest) -> List[ScoredAssetResult]:
    """Run hybrid tag-filtered + cosine-similarity search."""
    try:
        return DEFAULT_INDEX.search_hybrid(req)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
