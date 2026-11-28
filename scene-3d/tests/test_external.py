"""Isolated public facade tests for scene-3d."""

import sys
from pathlib import Path
from fastapi import FastAPI
from fastapi.testclient import TestClient

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from external import Quaternion, Vec3, euler_to_quaternion, router


def test_facade_and_routes() -> None:
    q = euler_to_quaternion(Vec3(x=0.0, y=0.0, z=0.0))
    assert isinstance(q, Quaternion)
    assert q.w == 1.0

    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    r_trs = client.post(
        "/api/scene-3d/math/trs-matrix",
        json={"position": {"x": 1.0, "y": 2.0, "z": 3.0}},
    )
    assert r_trs.status_code == 200
    assert r_trs.json()["matrix_4x4"][0][3] == 1.0


def test_preview_runner() -> None:
    """Verify Preview/run_scene_3d.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_scene_3d.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_scene_3d", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_facade_and_routes()
    print("OK external: scene-3d")
