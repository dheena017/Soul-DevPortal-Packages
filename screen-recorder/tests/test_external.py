"""Isolated public facade tests for screen-recorder."""

import sys
from pathlib import Path

from fastapi import FastAPI
from fastapi.testclient import TestClient

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from external import CaptureConstraints, router


def test_routes_and_exports() -> None:
    assert router.prefix == "/api/screen-recorder"
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    res = client.post("/api/screen-recorder/profile", json=CaptureConstraints(preferred_codec="av1").model_dump())
    assert res.status_code == 200
    assert "av01" in res.json()["mime_type"]

    remux = client.post("/api/screen-recorder/build-remux", json={"input_webm": "cap.webm", "output_mp4": "cap.mp4"})
    assert remux.status_code == 200
    assert "cap.mp4" in remux.json()["command_str"]


def test_preview_runner() -> None:
    """Verify Preview/run_screen_recorder.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_screen_recorder.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_screen_recorder", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_routes_and_exports()
    print("OK external: screen-recorder")
