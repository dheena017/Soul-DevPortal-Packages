"""Isolated public facade tests for spatial-xr."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from fastapi import FastAPI
from fastapi.testclient import TestClient
from external import router


def test_routes() -> None:
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    q_res = client.post("/api/spatial-xr/convert/euler-to-quat", json={"roll": 0, "pitch": 0, "yaw": 90})
    assert q_res.status_code == 200
    assert abs(q_res.json()["w"] - 0.70710678) < 1e-5

    p_res = client.post(
        "/api/spatial-xr/project",
        json={"point_world": {"x": 0, "y": 0, "z": -10}, "viewport_width": 800, "viewport_height": 600},
    )
    assert p_res.status_code == 200
    assert p_res.json()["pixel_x"] == 400.0


def test_preview_runner() -> None:
    """Verify Preview/run_spatial_xr.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_spatial_xr.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_spatial_xr", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_routes()
    print("OK external: spatial-xr")
