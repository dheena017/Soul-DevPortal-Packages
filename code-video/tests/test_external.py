"""Isolated public facade tests for code-video."""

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
        "/api/code-video/diff",
        json={"before_code": "a = 1", "after_code": "a = 2", "language": "python"},
    )
    assert res.status_code == 200
    assert res.json()["added_lines"] == 1

    tl_res = client.post(
        "/api/code-video/timeline",
        json={"slides": [{"title": "Intro", "code": "print('ok')", "hold_sec": 1.0}]},
    )
    assert tl_res.status_code == 200
    assert tl_res.json()["steps"][0]["typed_chars"] == 11


if __name__ == "__main__":
    test_routes()
    print("OK external: code-video")
