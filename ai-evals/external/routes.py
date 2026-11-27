"""FastAPI public router for @workspace/ai-evals."""

from typing import List
from fastapi import APIRouter, Query
from internal.engine import (
    EvalBenchmarkStore,
    check_regression,
    compare_models,
    evaluate_output,
    get_health,
)
from internal.models import (
    BenchmarkRecord,
    EvalCompareResponse,
    EvalRuleRequest,
    EvalRuleResult,
    EvalRunSample,
    EvalsHealthStatus,
    RegressionCheckRequest,
    RegressionCheckResult,
)

router = APIRouter(prefix="/api/ai-evals", tags=["ai-evals"])
_DEFAULT_STORE = EvalBenchmarkStore(":memory:")


@router.get("/health", response_model=EvalsHealthStatus)
async def health_check() -> EvalsHealthStatus:
    """Report ai-evals service status."""
    return get_health()


@router.post("/compare", response_model=EvalCompareResponse)
async def compare_endpoint(samples: List[EvalRunSample]) -> EvalCompareResponse:
    """Aggregate p50/p95 latency, cost, and rubric scores across model runs."""
    return compare_models(samples)


@router.post("/evaluate", response_model=EvalRuleResult)
async def evaluate_endpoint(req: EvalRuleRequest) -> EvalRuleResult:
    """Run deterministic assertions (JSON, keys, regex, substring) on an LLM output."""
    return evaluate_output(req)


@router.post("/regression", response_model=RegressionCheckResult)
async def regression_endpoint(req: RegressionCheckRequest) -> RegressionCheckResult:
    """Compare candidate report against baseline for CI pass-rate and latency gates."""
    return check_regression(req)


@router.post("/benchmarks", response_model=BenchmarkRecord)
async def save_benchmark_endpoint(suite_name: str, samples: List[EvalRunSample]) -> BenchmarkRecord:
    """Run model comparison and persist the benchmark result in SQLite WAL."""
    return _DEFAULT_STORE.save_benchmark(suite_name=suite_name, comparison=compare_models(samples))


@router.get("/benchmarks", response_model=List[BenchmarkRecord])
async def list_benchmarks_endpoint(limit: int = Query(default=25, ge=1, le=200)) -> List[BenchmarkRecord]:
    """List saved historical benchmark runs."""
    return _DEFAULT_STORE.list_benchmarks(limit=limit)
