"""Core noise-floor estimation, DSP cleanup, SQLite WAL job log, and pipeline planner for audio-cleanup."""

import math
import os
import sqlite3
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List, Optional

from .models import (
    AudioCleanupHealthStatus,
    AudioMetrics,
    CleanupConfig,
    CleanupJobRecord,
    CleanupPipelinePlan,
    CleanupProfile,
    CleanupRecommendation,
    CleanupStage,
    NoiseFloorEstimate,
    PcmProcessRequest,
    PcmProcessResult,
)

PROFILE_DEFAULTS: Dict[CleanupProfile, CleanupConfig] = {
    CleanupProfile.PODCAST_VOICE: CleanupConfig(
        profile=CleanupProfile.PODCAST_VOICE,
        enable_rnnoise_prepass=True,
        enable_deepfilternet=True,
        attenuation_limit_db=18.0,
        highpass_cutoff_hz=80.0,
        deesser_strength=0.4,
    ),
    CleanupProfile.STUDIO_DIALOGUE: CleanupConfig(
        profile=CleanupProfile.STUDIO_DIALOGUE,
        enable_rnnoise_prepass=False,
        enable_deepfilternet=True,
        attenuation_limit_db=10.0,
        highpass_cutoff_hz=65.0,
        deesser_strength=0.25,
    ),
    CleanupProfile.FIELD_RECORDING: CleanupConfig(
        profile=CleanupProfile.FIELD_RECORDING,
        enable_rnnoise_prepass=True,
        enable_deepfilternet=True,
        attenuation_limit_db=28.0,
        highpass_cutoff_hz=110.0,
        deesser_strength=0.3,
    ),
    CleanupProfile.AGGRESSIVE_DENOISE: CleanupConfig(
        profile=CleanupProfile.AGGRESSIVE_DENOISE,
        enable_rnnoise_prepass=True,
        enable_deepfilternet=True,
        attenuation_limit_db=36.0,
        highpass_cutoff_hz=120.0,
        deesser_strength=0.5,
    ),
    CleanupProfile.BROADCAST_STREAM: CleanupConfig(
        profile=CleanupProfile.BROADCAST_STREAM,
        enable_rnnoise_prepass=True,
        enable_deepfilternet=False,
        attenuation_limit_db=14.0,
        highpass_cutoff_hz=85.0,
        deesser_strength=0.3,
    ),
    CleanupProfile.VOICE_MEMO: CleanupConfig(
        profile=CleanupProfile.VOICE_MEMO,
        enable_rnnoise_prepass=True,
        enable_deepfilternet=True,
        attenuation_limit_db=24.0,
        highpass_cutoff_hz=100.0,
        deesser_strength=0.35,
        enable_dehum_notch=True,
        target_rms_dbfs=-16.0,
    ),
}


def list_cleanup_profiles() -> Dict[str, CleanupConfig]:
    return {k.value: v for k, v in PROFILE_DEFAULTS.items()}


def _amp_to_dbfs(amp: float, floor_db: float = -96.0) -> float:
    if amp <= 1e-9:
        return floor_db
    return max(floor_db, 20.0 * math.log10(amp))


def _dbfs_to_amp(db: float) -> float:
    return 10.0 ** (db / 20.0)


def estimate_noise_floor(rms_db_frames: List[float]) -> NoiseFloorEstimate:
    """Estimate noise floor (15th percentile) and speech RMS (85th percentile) from frame dBFS."""
    if not rms_db_frames:
        raise ValueError("rms_db_frames must contain at least one frame measurement")
    ordered = sorted(rms_db_frames)
    n = len(ordered)
    noise_floor = ordered[max(0, int(0.15 * (n - 1)))]
    speech_rms = ordered[min(n - 1, int(0.85 * (n - 1)))]
    snr_db = max(0.0, round(speech_rms - noise_floor, 2))

    if snr_db >= 28.0:
        profile = CleanupProfile.STUDIO_DIALOGUE
        atten = 10.0
        needs_df = False
    elif snr_db >= 18.0:
        profile = CleanupProfile.PODCAST_VOICE
        atten = 18.0
        needs_df = True
    elif snr_db >= 10.0:
        profile = CleanupProfile.FIELD_RECORDING
        atten = 28.0
        needs_df = True
    else:
        profile = CleanupProfile.AGGRESSIVE_DENOISE
        atten = 36.0
        needs_df = True

    return NoiseFloorEstimate(
        noise_floor_dbfs=round(noise_floor, 2),
        speech_rms_dbfs=round(speech_rms, 2),
        estimated_snr_db=snr_db,
        recommended_profile=profile,
        recommended_attenuation_db=atten,
        needs_deepfilternet=needs_df,
    )


