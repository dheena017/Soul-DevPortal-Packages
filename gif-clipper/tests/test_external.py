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


def test_preview_runner() -> None:
    """Verify Preview/run_gif_clipper.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_gif_clipper.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_gif_clipper", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_routes_and_exports()
    print("OK external: gif-clipper")
