"""Isolated public facade tests for data-charts."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from fastapi import FastAPI
from fastapi.testclient import TestClient
from external import router


def test_routes() -> None:
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    res = client.post(
        "/api/data-charts/plan",
        json={
            "title": "FPS",
            "chart_type": "line",
            "series": [{"name": "Run1", "points": [{"label": "t0", "value": 30}, {"label": "t1", "value": 60}]}],
        },
    )
    assert res.status_code == 200
    body = res.json()
    assert body["stats"][0]["mean"] == 45.0
    assert len(body["y_ticks"]) >= 2


if __name__ == "__main__":
    test_routes()
    print("OK external: data-charts")
