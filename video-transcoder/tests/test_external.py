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


if __name__ == "__main__":
    test_routes_and_exports()
    print("OK external: video-transcoder")
