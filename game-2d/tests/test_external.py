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


if __name__ == "__main__":
    test_facade_and_routes()
    print("OK external: game-2d")
