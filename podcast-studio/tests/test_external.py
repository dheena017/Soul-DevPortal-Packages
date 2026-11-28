"""Isolated public facade tests for podcast-studio."""

import sys
from pathlib import Path
from fastapi import FastAPI
from fastapi.testclient import TestClient

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from external import LoudnessPreset, LoudnormTwoPassPlan, MasteringRequest, build_loudnorm_two_pass, router


def test_facade_and_routes() -> None:
    plan = build_loudnorm_two_pass(
        MasteringRequest(input_path="a.wav", output_path="b.mp3", preset=LoudnessPreset.STREAMING_LOUD)
    )
    assert isinstance(plan, LoudnormTwoPassPlan)
    assert plan.target_lufs == -14.0

    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    r_targets = client.get("/api/podcast-studio/targets")
    assert r_targets.status_code == 200
    assert r_targets.json()["podcast_standard"]["lufs"] == -16.0

    r_ch = client.post(
        "/api/podcast-studio/chapters/export",
        json={"chapters": [{"title": "Intro", "start_sec": 0.0}], "format": "podlove_json"},
    )
    assert r_ch.status_code == 200
    assert r_ch.json()["chapter_count"] == 1


def test_preview_runner() -> None:
    """Verify Preview/run_podcast_studio.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_podcast_studio.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_podcast_studio", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_facade_and_routes()
    print("OK external: podcast-studio")
