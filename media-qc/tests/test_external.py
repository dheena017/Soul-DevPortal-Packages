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


def test_preview_runner() -> None:
    """Verify Preview/run_media_qc.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_media_qc.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_media_qc", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_facade_and_routes()
    print("OK external: media-qc")
