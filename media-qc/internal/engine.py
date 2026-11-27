"""Core broadcast/streaming Media QC rule engine for media-qc."""

from typing import List
from .models import (
    MediaProbeInput,
    MediaQCHealthStatus,
    MediaQCReport,
    QCFinding,
    QCProfile,
)


def inspect_media_qc(probe: MediaProbeInput, profile: QCProfile | None = None) -> MediaQCReport:
    """Validate resolution, FPS, loudness (LUFS), true-peak clipping, and codec compliance."""
    prof = profile or QCProfile()
    findings: List[QCFinding] = []

    if probe.media_type in {"video", "image"}:
        if probe.width is None or probe.height is None:
            findings.append(QCFinding(check="resolution", severity="error", message="Missing width/height metadata."))
        elif probe.width < prof.min_width or probe.height < prof.min_height:
            findings.append(
                QCFinding(
                    check="resolution",
                    severity="error",
                    message=f"Resolution {probe.width}x{probe.height} below minimum {prof.min_width}x{prof.min_height}.",
                )
            )

    if probe.media_type == "video":
        if probe.fps is not None and probe.fps < prof.min_fps:
            findings.append(
                QCFinding(
                    check="frame_rate",
                    severity="warning",
                    message=f"Frame rate {probe.fps} fps below target {prof.min_fps} fps.",
                )
            )

    if probe.media_type in {"video", "audio"}:
        if probe.true_peak_db is not None and probe.true_peak_db > prof.max_true_peak_db:
            findings.append(
                QCFinding(
                    check="true_peak",
                    severity="error",
                    message=f"True peak {probe.true_peak_db} dBTP exceeds {prof.max_true_peak_db} dBTP ceiling.",
                )
            )
        if probe.peak_lufs is not None:
            diff = abs(probe.peak_lufs - prof.target_lufs)
            if diff > prof.lufs_tolerance:
                findings.append(
                    QCFinding(
                        check="loudness_lufs",
                        severity="warning",
                        message=f"Integrated loudness {probe.peak_lufs} LUFS outside {prof.target_lufs} +/- {prof.lufs_tolerance} LUFS.",
                    )
                )

    if probe.codec is not None:
        if probe.codec.lower() not in {c.lower() for c in prof.allowed_codecs}:
            findings.append(
                QCFinding(
                    check="codec_allowlist",
                    severity="error",
                    message=f"Codec '{probe.codec}' is not in allowed_codecs.",
                )
            )

    penalty = sum(25.0 if f.severity == "error" else 10.0 for f in findings)
    score = max(0.0, 100.0 - penalty)
    has_errors = any(f.severity == "error" for f in findings)
    return MediaQCReport(
        asset_id=probe.asset_id,
        passed=not has_errors,
        score=round(score, 1),
        findings=findings,
    )


def get_health() -> MediaQCHealthStatus:
    """Return service health metadata for media-qc."""
    return MediaQCHealthStatus()
