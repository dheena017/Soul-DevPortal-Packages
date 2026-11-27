"""Isolated public facade tests for audio-cleanup."""

import math
import os
import sys
import tempfile
from pathlib import Path
from fastapi import FastAPI
from fastapi.testclient import TestClient

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from external import CleanupConfig, CleanupPipelinePlan, CleanupProfile, build_cleanup_pipeline, router


def test_facade_and_routes() -> None:
    plan = build_cleanup_pipeline(CleanupConfig(profile=CleanupProfile.FIELD_RECORDING))
    assert isinstance(plan, CleanupPipelinePlan)

    with tempfile.TemporaryDirectory() as tmp:
        os.environ["AUDIO_CLEANUP_DB_PATH"] = str(Path(tmp) / "cleanup_ext.db")
        import internal.engine as eng
        eng._default_store = None

        app = FastAPI()
        app.include_router(router)
        client = TestClient(app)

        assert client.get("/api/audio-cleanup/health").status_code == 200

        r_profiles = client.get("/api/audio-cleanup/profiles")
        assert r_profiles.status_code == 200
        assert "field_recording" in r_profiles.json()
        assert "voice_memo" in r_profiles.json()

        r_noise = client.post(
            "/api/audio-cleanup/analyze-noise",
            json={"rms_db_frames": [-48.0, -47.0, -20.0, -18.0, -17.0]},
        )
        assert r_noise.status_code == 200
        assert r_noise.json()["estimated_snr_db"] > 20.0

        r_rec = client.post(
            "/api/audio-cleanup/recommend",
            json={"rms_db_frames": [-45.0, -44.0, -18.0, -16.0], "low_latency": False},
        )
        assert r_rec.status_code == 200
        assert "plan" in r_rec.json()

        sr = 16000
        samples = [0.02 * math.sin(2 * math.pi * 60.0 * i / sr) for i in range(800)] + [
            0.35 * math.sin(2 * math.pi * 300.0 * i / sr) for i in range(800)
        ]
        r_proc = client.post(
            "/api/audio-cleanup/process",
            json={"samples": samples, "sample_rate_hz": sr},
        )
        assert r_proc.status_code == 200
        assert len(r_proc.json()["cleaned_samples"]) == len(samples)

        r_jobs = client.get("/api/audio-cleanup/jobs")
        assert r_jobs.status_code == 200
        assert len(r_jobs.json()) == 1

        eng._default_store = None


if __name__ == "__main__":
    test_facade_and_routes()
    print("OK external: audio-cleanup")
