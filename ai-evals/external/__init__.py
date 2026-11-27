"""Public facade for workspace-ai-evals."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    EvalBenchmarkStore,
    aggregate_model_runs,
    check_regression,
    compare_models,
    evaluate_output,
    get_health,
    percentile,
)
from internal.models import (  # noqa: E402
    BenchmarkRecord,
    EvalAggregateReport,
    EvalCompareResponse,
    EvalRuleRequest,
    EvalRuleResult,
    EvalRunSample,
    EvalsHealthStatus,
    RegressionCheckRequest,
    RegressionCheckResult,
)
from external.routes import router  # noqa: E402

__all__ = [
    "BenchmarkRecord",
    "EvalAggregateReport",
    "EvalBenchmarkStore",
    "EvalCompareResponse",
    "EvalRuleRequest",
    "EvalRuleResult",
    "EvalRunSample",
    "EvalsHealthStatus",
    "RegressionCheckRequest",
    "RegressionCheckResult",
    "aggregate_model_runs",
    "check_regression",
    "compare_models",
    "evaluate_output",
    "get_health",
    "percentile",
    "router",
]