def build_cleanup_pipeline(config: CleanupConfig) -> CleanupPipelinePlan:
    """Build an ordered vocal cleanup pipeline (HPF -> Notch -> RNNoise -> DeepFilterNet -> De-esser -> Norm)."""
    stages: List[CleanupStage] = [
        CleanupStage(
            name="dc_and_rumble_filter",
            engine="ffmpeg_highpass",
            params={"cutoff_hz": config.highpass_cutoff_hz, "poles": 2},
        )
    ]
    latency_ms = 2.0
    ff_filters = [f"highpass=f={config.highpass_cutoff_hz:.1f}"]

    if config.enable_dehum_notch:
        stages.append(
            CleanupStage(
                name="mains_hum_notch",
                engine="ffmpeg_bandreject",
                params={"frequency_hz": config.hum_freq_hz, "q_factor": 8.0},
            )
        )
        ff_filters.append(f"bandreject=f={config.hum_freq_hz:.1f}:t=q:w=8.0")
        latency_ms += 1.0

    if config.enable_rnnoise_prepass:
        stages.append(
            CleanupStage(
                name="rnnoise_wasm_gate",
                engine="rnnoise",
                params={"vad_threshold": 0.45, "sample_rate_hz": 48000},
            )
        )
        latency_ms += 10.0

    if config.enable_deepfilternet:
        stages.append(
            CleanupStage(
                name="deepfilternet_spectral_denoise",
                engine="deepfilternet",
                params={
                    "attenuation_limit_db": config.attenuation_limit_db,
                    "post_filter": True,
                },
            )
        )
        latency_ms += 20.0

    if config.deesser_strength > 0.0:
        stages.append(
            CleanupStage(
                name="sibilance_deesser",
                engine="ffmpeg_deesser",
                params={"intensity": config.deesser_strength, "max_deessing": 0.5},
            )
        )
        ff_filters.append(f"deesser=i={config.deesser_strength:.2f}:m=0.50")
        latency_ms += 1.5

    if config.target_rms_dbfs is not None:
        stages.append(
            CleanupStage(
                name="loudness_normalizer",
                engine="ffmpeg_loudnorm",
                params={"target_rms_dbfs": config.target_rms_dbfs, "peak_ceiling_dbfs": -1.0},
            )
        )
        ff_filters.append("alimiter=limit=0.891")
        latency_ms += 2.0

    return CleanupPipelinePlan(
        profile=config.profile,
        sample_rate_hz=config.sample_rate_hz,
        stages=stages,
        ffmpeg_pre_filter=",".join(ff_filters),
        estimated_latency_ms=round(latency_ms, 2),
    )


def recommend_cleanup_config(
    rms_db_frames: List[float],
    low_latency: bool = False,
    sample_rate_hz: int = 48000,
) -> CleanupRecommendation:
    """Analyze RMS frames and return a tuned CleanupConfig and pipeline plan."""
    est = estimate_noise_floor(rms_db_frames)
    if low_latency:
        base = PROFILE_DEFAULTS[CleanupProfile.BROADCAST_STREAM]
    else:
        base = PROFILE_DEFAULTS[est.recommended_profile]
    cfg = base.model_copy(
        update={
            "sample_rate_hz": sample_rate_hz,
            "attenuation_limit_db": min(40.0, max(3.0, est.recommended_attenuation_db)),
            "enable_deepfilternet": False if low_latency else est.needs_deepfilternet,
        }
    )
    return CleanupRecommendation(
        estimate=est,
        config=cfg,
        plan=build_cleanup_pipeline(cfg),
    )


def _frame_rms_db(samples: List[float], frame_size: int) -> List[float]:
    frames: List[float] = []
    for i in range(0, len(samples), frame_size):
        chunk = samples[i : i + frame_size]
        if not chunk:
            continue
        rms = math.sqrt(sum(s * s for s in chunk) / len(chunk))
        frames.append(_amp_to_dbfs(rms))
    return frames or [-96.0]


