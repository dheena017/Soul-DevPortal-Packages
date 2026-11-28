"""Isolated public facade tests for image-maker."""

import sys
from pathlib import Path

from fastapi import FastAPI
from fastapi.testclient import TestClient

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from external import GenerationPrompt, router


def test_routes_and_exports() -> None:
    assert router.prefix == "/api/image-maker"
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    res = client.post("/api/image-maker/comfy-workflow", json=GenerationPrompt(positive="mountain lake").model_dump())
    assert res.status_code == 200
    assert res.json()["model_preset"] == "flux1-dev"

    svg_res = client.post(
        "/api/image-maker/compose-svg",
        json={"width": 400, "height": 300, "layers": [{"id": "r1", "kind": "rect", "x": 0, "y": 0, "width": 50, "height": 50}]},
    )
    assert svg_res.status_code == 200
    assert "<svg" in svg_res.text


def test_preview_runner() -> None:
    """Verify Preview/run_image_maker.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_image_maker.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_image_maker", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_routes_and_exports()
    print("OK external: image-maker")
