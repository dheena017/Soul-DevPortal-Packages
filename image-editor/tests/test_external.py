"""Isolated public facade tests for image-editor."""

import sys
from pathlib import Path

from fastapi import FastAPI
from fastapi.testclient import TestClient

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from external import ResizeSpec, TransformPipeline, router


def test_routes_and_exports() -> None:
    assert router.prefix == "/api/image-editor"
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    payload = TransformPipeline(
        source_width=1920,
        source_height=1080,
        resize=ResizeSpec(width=640, height=640, mode="fit"),
    ).model_dump()
    res = client.post("/api/image-editor/plan-transforms", json=payload)
    assert res.status_code == 200
    assert res.json()["output_width"] == 640
    assert res.json()["output_height"] == 360


if __name__ == "__main__":
    test_routes_and_exports()
    print("OK external: image-editor")
