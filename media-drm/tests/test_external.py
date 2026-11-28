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


def test_preview_runner() -> None:
    """Verify Preview/run_media_drm.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_media_drm.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_media_drm", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_facade_and_routes()
    print("OK external: media-drm")
