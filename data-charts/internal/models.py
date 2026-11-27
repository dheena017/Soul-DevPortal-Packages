"""Pydantic schemas for data-charts (animated chart layout & statistical engine)."""

from typing import List, Literal, Optional
from pydantic import BaseModel, Field

ChartType = Literal["bar", "line", "area", "scatter", "pie"]


class DataPoint(BaseModel):
    label: str
    value: float
    x: Optional[float] = None


class ChartSeries(BaseModel):
    name: str
    points: List[DataPoint] = Field(..., min_length=1)


class ChartSpec(BaseModel):
    title: str
    chart_type: ChartType
    series: List[ChartSeries] = Field(..., min_length=1)
    max_ticks: int = Field(default=6, ge=2, le=20)


class AxisTick(BaseModel):
    value: float
    label: str
    normalized_pos: float


class SeriesStats(BaseModel):
    name: str
    count: int
    total: float
    min_val: float
    max_val: float
    mean: float
    median: float
    std_dev: float


class NormalizedPoint(BaseModel):
    label: str
    value: float
    norm_x: float
    norm_y: float
    share_pct: Optional[float] = None


class NormalizedSeries(BaseModel):
    name: str
    points: List[NormalizedPoint]


class ChartRenderPlan(BaseModel):
    title: str
    chart_type: ChartType
    y_min: float
    y_max: float
    y_ticks: List[AxisTick]
    series: List[NormalizedSeries]
    stats: List[SeriesStats]


class TicksRequest(BaseModel):
    min_val: float
    max_val: float
    max_ticks: int = Field(default=6, ge=2, le=20)
