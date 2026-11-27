"""Isolated public facade tests for subtitles."""

import sys
from pathlib import Path

from fastapi import FastAPI
from fastapi.testclient import TestClient

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from external import router


def test_routes_and_exports() -> None:
    assert router.prefix == "/api/subtitles"
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    srt = "1\n00:00:00,500 --> 00:00:02,500\nTesting captions\n"
    conv = client.post(
        "/api/subtitles/convert",
        json={"content": srt, "source_format": "srt", "target_format": "vtt"},
    )
    assert conv.status_code == 200
    assert conv.json()["cue_count"] == 1
    assert "WEBVTT" in conv.json()["output"]

    read = client.post("/api/subtitles/check-readability", json=conv.json()["cues"])
    assert read.status_code == 200
    assert read.json()["passed"] is True


if __name__ == "__main__":
    test_routes_and_exports()
    print("OK external: subtitles")
