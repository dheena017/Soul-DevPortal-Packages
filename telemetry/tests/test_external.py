"""Isolated public facade tests for telemetry."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from fastapi import FastAPI
from fastapi.testclient import TestClient

from external import MetricSample, router, summarize_metrics


def test_facade_and_routes() -> None:
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    assert client.get("/api/telemetry/health").status_code == 200

    samples = [MetricSample(name="cpu", value=0.4), MetricSample(name="cpu", value=0.8)]
    assert summarize_metrics(samples)[0].mean_val == 0.6

    resp = client.post(
        "/api/telemetry/metrics/summarize",
        json=[s.model_dump() for s in samples],
    )
    assert resp.status_code == 200
    assert resp.json()[0]["max_val"] == 0.8


def test_preview_runner() -> None:
    """Verify Preview/run_telemetry.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_telemetry.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_telemetry", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_facade_and_routes()
    print("OK external: telemetry")
