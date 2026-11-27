"""Isolated internal unit tests for auto-reframe."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import compute_crop_dimensions, compute_reframe_plan
from internal.models import ReframeRequest, SubjectBBox, TargetAspectRatio


def test_aspect_crop_dimensions() -> None:
    w, h = compute_crop_dimensions(1920, 1080, TargetAspectRatio.VERTICAL_9_16)
    assert h == 1080
    assert w == 608
    w_sq, h_sq = compute_crop_dimensions(1920, 1080, TargetAspectRatio.SQUARE_1_1)
    assert w_sq == 1080 and h_sq == 1080


def test_subject_tracking_crop() -> None:
    req = ReframeRequest(
        source_width=1920,
        source_height=1080,
        target_aspect=TargetAspectRatio.VERTICAL_9_16,
        subjects=[
            SubjectBBox(frame_index=0, x=1400, y=200, width=200, height=500, confidence=0.95),
            SubjectBBox(frame_index=1, x=1420, y=200, width=200, height=500, confidence=0.95),
        ],
    )
    plan = compute_reframe_plan(req)
    assert plan.crop_w == 608 and plan.crop_h == 1080
    assert plan.average_crop_x > 1000
    assert plan.ffmpeg_crop_filter.startswith("crop=608:1080:")


if __name__ == "__main__":
    test_aspect_crop_dimensions()
    test_subject_tracking_crop()
    print("OK internal: auto-reframe")
