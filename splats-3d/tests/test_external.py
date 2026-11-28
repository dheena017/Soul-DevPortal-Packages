"""Isolated public facade tests for splats-3d."""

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

    res = client.post(
        "/api/splats-3d/camera-orbit",
        json={"radius": 5.0, "elevation_deg": 0.0, "num_frames": 8},
    )
    assert res.status_code == 200
    data = res.json()
    assert len(data) == 8
    assert data[0]["position"]["x"] == 5.0

    bad = client.post("/api/splats-3d/parse-ply-header", json={"header_text": "not a ply"})
    assert bad.status_code == 400


def test_preview_runner() -> None:
    """Verify Preview/run_splats_3d.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_splats_3d.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_splats_3d", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_routes()
    print("OK external: splats-3d")
