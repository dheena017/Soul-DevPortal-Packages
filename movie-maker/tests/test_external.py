"""Isolated public facade tests for movie-maker."""

import sys
from pathlib import Path

from fastapi import FastAPI
from fastapi.testclient import TestClient

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from external import SceneLayer, SceneSpec, Storyboard, router


def test_routes_and_exports() -> None:
    assert router.prefix == "/api/movie-maker"
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    presets = client.get("/api/movie-maker/presets")
    assert presets.status_code == 200
    assert presets.json()["1080p"]["width"] == 1920

    payload = Storyboard(
        title="Demo",
        fps=24,
        scenes=[SceneSpec(id="s1", duration_sec=3.0, layers=[SceneLayer(id="l1", kind="image", source="bg.png")])],
    ).model_dump()
    res = client.post("/api/movie-maker/compile-plan", json=payload)
    assert res.status_code == 200
    assert res.json()["total_frames"] == 72


if __name__ == "__main__":
    test_routes_and_exports()
    print("OK external: movie-maker")
