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


def test_preview_runner() -> None:
    """Verify Preview/run_c2pa_sign.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_c2pa_sign.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_c2pa_sign", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_routes()
    print("OK external: c2pa-sign")
