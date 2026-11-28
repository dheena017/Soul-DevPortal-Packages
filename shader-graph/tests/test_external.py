"""Isolated public facade tests for shader-graph."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from fastapi import FastAPI
from fastapi.testclient import TestClient

from external import ShaderEdge, ShaderGraph, ShaderNode, compile_shader_graph, router


def test_facade_and_routes() -> None:
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    assert client.get("/api/shader-graph/health").status_code == 200

    graph = ShaderGraph(
        name="Solid",
        nodes=[
            ShaderNode(id="col", op="const", output_type="vec3", params={"value": [1.0, 0.0, 0.0]}),
            ShaderNode(id="out", op="output", output_type="vec4"),
        ],
        edges=[ShaderEdge(from_node="col", to_node="out", to_port="color")],
    )
    assert compile_shader_graph(graph).valid is True

    resp = client.post("/api/shader-graph/compile", json=graph.model_dump())
    assert resp.status_code == 200
    assert resp.json()["valid"] is True
    assert "fragColor = vec4(" in resp.json()["glsl_fragment"]


def test_preview_runner() -> None:
    """Verify Preview/run_shader_graph.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_shader_graph.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_shader_graph", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_facade_and_routes()
    print("OK external: shader-graph")
