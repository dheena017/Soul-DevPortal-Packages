"""Isolated internal unit tests for mockups-tryon."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import compute_mockup_placement, list_mockup_surfaces, plan_virtual_tryon
from internal.models import FitMode, MockupPlacementRequest, TryOnRequest


def test_tryon_and_placement() -> None:
    assert len(list_mockup_surfaces()) == 4
    tryon = plan_virtual_tryon(
        TryOnRequest(model_image_w=768, model_image_h=1024, garment_image_w=768, garment_image_h=1024)
    )
    assert tryon.valid is True
    assert tryon.aspect_mismatch_ratio == 1.0

    placed = compute_mockup_placement(
        MockupPlacementRequest(surface_id="tshirt-front", artwork_width=2400, artwork_height=2400, fit_mode=FitMode.CONTAIN)
    )
    assert placed.dpi_ok is True
    assert placed.placed_width == 1000
    assert placed.placed_height == 1000


if __name__ == "__main__":
    test_tryon_and_placement()
    print("OK internal: mockups-tryon")
