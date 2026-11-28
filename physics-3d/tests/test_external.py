"""Isolated public facade tests for physics-3d."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from fastapi import FastAPI
from fastapi.testclient import TestClient

from external import RigidBody3D, Sim3DRequest, Vec3, router, simulate_3d_step


def test_facade_and_routes() -> None:
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    assert client.get("/api/physics-3d/health").status_code == 200

    req = Sim3DRequest(
        bodies=[RigidBody3D(id="ball", position=Vec3(x=0, y=5, z=0))],
        dt=0.1,
    )
    direct = simulate_3d_step(req)
    assert direct.bodies[0].position.y < 5.0

    resp = client.post("/api/physics-3d/simulate", json=req.model_dump())
    assert resp.status_code == 200
    assert resp.json()["kinetic_energy"] > 0.0


def test_preview_runner() -> None:
    """Verify Preview/run_physics_3d.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_physics_3d.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_physics_3d", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_facade_and_routes()
    print("OK external: physics-3d")
