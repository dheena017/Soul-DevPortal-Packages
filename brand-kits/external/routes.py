"""FastAPI public router for @workspace/brand-kits."""

from typing import List
from fastapi import APIRouter, HTTPException
from internal.engine import generate_tailwind_theme, get_default_store
from internal.models import (
    BrandKit,
    BrandKitCreate,
    BrandKitUpdate,
    TailwindThemeResponse,
)

router = APIRouter(prefix="/api/brand-kits", tags=["brand-kits"])


@router.post("", response_model=BrandKit, status_code=201)
async def create_brand_kit(payload: BrandKitCreate) -> BrandKit:
    """Create a new brand kit."""
    try:
        return get_default_store().create(payload)
    except ValueError as exc:
        raise HTTPException(status_code=409, detail=str(exc)) from exc


@router.get("", response_model=List[BrandKit])
async def list_brand_kits() -> List[BrandKit]:
    """List all brand kits."""
    return get_default_store().list_all()


@router.get("/{kit_id}", response_model=BrandKit)
async def get_brand_kit(kit_id: str) -> BrandKit:
    """Fetch a brand kit by ID or slug."""
    kit = get_default_store().get(kit_id)
    if kit is None:
        raise HTTPException(status_code=404, detail="Brand kit not found")
    return kit


@router.patch("/{kit_id}", response_model=BrandKit)
async def update_brand_kit(kit_id: str, patch: BrandKitUpdate) -> BrandKit:
    """Update an existing brand kit."""
    kit = get_default_store().update(kit_id, patch)
    if kit is None:
        raise HTTPException(status_code=404, detail="Brand kit not found")
    return kit


@router.delete("/{kit_id}")
async def delete_brand_kit(kit_id: str) -> dict:
    """Delete a brand kit."""
    if not get_default_store().delete(kit_id):
        raise HTTPException(status_code=404, detail="Brand kit not found")
    return {"deleted": True, "id": kit_id}


@router.get("/{kit_id}/tailwind-theme", response_model=TailwindThemeResponse)
async def get_tailwind_theme(kit_id: str) -> TailwindThemeResponse:
    """Generate a Tailwind v4 @theme CSS block for a brand kit."""
    kit = get_default_store().get(kit_id)
    if kit is None:
        raise HTTPException(status_code=404, detail="Brand kit not found")
    return generate_tailwind_theme(kit)
