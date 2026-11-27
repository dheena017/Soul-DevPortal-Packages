"""Isolated internal unit tests for vfx-engine."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import build_chromakey_spec, smooth_track_points, validate_mask_polygon
from internal.models import ChromakeyConfig, MaskPolygon, RGBColor, TrackPoint


def test_chromakey_and_mask() -> None:
    res = build_chromakey_spec(ChromakeyConfig(key_color=RGBColor(r=0, g=255, b=0), similarity=0.2))
    assert res.hex_color == "0x00FF00"
    assert "chromakey=0x00FF00:0.200" in res.ffmpeg_filter
    assert "despill=type=green" in res.ffmpeg_filter

    poly = validate_mask_polygon(MaskPolygon(points=[(0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (0.0, 1.0)]))
    assert poly.valid
    assert poly.area_normalized == 1.0


def test_smooth_track() -> None:
    pts = [
        TrackPoint(frame=0, x=0.0, y=0.0),
        TrackPoint(frame=1, x=2.0, y=-2.0),
        TrackPoint(frame=2, x=0.0, y=0.0),
        TrackPoint(frame=3, x=2.0, y=-2.0),
        TrackPoint(frame=4, x=0.0, y=0.0),
    ]
    plan = smooth_track_points(pts, window=3)
    assert plan.smoothed_jitter < plan.raw_jitter
    assert plan.point_count == 5


if __name__ == "__main__":
    test_chromakey_and_mask()
    test_smooth_track()
    print("OK internal: vfx-engine")
