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


def test_preview_runner() -> None:
    """Verify Preview/run_color_luts.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_color_luts.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_color_luts", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_routes_and_exports()
    print("OK external: color-luts")
