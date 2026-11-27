"""FastAPI public router for @workspace/stock-media."""

from typing import List
from fastapi import APIRouter, HTTPException
from internal.engine import build_attribution_bundle, get_stock_asset, search_stock_media
from internal.models import (
    AttributionBundle,
    StockAsset,
    StockSearchRequest,
    StockSearchResponse,
)

router = APIRouter(prefix="/api/stock-media", tags=["stock-media"])


@router.post("/search", response_model=StockSearchResponse)
async def search_assets(req: StockSearchRequest) -> StockSearchResponse:
    """Search stock media catalog with multi-facet filters."""
    return search_stock_media(req)


@router.get("/assets/{asset_id}", response_model=StockAsset)
async def get_asset(asset_id: str) -> StockAsset:
    """Fetch metadata for a single stock asset."""
    try:
        return get_stock_asset(asset_id)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.post("/attribution", response_model=AttributionBundle)
async def create_attribution(asset_ids: List[str]) -> AttributionBundle:
    """Generate Markdown and HTML attribution credits for selected assets."""
    try:
        return build_attribution_bundle(asset_ids)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
