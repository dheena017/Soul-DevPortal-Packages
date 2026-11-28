"""Isolated public facade tests for media-proxy."""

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
        "/api/media-proxy/ffmpeg-args",
        json={
            "source": {"width": 1920, "height": 1080, "duration_sec": 30.0},
            "preset": "mobile_480p",
            "input_path": "raw.mp4",
            "output_path": "proxy.mp4",
        },
    )
    assert res.status_code == 200
    data = res.json()
    assert data["plan"]["target_height"] == 480
    assert "libx264" in data["args"]


def test_preview_runner() -> None:
    """Verify Preview/run_media_proxy.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_media_proxy.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_media_proxy", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_routes()
    print("OK external: media-proxy")
