"""Isolated public facade tests for dataset-studio."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from fastapi import FastAPI
from fastapi.testclient import TestClient

from external import DatasetRecord, compute_dataset_stats, router


def test_facade_and_routes() -> None:
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    assert client.get("/api/dataset-studio/health").status_code == 200

    recs = [
        DatasetRecord(id="r1", text="alpha", label="a"),
        DatasetRecord(id="r2", text="beta", label="b"),
    ]
    assert compute_dataset_stats(recs).unique_records == 2

    resp = client.post(
        "/api/dataset-studio/stats",
        json=[r.model_dump() for r in recs],
    )
    assert resp.status_code == 200
    assert resp.json()["total_records"] == 2


def test_preview_runner() -> None:
    """Verify Preview/run_dataset_studio.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_dataset_studio.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_dataset_studio", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_facade_and_routes()
    print("OK external: dataset-studio")
