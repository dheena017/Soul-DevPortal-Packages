"""Isolated public facade tests for media-info."""

import sys
from pathlib import Path
from fastapi import FastAPI
from fastapi.testclient import TestClient

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from external import FFprobePayload, MediaInfoReport, parse_ffprobe_json, router


def test_facade_and_routes() -> None:
    rep = parse_ffprobe_json(FFprobePayload(streams=[], format={"format_name": "mp4", "duration": "1.0"}))
    assert isinstance(rep, MediaInfoReport)

    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    r_ar = client.post("/api/media-info/aspect-ratio", json={"width": 3840, "height": 2160})
    assert r_ar.status_code == 200
    assert r_ar.json()["aspect_ratio"] == "16:9"

    r_parse = client.post(
        "/api/media-info/parse/ffprobe",
        json={
            "streams": [{"index": 0, "codec_type": "audio", "codec_name": "opus", "sample_rate": "48000", "channels": 2}],
            "format": {"format_name": "ogg", "duration": "5.0"},
        },
    )
    assert r_parse.status_code == 200
    assert r_parse.json()["audio_streams"][0]["codec_name"] == "opus"


def test_preview_runner() -> None:
    """Verify Preview/run_media_info.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_media_info.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_media_info", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_facade_and_routes()
    print("OK external: media-info")
