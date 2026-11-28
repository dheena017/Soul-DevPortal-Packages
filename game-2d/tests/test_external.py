"""Isolated public facade tests for game-2d."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from fastapi import FastAPI
from fastapi.testclient import TestClient

from external import AABBBody, Step2DRequest, router, step_2d_world


def test_facade_and_routes() -> None:
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    assert client.get("/api/game-2d/health").status_code == 200

    req = Step2DRequest(
        bodies=[AABBBody(id="box", x=10, y=10, width=20, height=20)],
        dt=0.05,
    )
    direct = step_2d_world(req)
    assert direct.bodies[0].y > 10.0

    resp = client.post("/api/game-2d/step", json=req.model_dump())
    assert resp.status_code == 200
    assert resp.json()["elapsed_dt"] == 0.05


def test_preview_runner() -> None:
    """Verify Preview/run_game_2d.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_game_2d.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_game_2d", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_facade_and_routes()
    print("OK external: game-2d")
