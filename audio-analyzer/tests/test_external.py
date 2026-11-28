"""Isolated public facade tests for audio-analyzer."""

import sys
from pathlib import Path
from fastapi import FastAPI
from fastapi.testclient import TestClient

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from external import BeatAnalysisRequest, BeatGridResult, estimate_tempo_and_beats, router


def test_facade_and_routes() -> None:
    res = estimate_tempo_and_beats(BeatAnalysisRequest(onset_times_sec=[0.0, 0.6, 1.2, 1.8]))
    assert isinstance(res, BeatGridResult)
    assert res.bpm == 100.0

    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    r_key = client.post(
        "/api/audio-analyzer/analyze/key",
        json={"chroma_12": [0.9, 0.0, 0.2, 0.8, 0.0, 0.2, 0.0, 0.9, 0.2, 0.0, 0.1, 0.0]},
    )
    assert r_key.status_code == 200
    assert r_key.json()["key"] == "C minor"


def test_preview_runner() -> None:
    """Verify Preview/run_audio_analyzer.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_audio_analyzer.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_audio_analyzer", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_facade_and_routes()
    print("OK external: audio-analyzer")
