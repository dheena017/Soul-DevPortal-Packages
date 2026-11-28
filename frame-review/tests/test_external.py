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


def test_preview_runner() -> None:
    """Verify Preview/run_frame_review.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_frame_review.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_frame_review", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_routes()
    print("OK external: frame-review")
