"""Isolated public facade tests for ai-inpaint."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from fastapi import FastAPI
from fastapi.testclient import TestClient
from external import (
    InpaintJobRequest,
    MaskBBox,
    MaskRegion,
    MaskShape,
    list_inpaint_models,
    router,
)


def test_facade_and_routes() -> None:
    assert len(list_inpaint_models()) == 4
    assert router.prefix == "/api/ai-inpaint"

    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    health_resp = client.get("/api/ai-inpaint/health")
    assert health_resp.status_code == 200
    assert health_resp.json()["registered_models"] == 4

    rec_resp = client.post(
        "/api/ai-inpaint/recommend",
        json={"available_vram_gb": 16.0, "role": "video-inpainting"},
    )
    assert rec_resp.status_code == 200
    assert rec_resp.json()["recommended"]["id"] == "propainter"

    stroke_resp = client.post(
        "/api/ai-inpaint/stroke-to-mask",
        json={
            "region_id": "s1",
            "flat_points": [20, 20, 120, 20, 120, 80],
            "stroke_width": 12,
            "frame_width": 1920,
            "frame_height": 1080,
        },
    )
    assert stroke_resp.status_code == 200
    region = stroke_resp.json()

    svg_resp = client.post(
        "/api/ai-inpaint/mask-svg",
        json={"frame_width": 1920, "frame_height": 1080, "regions": [region]},
    )
    assert svg_resp.status_code == 200
    assert "<svg" in svg_resp.json()["svg"]

    resp = client.post(
        "/api/ai-inpaint/plan",
        json=InpaintJobRequest(
            frame_width=1920,
            frame_height=1080,
            total_frames=48,
            regions=[MaskRegion(id="wm", shape=MaskShape.BBOX, bbox=MaskBBox(x=20, y=20, width=120, height=40))],
        ).model_dump(),
    )
    assert resp.status_code == 200
    assert resp.json()["valid"] is True


def test_preview_runner() -> None:
    """Verify Preview/run_ai_inpaint.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_ai_inpaint.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_ai_inpaint", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_facade_and_routes()
    print("OK external: ai-inpaint")
