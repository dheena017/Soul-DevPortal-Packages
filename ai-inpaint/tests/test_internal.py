"""Isolated internal unit tests for ai-inpaint."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import (
    build_temporal_chunks,
    plan_inpaint_job,
    polygon_area,
    recommend_inpaint_model,
    render_mask_svg,
    stroke_to_mask_region,
)
from internal.models import (
    InpaintJobRequest,
    InpaintModelRecommendationRequest,
    KonvaStrokeRequest,
    MaskBBox,
    MaskPoint,
    MaskRegion,
    MaskShape,
    MaskSvgRequest,
)


def test_polygon_area_and_chunks() -> None:
    rect = [MaskPoint(x=0, y=0), MaskPoint(x=100, y=0), MaskPoint(x=100, y=50), MaskPoint(x=0, y=50)]
    assert polygon_area(rect) == 5000.0
    chunks = build_temporal_chunks(total_frames=80, window=32, overlap=8)
    assert len(chunks) == 3
    assert chunks[0].start_frame == 0 and chunks[0].end_frame == 31
    assert chunks[-1].end_frame == 79


def test_konva_stroke_svg_and_recommend() -> None:
    region = stroke_to_mask_region(
        KonvaStrokeRequest(
            region_id="brush-1",
            flat_points=[10, 10, 110, 10, 110, 60, 10, 60],
            stroke_width=16,
            frame_width=1280,
            frame_height=720,
            as_bbox=True,
        )
    )
    assert region.shape == MaskShape.BBOX
    assert region.bbox is not None
    assert region.bbox.width > 100

    svg_res = render_mask_svg(MaskSvgRequest(frame_width=1280, frame_height=720, regions=[region]))
    assert "<svg" in svg_res.svg and "<rect" in svg_res.svg

    rec_local = recommend_inpaint_model(
        InpaintModelRecommendationRequest(available_vram_gb=12.0, role="video-inpainting")
    )
    assert rec_local.recommended.id == "propainter"

    rec_low_vram = recommend_inpaint_model(
        InpaintModelRecommendationRequest(available_vram_gb=4.0, role="video-inpainting")
    )
    assert rec_low_vram.recommended.target.value == "cloud"


def test_plan_inpaint_job() -> None:
    req = InpaintJobRequest(
        model_id="propainter",
        frame_width=1280,
        frame_height=720,
        total_frames=60,
        regions=[
            MaskRegion(id="logo", shape=MaskShape.BBOX, bbox=MaskBBox(x=10, y=10, width=100, height=50))
        ],
    )
    plan = plan_inpaint_job(req)
    assert plan.valid is True
    assert plan.total_masked_area_px == 5000.0
    assert plan.ffmpeg_delogo_fallback == "delogo=x=10:y=10:w=100:h=50"


if __name__ == "__main__":
    test_polygon_area_and_chunks()
    test_konva_stroke_svg_and_recommend()
    test_plan_inpaint_job()
    print("OK internal: ai-inpaint")
