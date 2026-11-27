"""Isolated internal unit tests for image-upscaler."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import plan_tiled_upscale
from internal.models import UpscaleRequest


def test_plan_tiled_upscale() -> None:
    plan = plan_tiled_upscale(
        UpscaleRequest(source_width=1000, source_height=800, scale=4, model="realesrgan-x4plus", tile_size=512, face_restore=True)
    )
    assert plan.output_width == 4000
    assert plan.output_height == 3200
    assert plan.tiles_x == 2
    assert plan.tiles_y == 2
    assert plan.total_tiles == 4
    assert "gfpgan_face_restore()" in plan.pipeline_steps


if __name__ == "__main__":
    test_plan_tiled_upscale()
    print("OK internal: image-upscaler")
