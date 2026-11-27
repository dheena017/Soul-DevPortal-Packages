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


if __name__ == "__main__":
    test_facade_and_routes()
    print("OK external: telemetry")
