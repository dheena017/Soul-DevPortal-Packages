"""Isolated public facade tests for ai-video."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from fastapi import FastAPI
from fastapi.testclient import TestClient
from external import DeploymentTarget, VideoGenRequest, list_models, router


def test_facade_and_routes() -> None:
    assert len(list_models()) == 9
    assert router.prefix == "/api/ai-video"

    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    health_resp = client.get("/api/ai-video/health")
    assert health_resp.status_code == 200
    assert health_resp.json()["registered_models"] == 9

    resp = client.get("/api/ai-video/models", params={"target": DeploymentTarget.CLOUD.value})
    assert resp.status_code == 200
    assert len(resp.json()) == 5

    snap_resp = client.post(
        "/api/ai-video/snap-resolution",
        json={"model_id": "ltx-2.5", "target_width": 1270, "target_height": 750},
    )
    assert snap_resp.status_code == 200
    assert snap_resp.json()["width"] % 32 == 0

    rec_resp = client.post(
        "/api/ai-video/recommend",
        json={"available_vram_gb": 16.0, "duration_sec": 5.0, "fps": 24},
    )
    assert rec_resp.status_code == 200
    assert "recommended" in rec_resp.json()

    val_resp = client.post(
        "/api/ai-video/validate",
        json=VideoGenRequest(prompt="Ocean waves", model_id="kling-4.0", duration_sec=5.0, fps=30).model_dump(),
    )
    assert val_resp.status_code == 200
    body = val_resp.json()
    assert body["valid"] is True
    assert body["estimated_cost_usd"] == 1.4

    missing = client.get("/api/ai-video/models/does-not-exist")
    assert missing.status_code == 404


def test_preview_runner() -> None:
    """Verify Preview/run_ai_video.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_ai_video.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_ai_video", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_facade_and_routes()
    print("OK external: ai-video")
