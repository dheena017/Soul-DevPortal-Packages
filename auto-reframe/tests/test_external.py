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


if __name__ == "__main__":
    test_facade_and_routes()
    print("OK external: auto-reframe")
