"""Isolated internal unit tests for ai-evals."""

import sys
import tempfile
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import (
    EvalBenchmarkStore,
    check_regression,
    compare_models,
    evaluate_output,
    percentile,
)
from internal.models import EvalRuleRequest, EvalRunSample, RegressionCheckRequest


def test_percentile_and_compare() -> None:
    assert percentile([10.0, 20.0, 30.0, 40.0], 50.0) == 25.0
    samples = [
        EvalRunSample(sample_id="1", model_id="gpt-4o", latency_ms=200.0, cost_usd=0.01, rubric_scores={"quality": 0.9}, passed=True),
        EvalRunSample(sample_id="2", model_id="gemini-2.5-flash", latency_ms=90.0, cost_usd=0.002, rubric_scores={"quality": 0.95}, passed=True),
    ]
    cmp = compare_models(samples)
    assert cmp.winner_model_id == "gemini-2.5-flash"


def test_evaluate_output_and_regression() -> None:
    res = evaluate_output(
        EvalRuleRequest(
            output_text='{"title": "Intro", "shots": 3}',
            require_valid_json=True,
            required_json_keys=["title", "shots"],
        )
    )
    assert res.passed is True
    assert res.score == 1.0

    cmp = compare_models([
        EvalRunSample(sample_id="1", model_id="base", latency_ms=100.0, passed=True),
        EvalRunSample(sample_id="2", model_id="cand", latency_ms=110.0, passed=True),
    ])
    reg = check_regression(RegressionCheckRequest(baseline=cmp.reports[0], candidate=cmp.reports[1]))
    assert reg.passed is True


def test_benchmark_store_sqlite_wal() -> None:
    cmp = compare_models([EvalRunSample(sample_id="1", model_id="gemini-2.5-flash", latency_ms=80.0, passed=True)])
    with tempfile.TemporaryDirectory() as tmp:
        store = EvalBenchmarkStore(Path(tmp) / "evals.db")
        rec = store.save_benchmark("smoke-suite", cmp)
        assert rec.winner_model_id == "gemini-2.5-flash"
        assert len(store.list_benchmarks()) == 1
        store.close()


if __name__ == "__main__":
    test_percentile_and_compare()
    test_evaluate_output_and_regression()
    test_benchmark_store_sqlite_wal()
    print("OK internal: ai-evals")
