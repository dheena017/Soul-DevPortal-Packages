"""Isolated internal unit tests for image-editor."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import plan_image_transforms
from internal.models import CropRect, FilterAdjustments, ResizeSpec, RotateFlipSpec, TransformPipeline


def test_valid_transform_pipeline() -> None:
    plan = plan_image_transforms(
        TransformPipeline(
            source_width=2000,
            source_height=1000,
            crop=CropRect(x=100, y=0, width=1000, height=1000),
            resize=ResizeSpec(width=500, height=500, mode="fit"),
            rotate_flip=RotateFlipSpec(angle_deg=90, flip_h=True),
            filters=FilterAdjustments(contrast=1.2, blur_sigma=1.5),
        )
    )
    assert plan.valid, plan.errors
    assert plan.output_width == 500
    assert plan.output_height == 500
    assert "crop=1000:1000:100:0" in plan.ffmpeg_vf
    assert "transpose=1" in plan.ffmpeg_vf


def test_out_of_bounds_crop() -> None:
    plan = plan_image_transforms(
        TransformPipeline(source_width=800, source_height=600, crop=CropRect(x=500, y=0, width=400, height=400))
    )
    assert not plan.valid
    assert len(plan.errors) == 1


if __name__ == "__main__":
    test_valid_transform_pipeline()
    test_out_of_bounds_crop()
    print("OK internal: image-editor")