def analyze_pcm_samples(samples: List[float], sample_rate_hz: int = 48000) -> AudioMetrics:
    """Compute RMS, peak, DC offset, clipping, and noise floor metrics for mono float PCM [-1, 1]."""
    if not samples:
        raise ValueError("samples must not be empty")
    n = len(samples)
    dc = sum(samples) / n
    rms = math.sqrt(sum(s * s for s in samples) / n)
    peak = max(abs(s) for s in samples)
    clipped = sum(1 for s in samples if abs(s) >= 0.999)
    frame_size = max(128, int(sample_rate_hz * 0.02))  # 20ms frames
    est = estimate_noise_floor(_frame_rms_db(samples, frame_size))
    return AudioMetrics(
        sample_rate_hz=sample_rate_hz,
        duration_sec=round(n / float(sample_rate_hz), 4),
        rms_dbfs=round(_amp_to_dbfs(rms), 2),
        peak_dbfs=round(_amp_to_dbfs(peak), 2),
        noise_floor_dbfs=est.noise_floor_dbfs,
        estimated_snr_db=est.estimated_snr_db,
        dc_offset=round(dc, 6),
        clipped_samples=clipped,
    )


def _apply_highpass(samples: List[float], sample_rate_hz: int, cutoff_hz: float) -> List[float]:
    """1st-order RC high-pass filter to remove DC offset and low-frequency rumble."""
    dt = 1.0 / float(sample_rate_hz)
    rc = 1.0 / (2.0 * math.pi * cutoff_hz)
    alpha = rc / (rc + dt)
    out = [0.0] * len(samples)
    prev_x = samples[0]
    prev_y = 0.0
    for i, x in enumerate(samples):
        y = alpha * (prev_y + x - prev_x)
        out[i] = y
        prev_x = x
        prev_y = y
    return out


def _apply_notch(samples: List[float], sample_rate_hz: int, freq_hz: float, q: float = 8.0) -> List[float]:
    """2nd-order biquad notch filter for 50/60 Hz mains hum suppression."""
    w0 = 2.0 * math.pi * freq_hz / float(sample_rate_hz)
    alpha = math.sin(w0) / (2.0 * q)
    cos_w0 = math.cos(w0)
    a0 = 1.0 + alpha
    b0 = 1.0 / a0
    b1 = (-2.0 * cos_w0) / a0
    b2 = 1.0 / a0
    a1 = (-2.0 * cos_w0) / a0
    a2 = (1.0 - alpha) / a0

    out = [0.0] * len(samples)
    x1 = x2 = y1 = y2 = 0.0
    for i, x0 in enumerate(samples):
        y0 = b0 * x0 + b1 * x1 + b2 * x2 - a1 * y1 - a2 * y2
        out[i] = y0
        x2, x1 = x1, x0
        y2, y1 = y1, y0
    return out


def _apply_soft_noise_gate(
    samples: List[float],
    sample_rate_hz: int,
    noise_floor_dbfs: float,
    attenuation_limit_db: float,
) -> List[float]:
    """Frame-smoothed downward expander attenuating sub-threshold noise frames."""
    frame_size = max(128, int(sample_rate_hz * 0.02))
    threshold_db = noise_floor_dbfs + 4.0
    min_gain = _dbfs_to_amp(-attenuation_limit_db)
    out = list(samples)
    smoothed_gain = 1.0

    for start in range(0, len(samples), frame_size):
        end = min(len(samples), start + frame_size)
        chunk = samples[start:end]
        rms = math.sqrt(sum(s * s for s in chunk) / len(chunk))
        db = _amp_to_dbfs(rms)
        if db < threshold_db:
            ratio = max(0.0, (threshold_db - db) / 12.0)
            target_gain = max(min_gain, 1.0 - min(1.0, ratio) * (1.0 - min_gain))
        else:
            target_gain = 1.0
        for idx in range(start, end):
            smoothed_gain = 0.92 * smoothed_gain + 0.08 * target_gain
            out[idx] = samples[idx] * smoothed_gain
    return out


