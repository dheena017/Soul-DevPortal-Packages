"""Isolated public facade tests for frame-review."""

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

    tc = client.post("/api/frame-review/timecode/from-frame", json={"frame_index": 72, "fps": 24.0})
    assert tc.status_code == 200
    assert tc.json()["timecode"] == "00:00:03:00"

    c_res = client.post(
        "/api/frame-review/comments",
        json={"asset_id": "v1", "frame_index": 72, "fps": 24.0, "author": "alice", "body": "Nice cut"},
    )
    assert c_res.status_code == 201
    cid = c_res.json()["id"]

    list_res = client.get("/api/frame-review/comments/v1")
    assert list_res.status_code == 200
    assert len(list_res.json()) >= 1

    del_res = client.delete(f"/api/frame-review/comments/{cid}")
    assert del_res.status_code == 200


if __name__ == "__main__":
    test_routes()
    print("OK external: frame-review")
