"""Isolated public facade tests for audio-maker."""

import sys
from pathlib import Path
from fastapi import FastAPI
from fastapi.testclient import TestClient

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from external import SynthesisJobPlan, TTSEngine, TTSRequest, plan_tts_job, router


def test_facade_and_routes() -> None:
    plan = plan_tts_job(TTSRequest(text="Testing facade", engine=TTSEngine.KOKORO_82M))
    assert isinstance(plan, SynthesisJobPlan)

    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    r_models = client.get("/api/audio-maker/models")
    assert r_models.status_code == 200
    assert len(r_models.json()) == 6

    r_voices = client.get("/api/audio-maker/voices?engine=kokoro_82m")
    assert r_voices.status_code == 200
    assert len(r_voices.json()) >= 4

    r_sfx = client.get("/api/audio-maker/sfx-presets")
    assert r_sfx.status_code == 200
    assert any(s["id"] == "ui-chime" for s in r_sfx.json())

    r_val = client.post(
        "/api/audio-maker/tts/validate",
        json={"text": '<speak>Hi.<break time="1s"/></speak>', "is_ssml": True},
    )
    assert r_val.status_code == 200
    assert r_val.json()["break_total_ms"] == 1000

    r_plan = client.post("/api/audio-maker/tts/plan", json={"text": "Hello world"})
    assert r_plan.status_code == 200
    assert r_plan.json()["engine"] == "kokoro_82m"

    r_dlg = client.post(
        "/api/audio-maker/tts/dialogue-plan",
        json={"lines": [{"speaker": "Host", "text": "Hello!"}, {"speaker": "Guest", "text": "Hi there!"}]},
    )
    assert r_dlg.status_code == 200
    assert r_dlg.json()["segment_count"] == 2

    r_rec = client.post(
        "/api/audio-maker/recommend",
        json={"kind": "music", "needs_vocals": True},
    )
    assert r_rec.status_code == 200
    assert r_rec.json()["recommended"]["id"] == "ace_step_1_5"


def test_preview_runner() -> None:
    """Verify Preview/run_audio_maker.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_audio_maker.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_audio_maker", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_facade_and_routes()
    print("OK external: audio-maker")
