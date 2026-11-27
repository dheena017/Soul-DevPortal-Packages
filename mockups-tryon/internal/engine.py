"""Core internal engine for mockups-tryon: IDM-VTON try-on planner and print-surface artwork placement."""

from typing import Dict, List
from .models import (
    FitMode,
    MockupPlacementRequest,
    MockupPlacementResult,
    MockupSurface,
    TryOnPlan,
    TryOnRequest,
)

_MOCKUP_SURFACES: Dict[str, MockupSurface] = {
    "tshirt-front": MockupSurface(
        id="tshirt-front",
        name="Unisex T-Shirt Front",
        canvas_width=2400,
        canvas_height=3000,
        print_x=700,
        print_y=750,
        print_width=1000,
        print_height=1300,
        physical_width_in=12.0,
        min_recommended_dpi=150,
    ),
    "hoodie-chest": MockupSurface(
        id="hoodie-chest",
        name="Pullover Hoodie Chest",
        canvas_width=2400,
        canvas_height=3000,
        print_x=750,
        print_y=850,
        print_width=900,
        print_height=1000,
        physical_width_in=11.0,
        min_recommended_dpi=150,
    ),
    "mug-wrap": MockupSurface(
        id="mug-wrap",
        name="Ceramic Mug 11oz Wrap",
        canvas_width=2700,
        canvas_height=1150,
        print_x=150,
        print_y=100,
        print_width=2400,
        print_height=950,
        physical_width_in=8.5,
        min_recommended_dpi=200,
    ),
    "tote-bag": MockupSurface(
        id="tote-bag",
        name="Canvas Tote Bag",
        canvas_width=2000,
        canvas_height=2400,
        print_x=500,
        print_y=700,
        print_width=1000,
        print_height=1000,
        physical_width_in=10.0,
        min_recommended_dpi=150,
    ),
}


def list_mockup_surfaces() -> List[MockupSurface]:
    """List supported e-commerce product mockup surfaces."""
    return list(_MOCKUP_SURFACES.values())


def plan_virtual_tryon(req: TryOnRequest) -> TryOnPlan:
    """Validate IDM-VTON virtual try-on inputs and compute target 3:4 inference dimensions."""
    warnings: List[str] = []
    target_w, target_h = 768, 1024

    model_ar = req.model_image_w / req.model_image_h
    target_ar = target_w / target_h
    mismatch = round(max(model_ar / target_ar, target_ar / model_ar), 3)

    if req.model_image_w < 512 or req.model_image_h < 512:
        warnings.append("Model image is below 512px; virtual try-on details may soften.")
    if req.garment_image_w < 384 or req.garment_image_h < 384:
        warnings.append("Garment image is low-resolution (< 384px); texture transfer quality may drop.")
    if mismatch > 1.35:
        warnings.append(f"Model aspect ratio mismatch ({mismatch}x vs 3:4); center-crop padding recommended.")

    return TryOnPlan(
        valid=True,
        engine="IDM-VTON",
        target_width=target_w,
        target_height=target_h,
        aspect_mismatch_ratio=mismatch,
        estimated_vram_gb=14.5,
        warnings=warnings,
    )


def compute_mockup_placement(req: MockupPlacementRequest) -> MockupPlacementResult:
    """Place artwork inside a product mockup's printable area and verify print DPI."""
    key = req.surface_id.strip().lower()
    if key not in _MOCKUP_SURFACES:
        raise ValueError(f"Unknown mockup surface '{req.surface_id}'.")
    surf = _MOCKUP_SURFACES[key]

    sx = surf.print_width / req.artwork_width
    sy = surf.print_height / req.artwork_height
    scale = min(sx, sy) if req.fit_mode == FitMode.CONTAIN else max(sx, sy)

    placed_w = max(1, int(round(req.artwork_width * scale)))
    placed_h = max(1, int(round(req.artwork_height * scale)))
    placed_x = surf.print_x + (surf.print_width - placed_w) // 2
    placed_y = surf.print_y + (surf.print_height - placed_h) // 2

    # Effective DPI based on original artwork pixels spanning physical print width
    width_fraction = placed_w / surf.print_width
    physical_span_in = max(0.1, surf.physical_width_in * width_fraction)
    effective_dpi = round(req.artwork_width / physical_span_in, 1)
    dpi_ok = effective_dpi >= surf.min_recommended_dpi

    warnings: List[str] = []
    if not dpi_ok:
        warnings.append(
            f"Effective print DPI ({effective_dpi}) is below recommended {surf.min_recommended_dpi} DPI."
        )
    if req.fit_mode == FitMode.COVER and (placed_w > surf.print_width or placed_h > surf.print_height):
        warnings.append("Cover fit mode will clip artwork edges outside the printable area.")

    return MockupPlacementResult(
        surface_id=surf.id,
        placed_x=placed_x,
        placed_y=placed_y,
        placed_width=placed_w,
        placed_height=placed_h,
        scale=round(scale, 4),
        effective_dpi=effective_dpi,
        dpi_ok=dpi_ok,
        warnings=warnings,
    )
