"""Isolated public facade tests for audio-editor."""

import sys
from pathlib import Path
from fastapi import FastAPI
from fastapi.testclient import TestClient

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from external import EFFECT_PRESETS, EditGraphPlan, EditGraphRequest, plan_edit_graph, router


def test_facade_and_routes() -> None:
    plan = plan_edit_graph(EditGraphRequest(source_duration_sec=5.0, dsp_chain=EFFECT_PRESETS["vocal_warmth"]))
    assert isinstance(plan, EditGraphPlan)

    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    r_presets = client.get("/api/audio-editor/effects/presets")
    assert r_presets.status_code == 200
    assert "vocal_warmth" in r_presets.json()
    assert "podcast_clean" in r_presets.json()

    r_compile = client.post(
        "/api/audio-editor/graph/compile",
        json={
            "source_duration_sec": 10.0,
            "dsp_chain": [{"id": "g1", "effect": "gain", "params": {"gain_db": 2.5}}],
        },
    )
    assert r_compile.status_code == 200
    assert r_compile.json()["ffmpeg_af_chain"] == "volume=2.50dB"

    r_peaks = client.post(
        "/api/audio-editor/waveform/peaks",
        json={"samples": [0.1, -0.2, 0.5, -0.8], "num_buckets": 2},
    )
    assert r_peaks.status_code == 200
    assert r_peaks.json()["num_buckets"] == 2

    r_silence = client.post(
        "/api/audio-editor/silence/detect",
        json={"samples": [0.0] * 100 + [0.8] * 50, "sample_rate_hz": 100, "min_silence_sec": 0.5},
    )
    assert r_silence.status_code == 200
    assert len(r_silence.json()["silent_regions"]) == 1


def test_preview_runner() -> None:
    """Verify Preview/run_audio_editor.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_audio_editor.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_audio_editor", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_facade_and_routes()
    print("OK external: audio-editor")
