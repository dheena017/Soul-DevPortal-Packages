"""Isolated public facade tests for media-qc."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from fastapi import FastAPI
from fastapi.testclient import TestClient

from external import MediaProbeInput, inspect_media_qc, router


def test_facade_and_routes() -> None:
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    assert client.get("/api/media-qc/health").status_code == 200

    probe = MediaProbeInput(
        asset_id="img-1",
        media_type="image",
        width=1920,
        height=1080,
        codec="webp",
    )
    assert inspect_media_qc(probe).passed is True

    resp = client.post("/api/media-qc/inspect", json=probe.model_dump())
    assert resp.status_code == 200
    assert resp.json()["passed"] is True


if __name__ == "__main__":
    test_facade_and_routes()
    print("OK external: media-qc")
