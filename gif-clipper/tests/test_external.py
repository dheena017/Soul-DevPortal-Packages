"""Isolated public facade tests for gif-clipper."""

import sys
from pathlib import Path

from fastapi import FastAPI
from fastapi.testclient import TestClient

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from external import GifExportConfig, router


def test_routes_and_exports() -> None:
    assert router.prefix == "/api/gif-clipper"
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    presets = client.get("/api/gif-clipper/presets")
    assert presets.status_code == 200
    assert "slack_emoji" in presets.json()

    res = client.post("/api/gif-clipper/build-command", json=GifExportConfig(input_path="in.mp4").model_dump())
    assert res.status_code == 200
    assert "palettegen" in res.json()["filter_complex"]


if __name__ == "__main__":
    test_routes_and_exports()
    print("OK external: gif-clipper")
