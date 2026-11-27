"""Isolated internal unit tests for media-proxy."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import build_ffmpeg_args, compute_scaled_dimensions, plan_proxy_transcode
from internal.models import SourceMediaSpec


def test_scaled_dimensions() -> None:
    w, h = compute_scaled_dimensions(3840, 2160, 720)
    assert (w, h) == (1280, 720)
    # Never upscale
    w2, h2 = compute_scaled_dimensions(640, 360, 1080)
    assert (w2, h2) == (640, 360)


def test_plan_and_ffmpeg_args() -> None:
    src = SourceMediaSpec(width=3840, height=2160, duration_sec=60.0, has_audio=True)
    plan = plan_proxy_transcode(src, "edit_720p")
    assert plan.target_width == 1280
    assert plan.estimated_size_mb > 0.0

    cmd = build_ffmpeg_args(src, "edit_720p", "in.mov", "out.mp4")
    assert "scale=1280:720" in cmd.args
    assert cmd.args[-1] == "out.mp4"


if __name__ == "__main__":
    test_scaled_dimensions()
    test_plan_and_ffmpeg_args()
    print("OK internal: media-proxy")
