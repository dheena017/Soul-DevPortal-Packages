"""Isolated internal unit tests for vector-draw."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import build_cubic_bezier_path, build_svg_document, sanitize_svg
from internal.models import CirclePrimitive, PathPrimitive, RectPrimitive, SVGDocumentSpec, ViewBox


def test_svg_builder_and_bezier() -> None:
    d = build_cubic_bezier_path([(0.0, 0.0), (50.0, 100.0), (100.0, 0.0)], closed=False)
    assert d.startswith("M 0.00 0.00 C ")

    svg = build_svg_document(
        SVGDocumentSpec(
            view_box=ViewBox(width=200, height=200),
            primitives=[
                RectPrimitive(x=10, y=10, width=80, height=80, rx=8, fill="#2563eb"),
                CirclePrimitive(cx=150, cy=50, r=30, fill="#10b981"),
                PathPrimitive(d=d, stroke="#ef4444"),
            ],
        )
    )
    assert 'viewBox="0.0 0.0 200.0 200.0"' in svg
    assert "<circle " in svg


def test_sanitize_svg() -> None:
    dirty = '<svg xmlns="http://www.w3.org/2000/svg" onload="alert(1)"><script>evil()</script><rect width="10" height="10" onclick="x()"/></svg>'
    res = sanitize_svg(dirty)
    assert res.removed_elements == 1
    assert res.removed_attributes == 2
    assert "<script" not in res.sanitized_svg
    assert "onclick" not in res.sanitized_svg


if __name__ == "__main__":
    test_svg_builder_and_bezier()
    test_sanitize_svg()
    print("OK internal: vector-draw")
