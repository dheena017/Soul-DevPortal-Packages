"""Pydantic schemas for telemetry."""

from typing import Dict, List, Literal, Optional
from pydantic import BaseModel, Field

SpanStatus = Literal["ok", "error"]


class MetricSample(BaseModel):
    name: str
    value: float
    timestamp_ms: int = 0
    tags: Dict[str, str] = Field(default_factory=dict)


class SpanRecord(BaseModel):
    trace_id: str
    span_id: str
    parent_span_id: Optional[str] = None
    name: str
    start_ms: int
    end_ms: int
    status: SpanStatus = "ok"


class MetricSummary(BaseModel):
    name: str
    count: int
    min_val: float
    max_val: float
    mean_val: float
    p50_val: float
    p95_val: float


class TraceSummary(BaseModel):
    trace_id: str
    span_count: int
    total_duration_ms: int
    error_count: int
    root_spans: List[str] = Field(default_factory=list)


class TelemetryHealthStatus(BaseModel):
    package: str = "telemetry"
    domain: str = "13. Evaluation, Telemetry & Data"
    status: Literal["ok"] = "ok"
    otlp_compatible: bool = True
