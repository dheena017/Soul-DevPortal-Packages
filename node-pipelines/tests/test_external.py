"""Isolated public facade tests for node-pipelines."""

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

    graph = {
        "pipeline_id": "p1",
        "nodes": [{"node_id": "in", "kind": "source"}, {"node_id": "out", "kind": "sink"}],
        "edges": [{"source_node_id": "in", "target_node_id": "out"}],
    }
    res = client.post("/api/node-pipelines/plan", json=graph)
    assert res.status_code == 200
    assert res.json()["total_stages"] == 2

    cyclic = {
        "pipeline_id": "p2",
        "nodes": [{"node_id": "a", "kind": "op"}, {"node_id": "b", "kind": "op"}],
        "edges": [
            {"source_node_id": "a", "target_node_id": "b"},
            {"source_node_id": "b", "target_node_id": "a"},
        ],
    }
    bad = client.post("/api/node-pipelines/plan", json=cyclic)
    assert bad.status_code == 400


def test_preview_runner() -> None:
    """Verify Preview/run_node_pipelines.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_node_pipelines.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_node_pipelines", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_routes()
    print("OK external: node-pipelines")
