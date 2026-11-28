"""Isolated public facade and FastAPI route tests for ai-evals."""

import sys
from pathlib import Path
from fastapi import FastAPI
from fastapi.testclient import TestClient

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from external import (
    EvalBenchmarkStore,
    check_regression,
    compare_models,
    evaluate_output,
    get_health,
    router,
)


def test_fastapi_routes() -> None:
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    assert client.get("/api/ai-evals/health").status_code == 200
    samples = [
        {"sample_id": "1", "model_id": "gemini-2.5-flash", "latency_ms": 85.0, "passed": True, "rubric_scores": {"acc": 0.95}},
        {"sample_id": "2", "model_id": "gpt-4o", "latency_ms": 220.0, "passed": True, "rubric_scores": {"acc": 0.85}},
    ]
    cmp_res = client.post("/api/ai-evals/compare", json=samples)
    assert cmp_res.status_code == 200
    assert cmp_res.json()["winner_model_id"] == "gemini-2.5-flash"

    eval_res = client.post(
        "/api/ai-evals/evaluate",
        json={"output_text": '{"ok": true}', "require_valid_json": True, "required_json_keys": ["ok"]},
    )
    assert eval_res.status_code == 200
    assert eval_res.json()["passed"] is True

    bm_res = client.post("/api/ai-evals/benchmarks?suite_name=nightly", json=samples)
    assert bm_res.status_code == 200
    assert len(client.get("/api/ai-evals/benchmarks").json()) >= 1


def test_preview_runner() -> None:
    """Verify Preview/run_ai_evals.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_ai_evals.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_ai_evals", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    assert callable(get_health)
    assert callable(compare_models)
    assert callable(evaluate_output)
    assert callable(check_regression)
    assert EvalBenchmarkStore is not None
    test_fastapi_routes()
    print("OK external: ai-evals")