def process_pcm_samples(req: PcmProcessRequest) -> PcmProcessResult:
    """Clean mono float PCM samples using highpass, optional hum notch, noise gate, and limiter."""
    before = analyze_pcm_samples(req.samples, req.sample_rate_hz)
    if req.config is not None:
        cfg = req.config
    else:
        frame_size = max(128, int(req.sample_rate_hz * 0.02))
        cfg = recommend_cleanup_config(
            _frame_rms_db(req.samples, frame_size),
            sample_rate_hz=req.sample_rate_hz,
        ).config

    # 1. DC offset removal
    mean_dc = sum(req.samples) / len(req.samples)
    buf = [s - mean_dc for s in req.samples]

    # 2. High-pass rumble filter
    buf = _apply_highpass(buf, req.sample_rate_hz, cfg.highpass_cutoff_hz)

    # 3. Optional mains hum notch
    if cfg.enable_dehum_notch:
        buf = _apply_notch(buf, req.sample_rate_hz, cfg.hum_freq_hz)

    # 4. Adaptive noise gate
    buf = _apply_soft_noise_gate(
        buf,
        req.sample_rate_hz,
        before.noise_floor_dbfs,
        cfg.attenuation_limit_db,
    )

    # 5. Optional RMS loudness normalization + -1 dBFS peak limiter
    if cfg.target_rms_dbfs is not None:
        cur_rms = math.sqrt(sum(s * s for s in buf) / len(buf))
        cur_db = _amp_to_dbfs(cur_rms)
        gain = min(10.0, _dbfs_to_amp(cfg.target_rms_dbfs - cur_db))
        buf = [s * gain for s in buf]

    ceiling = _dbfs_to_amp(-1.0)
    buf = [round(max(-ceiling, min(ceiling, s)), 6) for s in buf]

    after = analyze_pcm_samples(buf, req.sample_rate_hz)
    snr_gain = round(after.estimated_snr_db - before.estimated_snr_db, 2)
    return PcmProcessResult(
        cleaned_samples=buf,
        profile_used=cfg.profile,
        before=before,
        after=after,
        snr_gain_db=snr_gain,
    )


class CleanupJobStore:
    """SQLite WAL store recording audio cleanup runs and SNR improvements."""

    def __init__(self, db_path: str | Path | None = None) -> None:
        if db_path is None:
            db_path = Path(tempfile.gettempdir()) / "soul_devportal_audio_cleanup.db"
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_schema()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(str(self.db_path), isolation_level=None, timeout=10.0)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA journal_mode=WAL;")
        conn.execute("PRAGMA synchronous=NORMAL;")
        return conn

    def _init_schema(self) -> None:
        conn = self._connect()
        try:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS cleanup_jobs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    profile TEXT NOT NULL,
                    sample_rate_hz INTEGER NOT NULL,
                    duration_sec REAL NOT NULL,
                    before_snr_db REAL NOT NULL,
                    after_snr_db REAL NOT NULL,
                    snr_gain_db REAL NOT NULL,
                    created_at TEXT NOT NULL
                );
                """
            )
        finally:
            conn.close()

    def record_job(self, result: PcmProcessResult) -> CleanupJobRecord:
        now = datetime.now(timezone.utc).isoformat()
        conn = self._connect()
        try:
            cur = conn.execute(
                """
                INSERT INTO cleanup_jobs (
                    profile, sample_rate_hz, duration_sec,
                    before_snr_db, after_snr_db, snr_gain_db, created_at
                )
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    result.profile_used.value,
                    result.after.sample_rate_hz,
                    result.after.duration_sec,
                    result.before.estimated_snr_db,
                    result.after.estimated_snr_db,
                    result.snr_gain_db,
                    now,
                ),
            )
            return CleanupJobRecord(
                id=int(cur.lastrowid),
                profile=result.profile_used.value,
                sample_rate_hz=result.after.sample_rate_hz,
                duration_sec=result.after.duration_sec,
                before_snr_db=result.before.estimated_snr_db,
                after_snr_db=result.after.estimated_snr_db,
                snr_gain_db=result.snr_gain_db,
                created_at=now,
            )
        finally:
            conn.close()

    def list_jobs(self, limit: int = 50) -> List[CleanupJobRecord]:
        conn = self._connect()
        try:
            rows = conn.execute(
                "SELECT * FROM cleanup_jobs ORDER BY id DESC LIMIT ?",
                (limit,),
            ).fetchall()
            return [CleanupJobRecord(**dict(r)) for r in rows]
        finally:
            conn.close()


_default_store: Optional[CleanupJobStore] = None


def get_default_job_store() -> CleanupJobStore:
    global _default_store
    if _default_store is None:
        db_override = os.environ.get("AUDIO_CLEANUP_DB_PATH")
        _default_store = CleanupJobStore(db_override)
    return _default_store


def get_health() -> AudioCleanupHealthStatus:
    """Return service health metadata for audio-cleanup."""
    return AudioCleanupHealthStatus()
