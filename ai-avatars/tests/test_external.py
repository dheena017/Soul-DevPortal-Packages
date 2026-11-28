"""Isolated public facade tests for ai-avatars."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from fastapi import FastAPI
from fastapi.testclient import TestClient
from external import (
    AvatarRenderPlanRequest,
    list_avatar_models,
    router,
)


def test_facade_and_routes() -> None:
    assert len(list_avatar_models()) == 6
    assert router.prefix == "/api/ai-avatars"

    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    health_resp = client.get("/api/ai-avatars/health")
    assert health_resp.status_code == 200
    assert health_resp.json()["registered_models"] == 6

    models_resp = client.get("/api/ai-avatars/models")
    assert models_resp.status_code == 200
    assert len(models_resp.json()) == 6

    rec_resp = client.post(
        "/api/ai-avatars/recommend",
        json={"available_vram_gb": 8.0, "requires_full_head_pose": False},
    )
    assert rec_resp.status_code == 200
    assert "recommended" in rec_resp.json()

    plan_resp = client.post(
        "/api/ai-avatars/plan-lipsync",
        json=AvatarRenderPlanRequest(script_text="Hello there", model_id="musetalk").model_dump(),
    )
    assert plan_resp.status_code == 200
    assert plan_resp.json()["valid"] is True

    vrm_resp = client.post(
        "/api/ai-avatars/vrm-tracks",
        json={"script_text": "Welcome!", "duration_ms": 2000, "fps": 30, "emotion": "happy"},
    )
    assert vrm_resp.status_code == 200
    assert len(vrm_resp.json()["keyframes"]) > 0


def test_preview_runner() -> None:
    """Verify Preview/run_ai_avatars.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_ai_avatars.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_ai_avatars", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_facade_and_routes()
    print("OK external: ai-avatars")
