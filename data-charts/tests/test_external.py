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


def test_preview_runner() -> None:
    """Verify Preview/run_data_charts.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_data_charts.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_data_charts", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_routes()
    print("OK external: data-charts")
