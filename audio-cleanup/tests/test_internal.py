"""Isolated internal unit tests for audio-cleanup."""

import math
import sys
import tempfile
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import (
    CleanupJobStore,
    analyze_pcm_samples,
    build_cleanup_pipeline,
    estimate_noise_floor,
    list_cleanup_profiles,
    process_pcm_samples,
    recommend_cleanup_config,
)
from internal.models import CleanupConfig, CleanupProfile, PcmProcessRequest


def test_noise_floor_estimation() -> None:
    frames = [-54.0, -52.0, -50.0, -24.0, -18.0, -16.0, -15.0, -14.0]
    est = estimate_noise_floor(frames)
    assert est.estimated_snr_db >= 28.0
    assert est.recommended_profile == CleanupProfile.STUDIO_DIALOGUE

    noisy = [-35.0, -34.0, -33.0, -25.0, -24.0, -22.0]
    est_noisy = estimate_noise_floor(noisy)
    assert est_noisy.needs_deepfilternet is True
    assert est_noisy.recommended_profile == CleanupProfile.FIELD_RECORDING


def test_pipeline_plan_and_recommend() -> None:
    profiles = list_cleanup_profiles()
    assert "podcast_voice" in profiles
    assert "broadcast_stream" in profiles
    assert "voice_memo" in profiles

    plan = build_cleanup_pipeline(CleanupConfig(profile=CleanupProfile.PODCAST_VOICE))
    assert len(plan.stages) == 4
    assert "highpass=f=75.0" in plan.ffmpeg_pre_filter
    assert plan.estimated_latency_ms > 30.0

    rec = recommend_cleanup_config([-45.0, -44.0, -22.0, -20.0], low_latency=True)
    assert rec.config.profile == CleanupProfile.BROADCAST_STREAM
    assert rec.config.enable_deepfilternet is False


def test_pcm_cleanup_and_job_store() -> None:
    sr = 16000
    # 0.1s low-level hum/noise + DC offset, followed by 0.1s 440Hz speech-like tone
    quiet = [0.05 + 0.02 * math.sin(2 * math.pi * 60.0 * i / sr) for i in range(1600)]
    voice = [0.05 + 0.4 * math.sin(2 * math.pi * 440.0 * i / sr) for i in range(1600)]
    samples = quiet + voice

    metrics = analyze_pcm_samples(samples, sample_rate_hz=sr)
    assert abs(metrics.dc_offset - 0.05) < 0.01

    cfg = CleanupConfig(
        profile=CleanupProfile.VOICE_MEMO,
        sample_rate_hz=sr,
        enable_dehum_notch=True,
        target_rms_dbfs=-18.0,
    )
    result = process_pcm_samples(PcmProcessRequest(samples=samples, sample_rate_hz=sr, config=cfg))
    assert len(result.cleaned_samples) == len(samples)
    assert abs(result.after.dc_offset) < 0.005
    assert result.after.estimated_snr_db >= result.before.estimated_snr_db

    with tempfile.TemporaryDirectory() as tmp:
        store = CleanupJobStore(Path(tmp) / "cleanup.db")
        job = store.record_job(result)
        assert job.id == 1
        assert len(store.list_jobs()) == 1


if __name__ == "__main__":
    test_noise_floor_estimation()
    test_pipeline_plan_and_recommend()
    test_pcm_cleanup_and_job_store()
    print("OK internal: audio-cleanup")
