"""Pydantic schemas for vector-draw."""

from typing import List, Literal, Tuple, Union
from pydantic import BaseModel, Field


class ViewBox(BaseModel):
    min_x: float = 0.0
    min_y: float = 0.0
    width: float = Field(default=512.0, gt=0.0)
    height: float = Field(default=512.0, gt=0.0)


class RectPrimitive(BaseModel):
    kind: Literal["rect"] = "rect"
    x: float = 0.0
    y: float = 0.0
    width: float = Field(..., gt=0.0)
    height: float = Field(..., gt=0.0)
    rx: float = Field(default=0.0, ge=0.0)
    fill: str = "none"
    stroke: str = "#000000"
    stroke_width: float = Field(default=1.0, ge=0.0)


class CirclePrimitive(BaseModel):
    kind: Literal["circle"] = "circle"
    cx: float
    cy: float
    r: float = Field(..., gt=0.0)
    fill: str = "none"
    stroke: str = "#000000"
    stroke_width: float = Field(default=1.0, ge=0.0)


class PathPrimitive(BaseModel):
    kind: Literal["path"] = "path"
    d: str = Field(..., min_length=1)
    fill: str = "none"
    stroke: str = "#000000"
    stroke_width: float = Field(default=1.0, ge=0.0)


VectorPrimitive = Union[RectPrimitive, CirclePrimitive, PathPrimitive]


class SVGDocumentSpec(BaseModel):
    view_box: ViewBox = Field(default_factory=ViewBox)
    primitives: List[VectorPrimitive] = Field(default_factory=list)


class BezierPathRequest(BaseModel):
    points: List[Tuple[float, float]] = Field(..., min_length=2)
    closed: bool = False


class SanitizeSVGRequest(BaseModel):
    svg_content: str = Field(..., min_length=1)


class SanitizeSVGResult(BaseModel):
    sanitized_svg: str
    removed_elements: int
    removed_attributes: int
