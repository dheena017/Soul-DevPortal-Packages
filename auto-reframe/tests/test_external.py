"""Isolated public facade tests for auto-reframe."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from fastapi import FastAPI
from fastapi.testclient import TestClient
from external import ReframeRequest, SubjectBBox, TargetAspectRatio, router


def test_facade_and_routes() -> None:
    assert router.prefix == "/api/auto-reframe"
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    box_resp = client.get(
        "/api/auto-reframe/crop-box",
        params={"source_width": 1920, "source_height": 1080, "target_aspect": "4:5"},
    )
    assert box_resp.status_code == 200
    assert box_resp.json()["crop_w"] == 864

    plan_resp = client.post(
        "/api/auto-reframe/plan",
        json=ReframeRequest(
            source_width=1920,
            source_height=1080,
            target_aspect=TargetAspectRatio.SQUARE_1_1,
            subjects=[SubjectBBox(x=100, y=100, width=300, height=400)],
        ).model_dump(),
    )
    assert plan_resp.status_code == 200
    assert "crop=1080:1080:" in plan_resp.json()["ffmpeg_crop_filter"]


def test_preview_runner() -> None:
    """Verify Preview/run_auto_reframe.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_auto_reframe.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_auto_reframe", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_facade_and_routes()
    print("OK external: auto-reframe")
