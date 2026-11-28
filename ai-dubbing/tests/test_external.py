"""Isolated public facade tests for ai-dubbing."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from fastapi import FastAPI
from fastapi.testclient import TestClient
from external import DubbingPlanRequest, TranscriptSegment, list_dubbing_models, router


def test_facade_and_routes() -> None:
    assert len(list_dubbing_models()) == 7
    assert router.prefix == "/api/ai-dubbing"

    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    r1 = client.get("/api/ai-dubbing/atempo-chain", params={"speed_ratio": 2.4})
    assert r1.status_code == 200
    assert r1.json()["filter"] == "atempo=2.0,atempo=1.2"

    plan_payload = DubbingPlanRequest(
        segments=[TranscriptSegment(id="s1", start_ms=0, end_ms=3000, text="Buenos dias")]
    ).model_dump()
    r2 = client.post("/api/ai-dubbing/plan", json=plan_payload)
    assert r2.status_code == 200
    plan_data = r2.json()
    assert plan_data["total_source_ms"] == 3000
    assert plan_data["speakers"] == ["speaker_1"]

    r3 = client.post(
        "/api/ai-dubbing/subtitles/parse",
        json={"content": "1\n00:00:00,000 --> 00:00:02,000\n[host] Hola\n"},
    )
    assert r3.status_code == 200
    assert r3.json()[0]["speaker_id"] == "host"

    r4 = client.post(
        "/api/ai-dubbing/subtitles/export-srt",
        json={"segments": r3.json(), "include_speaker_prefix": True},
    )
    assert r4.status_code == 200
    assert "[host] Hola" in r4.json()["srt"]

    r5 = client.post(
        "/api/ai-dubbing/ffmpeg-mix",
        json={"plan": plan_data, "background_audio_input": "music.wav"},
    )
    assert r5.status_code == 200
    assert "bg_ducked" in r5.json()["filter_complex"]


def test_preview_runner() -> None:
    """Verify Preview/run_ai_dubbing.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_ai_dubbing.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_ai_dubbing", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_facade_and_routes()
    print("OK external: ai-dubbing")
