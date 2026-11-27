"""Isolated public facade tests for video-editor."""

import sys
from pathlib import Path

from fastapi import FastAPI
from fastapi.testclient import TestClient

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from external import ClipItem, TimelineEDL, TrackSpec, router


def test_routes_and_exports() -> None:
    assert router.prefix == "/api/video-editor"
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    tc = client.post("/api/video-editor/parse-timecode", json={"timecode": "00:00:10:15", "fps": 30})
    assert tc.status_code == 200
    assert tc.json()["seconds"] == 10.5
    assert tc.json()["frames"] == 315

    edl = TimelineEDL(
        tracks=[TrackSpec(id="v1", kind="video")],
        clips=[ClipItem(id="c1", source="in.mp4", track_id="v1", in_sec=0.0, out_sec=5.0, timeline_start_sec=0.0)],
    ).model_dump()
    res = client.post("/api/video-editor/build-ffmpeg", json={"edl": edl, "output_path": "final.mp4"})
    assert res.status_code == 200
    assert "final.mp4" in res.json()["command_str"]


if __name__ == "__main__":
    test_routes_and_exports()
    print("OK external: video-editor")
