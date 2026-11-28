"""Isolated public facade tests for image-upscaler."""

import sys
from pathlib import Path

from fastapi import FastAPI
from fastapi.testclient import TestClient

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from external import UpscaleRequest, router


def test_routes_and_exports() -> None:
    assert router.prefix == "/api/image-upscaler"
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    models = client.get("/api/image-upscaler/models")
    assert models.status_code == 200
    assert "realesrgan-x4plus" in models.json()

    res = client.post(
        "/api/image-upscaler/plan-upscale",
        json=UpscaleRequest(source_width=1920, source_height=1080, scale=2).model_dump(),
    )
    assert res.status_code == 200
    assert res.json()["output_width"] == 3840


def test_preview_runner() -> None:
    """Verify Preview/run_image_upscaler.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_image_upscaler.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_image_upscaler", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_routes_and_exports()
    print("OK external: image-upscaler")
