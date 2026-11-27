"""Isolated public facade tests for media-drm."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from fastapi import FastAPI
from fastapi.testclient import TestClient

from external import LicenseIssueRequest, LicensePolicy, issue_drm_license, router


def test_facade_and_routes() -> None:
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    assert client.get("/api/media-drm/health").status_code == 200

    req = LicenseIssueRequest(
        user_id="u9",
        device_id="d1",
        hdcp_level=2,
        policy=LicensePolicy(asset_id="asset-1", ttl_seconds=120),
    )
    lic = issue_drm_license(req)
    assert lic.asset_id == "asset-1"

    resp = client.post("/api/media-drm/license/issue", json=req.model_dump())
    assert resp.status_code == 200
    ver = client.post("/api/media-drm/license/verify", json=resp.json())
    assert ver.status_code == 200
    assert ver.json()["valid"] is True


if __name__ == "__main__":
    test_facade_and_routes()
    print("OK external: media-drm")
