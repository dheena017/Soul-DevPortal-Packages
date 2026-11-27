"""Pydantic schemas for ai-evals."""

from typing import Dict, List, Literal, Optional
from pydantic import BaseModel, Field


class EvalRunSample(BaseModel):
    sample_id: str
    model_id: str
    latency_ms: float
    input_tokens: int = 0
    output_tokens: int = 0
    cost_usd: float = 0.0
    rubric_scores: Dict[str, float] = Field(default_factory=dict)
    passed: bool = True


class EvalAggregateReport(BaseModel):
    model_id: str
    sample_count: int
    pass_rate: float
    latency_p50_ms: float
    latency_p95_ms: float
    total_tokens: int
    total_cost_usd: float
    mean_rubric_scores: Dict[str, float] = Field(default_factory=dict)


class EvalCompareResponse(BaseModel):
    reports: List[EvalAggregateReport]
    winner_model_id: Optional[str] = None


class EvalsHealthStatus(BaseModel):
    package: str = "ai-evals"
    domain: str = "13. Evaluation, Telemetry & Data"
    status: Literal["ok"] = "ok"


class EvalRuleRequest(BaseModel):
    output_text: str
    expected_substring: Optional[str] = None
    require_valid_json: bool = False
    required_json_keys: List[str] = Field(default_factory=list)
    regex_pattern: Optional[str] = None
    min_chars: int = 0


class EvalRuleResult(BaseModel):
    passed: bool
    score: float
    checks: Dict[str, bool]
    errors: List[str] = Field(default_factory=list)


class RegressionCheckRequest(BaseModel):
    baseline: EvalAggregateReport
    candidate: EvalAggregateReport
    max_pass_rate_drop: float = 0.02
    max_p95_latency_increase_pct: float = 0.25


class RegressionCheckResult(BaseModel):
    passed: bool
    pass_rate_delta: float
    p95_latency_delta_pct: float
    reasons: List[str] = Field(default_factory=list)


class BenchmarkRecord(BaseModel):
    benchmark_id: str
    suite_name: str
    winner_model_id: Optional[str] = None
    reports: List[EvalAggregateReport]
    created_at: str
