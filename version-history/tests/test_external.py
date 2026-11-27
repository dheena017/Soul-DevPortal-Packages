"""Isolated public facade tests for version-history."""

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

    bump = client.post("/api/version-history/semver/bump", json={"version": "2.0.5", "part": "major"})
    assert bump.status_code == 200
    assert bump.json()["next_version"] == "3.0.0"

    snap = client.post(
        "/api/version-history/snapshots",
        json={"project_id": "p1", "author": "a", "message": "m", "payload": {"k": 1}},
    )
    assert snap.status_code == 201
    assert len(client.get("/api/version-history/snapshots/p1").json()) == 1


if __name__ == "__main__":
    test_routes()
    print("OK external: version-history")
