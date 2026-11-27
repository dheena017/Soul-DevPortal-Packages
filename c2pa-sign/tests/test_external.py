"""Isolated public facade tests for c2pa-sign."""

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
        "/api/c2pa-sign/manifest",
        json={"title": "Demo Clip", "payload_utf8": "hello-media"},
    )
    assert res.status_code == 201
    manifest = res.json()

    ver = client.post(
        "/api/c2pa-sign/verify",
        json={"manifest": manifest, "payload_utf8": "hello-media"},
    )
    assert ver.status_code == 200
    assert ver.json()["valid"] is True


if __name__ == "__main__":
    test_routes()
    print("OK external: c2pa-sign")
