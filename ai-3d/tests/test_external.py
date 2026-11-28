"""Isolated public facade and FastAPI route tests for ai-3d."""

import sys
from pathlib import Path
from fastapi import FastAPI
from fastapi.testclient import TestClient

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from external import (
    Job3DStore,
    analyze_mesh_budget,
    enhance_3d_prompt,
    list_3d_models,
    plan_3d_generation,
    plan_lod_pipeline,
    recommend_3d_model,
    router,
)


def test_fastapi_routes() -> None:
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    assert client.get("/api/ai-3d/models").status_code == 200
    assert client.post("/api/ai-3d/recommend", json={"prefer_local": True, "max_vram_gb": 12.0}).json()["recommended_model_id"] == "trellis"
    assert "watertight" in client.get("/api/ai-3d/enhance-prompt?prompt=chair").json()["enhanced_prompt"]
    assert client.get("/api/ai-3d/lod-plan?source_faces=80000&platform=web").status_code == 200

    job_res = client.post("/api/ai-3d/jobs", json={"model_id": "meshy", "prompt": "sci-fi crate"})
    assert job_res.status_code == 200
    assert job_res.json()["status"] == "queued"
    assert len(client.get("/api/ai-3d/jobs").json()) >= 1


def test_preview_runner() -> None:
    """Verify Preview/run_ai_3d.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_ai_3d.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_ai_3d", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    assert callable(list_3d_models)
    assert callable(recommend_3d_model)
    assert callable(enhance_3d_prompt)
    assert callable(analyze_mesh_budget)
    assert callable(plan_3d_generation)
    assert callable(plan_lod_pipeline)
    assert Job3DStore is not None
    test_fastapi_routes()
    print("OK external: ai-3d")
