"""Core internal engine for vector-draw."""

from html import escape
import xml.etree.ElementTree as ET
from typing import List, Tuple
from .models import (
    CirclePrimitive,
    PathPrimitive,
    RectPrimitive,
    SVGDocumentSpec,
    SanitizeSVGResult,
)

_DISALLOWED_TAGS = {"script", "foreignobject", "iframe", "object", "embed"}


def build_cubic_bezier_path(points: List[Tuple[float, float]], closed: bool = False) -> str:
    """Convert a polyline of (x, y) points into a smooth Catmull-Rom cubic Bezier SVG path."""
    if len(points) < 2:
        raise ValueError("At least 2 points are required to build a path")

    pts = list(points)
    cmds: List[str] = [f"M {pts[0][0]:.2f} {pts[0][1]:.2f}"]
    n = len(pts)

    for i in range(n - 1 if not closed else n):
        p0 = pts[(i - 1) % n] if closed else pts[max(0, i - 1)]
        p1 = pts[i]
        p2 = pts[(i + 1) % n]
        p3 = pts[(i + 2) % n] if closed else pts[min(n - 1, i + 2)]

        c1x = p1[0] + (p2[0] - p0[0]) / 6.0
        c1y = p1[1] + (p2[1] - p0[1]) / 6.0
        c2x = p2[0] - (p3[0] - p1[0]) / 6.0
        c2y = p2[1] - (p3[1] - p1[1]) / 6.0
        cmds.append(f"C {c1x:.2f} {c1y:.2f}, {c2x:.2f} {c2y:.2f}, {p2[0]:.2f} {p2[1]:.2f}")

    if closed:
        cmds.append("Z")
    return " ".join(cmds)


def build_svg_document(doc: SVGDocumentSpec) -> str:
    """Serialize an SVGDocumentSpec into a clean SVG XML string."""
    vb = doc.view_box
    lines: List[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb.min_x} {vb.min_y} {vb.width} {vb.height}">'
    ]
    for prim in doc.primitives:
        if isinstance(prim, RectPrimitive):
            lines.append(
                f'  <rect x="{prim.x}" y="{prim.y}" width="{prim.width}" height="{prim.height}" '
                f'rx="{prim.rx}" fill="{escape(prim.fill, quote=True)}" '
                f'stroke="{escape(prim.stroke, quote=True)}" stroke-width="{prim.stroke_width}"/>'
            )
        elif isinstance(prim, CirclePrimitive):
            lines.append(
                f'  <circle cx="{prim.cx}" cy="{prim.cy}" r="{prim.r}" '
                f'fill="{escape(prim.fill, quote=True)}" '
                f'stroke="{escape(prim.stroke, quote=True)}" stroke-width="{prim.stroke_width}"/>'
            )
        elif isinstance(prim, PathPrimitive):
            lines.append(
                f'  <path d="{escape(prim.d, quote=True)}" '
                f'fill="{escape(prim.fill, quote=True)}" '
                f'stroke="{escape(prim.stroke, quote=True)}" stroke-width="{prim.stroke_width}"/>'
            )
    lines.append("</svg>")
    return "\n".join(lines)


def _local_name(tag: str) -> str:
    return tag.rsplit("}", 1)[-1].lower()


def sanitize_svg(svg_content: str) -> SanitizeSVGResult:
    """Strip unsafe elements (<script>, <foreignObject>) and on*/javascript: attributes from SVG."""
    try:
        root = ET.fromstring(svg_content.strip())
    except ET.ParseError as exc:
        raise ValueError(f"Invalid SVG XML: {exc}") from exc

    if _local_name(root.tag) != "svg":
        raise ValueError("Root element must be <svg>")

    removed_elements = 0
    removed_attributes = 0

    def _clean(el: ET.Element) -> None:
        nonlocal removed_elements, removed_attributes
        for attr in list(el.attrib.keys()):
            attr_local = _local_name(attr)
            val = el.attrib[attr].strip().lower()
            if attr_local.startswith("on") or (attr_local in ("href", "xlink:href") and val.startswith("javascript:")):
                del el.attrib[attr]
                removed_attributes += 1

        for child in list(el):
            if _local_name(child.tag) in _DISALLOWED_TAGS:
                el.remove(child)
                removed_elements += 1
            else:
                _clean(child)

    _clean(root)
    ET.register_namespace("", "http://www.w3.org/2000/svg")
    return SanitizeSVGResult(
        sanitized_svg=ET.tostring(root, encoding="unicode"),
        removed_elements=removed_elements,
        removed_attributes=removed_attributes,
    )
