# @workspace/ai-evals — AI Evals & Benchmarks

> **Domain**: 13. Testing, Evals & Telemetry · **Layer**: Layer 2 · **Python**: `workspace-ai-evals`

Automated LLM evaluation, model latency/cost benchmarking, deterministic output assertions, CI regression gates, and SQLite WAL benchmark history.

## What Is `@workspace/ai-evals` Used For?
- **Model Benchmarking (`compare_models`, `aggregate_model_runs`)**: Compare `gemini-2.5-flash`, `gpt-4o`, `claude-3-7-sonnet`, or local models on p50/p95 latency, pass rate, token cost, and rubric scores.
- **Deterministic Output Assertions (`evaluate_output`)**: Verify JSON validity, required keys, regex patterns, substrings, and minimum length on LLM outputs without needing an LLM judge.
- **CI/CD Regression Gates (`check_regression`)**: Block prompt or model changes if pass rate drops or p95 latency spikes beyond configured thresholds.
- **Historical Benchmark Store (`EvalBenchmarkStore`)**: Persist benchmark suites in SQLite WAL for `recharts` dashboards.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `recharts`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `aiosqlite`, `pydantic-ai`

## Python Exports (`ai_evals.external`)
- **Router & Store**: `router`, `EvalBenchmarkStore`
- **Functions**: `aggregate_model_runs`, `check_regression`, `compare_models`, `evaluate_output`, `get_health`, `percentile`
- **Models**: `BenchmarkRecord`, `EvalAggregateReport`, `EvalCompareResponse`, `EvalRuleRequest`, `EvalRuleResult`, `EvalRunSample`, `EvalsHealthStatus`, `RegressionCheckRequest`, `RegressionCheckResult`

```python
from ai_evals.external import (
    EvalBenchmarkStore,
    check_regression,
    compare_models,
    evaluate_output,
    router,
)
```

## FastAPI Routes (`/api/ai-evals`)
- `GET /api/ai-evals/health` — Service status.
- `POST /api/ai-evals/compare` — Aggregate p50/p95 latency, cost, and rubric scores across model runs.
- `POST /api/ai-evals/evaluate` — Run deterministic JSON/regex/substring assertions on an LLM output.
- `POST /api/ai-evals/regression` — Compare candidate report against baseline for CI quality gates.
- `POST /api/ai-evals/benchmarks` — Run comparison and persist benchmark in SQLite WAL.
- `GET /api/ai-evals/benchmarks` — List saved historical benchmarks.

## TypeScript Exports (`@workspace/ai-evals`)
- **Functions**: `getPackageMeta`, `computePassRate`, `formatLatencyMs`, `compareModels`, `evaluateOutput`, `checkRegression`, `listBenchmarks`

```ts
import { compareModels, evaluateOutput, checkRegression, listBenchmarks } from '@workspace/ai-evals';
```

## Testing

```bash
python tests/test_internal.py
python tests/test_external.py
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_ai_evals.py` |
| **Demo Run** | `python Preview/run_ai_evals.py --demo` |
| **JSON Demo** | `python Preview/run_ai_evals.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
