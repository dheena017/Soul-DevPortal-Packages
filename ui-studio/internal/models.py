"""Pydantic schemas for ui-studio."""

from typing import Dict, List, Literal, Tuple
from pydantic import BaseModel, Field

ElementKind = Literal["frame", "text", "rect", "button", "image"]
AlignMode = Literal["left", "center", "right", "top"]


class CanvasElement(BaseModel):
    id: str
    kind: ElementKind = "rect"
    x: float
    y: float
    width: float
    height: float
    z_index: int = 0
    styles: Dict[str, str] = Field(default_factory=dict)


class SnapRequest(BaseModel):
    elements: List[CanvasElement]
    grid_size: float = 8.0


class BoundingBox(BaseModel):
    x: float
    y: float
    width: float
    height: float


class OverlapReport(BaseModel):
    overlapping_pairs: List[Tuple[str, str]]
    bounding_box: BoundingBox


class AlignRequest(BaseModel):
    elements: List[CanvasElement]
    mode: AlignMode = "left"


class StudioHealthStatus(BaseModel):
    package: str = "ui-studio"
    domain: str = "10. Design Systems & UI"
    status: Literal["ok"] = "ok"
