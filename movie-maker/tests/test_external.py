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


def test_preview_runner() -> None:
    """Verify Preview/run_movie_maker.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_movie_maker.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_movie_maker", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_routes_and_exports()
    print("OK external: movie-maker")
