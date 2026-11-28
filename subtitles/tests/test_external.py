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


def test_preview_runner() -> None:
    """Verify Preview/run_subtitles.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_subtitles.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_subtitles", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_routes_and_exports()
    print("OK external: subtitles")
