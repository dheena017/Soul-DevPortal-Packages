"""Isolated public facade tests for video-transcoder."""

import sys
from pathlib import Path

from fastapi import FastAPI
from fastapi.testclient import TestClient

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from external import TranscodeProfile, router


def test_routes_and_exports() -> None:
    assert router.prefix == "/api/video-transcoder"
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    ladder = client.get("/api/video-transcoder/abr-ladder?source_height=1080")
    assert ladder.status_code == 200
    assert len(ladder.json()) == 4

    res = client.post(
        "/api/video-transcoder/build-command",
        json=TranscodeProfile(input_path="src.mp4", hw_accel="cpu", codec="av1").model_dump(),
    )
    assert res.status_code == 200
    assert res.json()["encoder"] == "libsvtav1"


def test_preview_runner() -> None:
    """Verify Preview/run_video_transcoder.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_video_transcoder.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_video_transcoder", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_routes_and_exports()
    print("OK external: video-transcoder")
