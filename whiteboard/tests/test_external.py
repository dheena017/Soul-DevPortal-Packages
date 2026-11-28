"""Isolated public facade tests for whiteboard."""

import sys
from pathlib import Path

from fastapi import FastAPI
from fastapi.testclient import TestClient

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from external import GraphEdge, GraphNode, WhiteboardGraph, router


def test_routes_and_exports() -> None:
    assert router.prefix == "/api/whiteboard"
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    graph = WhiteboardGraph(
        id="b1",
        title="Flow",
        nodes=[GraphNode(id="a", label="Start"), GraphNode(id="b", label="End")],
        edges=[GraphEdge(id="e1", source="a", target="b", label="go")],
    ).model_dump()

    val = client.post("/api/whiteboard/validate", json=graph)
    assert val.status_code == 200
    assert val.json()["valid"] is True
    assert val.json()["has_cycle"] is False

    exp = client.post("/api/whiteboard/export-mermaid", json={"graph": graph, "direction": "TD"})
    assert exp.status_code == 200
    assert "flowchart TD" in exp.json()["mermaid"]


def test_preview_runner() -> None:
    """Verify Preview/run_whiteboard.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_whiteboard.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_whiteboard", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_routes_and_exports()
    print("OK external: whiteboard")
