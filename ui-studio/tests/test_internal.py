"""Isolated internal unit tests for ui-studio."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import align_elements, detect_overlaps, snap_elements_to_grid
from internal.models import CanvasElement


def test_snap_and_overlaps() -> None:
    elements = [
        CanvasElement(id="a", x=11, y=14, width=99, height=42),
        CanvasElement(id="b", x=50, y=20, width=80, height=40),
    ]
    snapped = snap_elements_to_grid(elements, grid_size=8.0)
    assert snapped[0].x == 8.0
    assert snapped[0].y == 16.0
    assert snapped[0].width == 96.0

    report = detect_overlaps(snapped)
    assert ("a", "b") in report.overlapping_pairs
    assert report.bounding_box.x == 8.0


def test_align_center() -> None:
    elements = [
        CanvasElement(id="a", x=0, y=0, width=100, height=20),
        CanvasElement(id="b", x=10, y=30, width=40, height=20),
    ]
    aligned = align_elements(elements, mode="center")
    assert aligned[1].x == 30.0


if __name__ == "__main__":
    test_snap_and_overlaps()
    test_align_center()
    print("OK internal: ui-studio")
