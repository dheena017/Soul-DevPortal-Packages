"""Isolated public facade tests for color-luts."""

import sys
from pathlib import Path

from fastapi import FastAPI
from fastapi.testclient import TestClient

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from external import ColorGradeConfig, router


def test_routes_and_exports() -> None:
    assert router.prefix == "/api/color-luts"
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    res = client.post("/api/color-luts/build-grade", json=ColorGradeConfig(contrast=1.15).model_dump())
    assert res.status_code == 200
    assert "contrast=1.150" in res.json()["ffmpeg_filter"]

    bad_cube = client.post("/api/color-luts/parse-cube", json={"content": "LUT_3D_SIZE 2\n0 0 0\n"})
    assert bad_cube.status_code == 200
    assert bad_cube.json()["valid"] is False


if __name__ == "__main__":
    test_routes_and_exports()
    print("OK external: color-luts")
