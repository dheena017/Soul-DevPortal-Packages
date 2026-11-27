"""Isolated public facade tests for viewer-3d."""

import sys
from pathlib import Path
from fastapi import FastAPI
from fastapi.testclient import TestClient

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from external import ConversionPlan, ConversionRequest, MeshFormat, plan_format_conversion, router


def test_facade_and_routes() -> None:
    plan = plan_format_conversion(ConversionRequest(source_format=MeshFormat.OBJ, target_format=MeshFormat.GLB))
    assert isinstance(plan, ConversionPlan)
    assert "draco_mesh_compression" in plan.pipeline_steps

    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    r_fmt = client.get("/api/viewer-3d/formats")
    assert r_fmt.status_code == 200
    assert len(r_fmt.json()) == 7

    r_lod = client.post("/api/viewer-3d/lod/plan", json={"triangle_count": 20000, "vertex_count": 12000})
    assert r_lod.status_code == 200
    assert len(r_lod.json()["levels"]) == 4


if __name__ == "__main__":
    test_facade_and_routes()
    print("OK external: viewer-3d")
