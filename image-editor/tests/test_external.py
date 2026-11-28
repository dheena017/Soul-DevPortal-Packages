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


def test_preview_runner() -> None:
    """Verify Preview/run_image_editor.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_image_editor.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_image_editor", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_routes_and_exports()
    print("OK external: image-editor")
