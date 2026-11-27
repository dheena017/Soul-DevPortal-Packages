"""Core visual canvas layout, snapping, and overlap engine for ui-studio."""

from typing import List, Tuple
from .models import (
    AlignMode,
    BoundingBox,
    CanvasElement,
    OverlapReport,
    StudioHealthStatus,
)


def _snap_val(value: float, grid_size: float) -> float:
    if grid_size <= 0:
        raise ValueError("grid_size must be positive")
    return round(value / grid_size) * grid_size


def snap_elements_to_grid(
    elements: List[CanvasElement], grid_size: float = 8.0
) -> List[CanvasElement]:
    """Snap element positions and dimensions to the nearest grid increment."""
    snapped: List[CanvasElement] = []
    for el in elements:
        snapped.append(
            el.model_copy(
                update={
                    "x": _snap_val(el.x, grid_size),
                    "y": _snap_val(el.y, grid_size),
                    "width": max(grid_size, _snap_val(el.width, grid_size)),
                    "height": max(grid_size, _snap_val(el.height, grid_size)),
                }
            )
        )
    return snapped


def compute_bounding_box(elements: List[CanvasElement]) -> BoundingBox:
    """Compute the tight union bounding box across all canvas elements."""
    if not elements:
        return BoundingBox(x=0.0, y=0.0, width=0.0, height=0.0)
    min_x = min(e.x for e in elements)
    min_y = min(e.y for e in elements)
    max_x = max(e.x + e.width for e in elements)
    max_y = max(e.y + e.height for e in elements)
    return BoundingBox(x=min_x, y=min_y, width=max_x - min_x, height=max_y - min_y)


def detect_overlaps(elements: List[CanvasElement]) -> OverlapReport:
    """Find all pairs of elements whose bounding rectangles overlap."""
    pairs: List[Tuple[str, str]] = []
    for i in range(len(elements)):
        a = elements[i]
        for j in range(i + 1, len(elements)):
            b = elements[j]
            if (
                a.x < b.x + b.width
                and a.x + a.width > b.x
                and a.y < b.y + b.height
                and a.y + a.height > b.y
            ):
                pairs.append((a.id, b.id))
    return OverlapReport(overlapping_pairs=pairs, bounding_box=compute_bounding_box(elements))


def align_elements(elements: List[CanvasElement], mode: AlignMode = "left") -> List[CanvasElement]:
    """Align a selection of canvas elements relative to their collective bounds."""
    if not elements:
        return []
    bbox = compute_bounding_box(elements)
    aligned: List[CanvasElement] = []
    for el in elements:
        if mode == "left":
            aligned.append(el.model_copy(update={"x": bbox.x}))
        elif mode == "right":
            aligned.append(el.model_copy(update={"x": bbox.x + bbox.width - el.width}))
        elif mode == "center":
            center_x = bbox.x + bbox.width / 2.0
            aligned.append(el.model_copy(update={"x": center_x - el.width / 2.0}))
        else:  # top
            aligned.append(el.model_copy(update={"y": bbox.y}))
    return aligned


def get_health() -> StudioHealthStatus:
    """Return service health metadata for ui-studio."""
    return StudioHealthStatus()
