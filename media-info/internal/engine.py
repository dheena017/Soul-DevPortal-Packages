"""Core ffprobe JSON stream parser and aspect-ratio calculator for media-info."""

import math
from typing import List, Optional

from .models import (
    AudioStreamSummary,
    FFprobePayload,
    MediaInfoReport,
    VideoStreamSummary,
)


def compute_aspect_ratio(width: int, height: int) -> str:
    """Compute simplified integer aspect ratio (e.g., 1920x1080 -> '16:9')."""
    if width <= 0 or height <= 0:
        return "0:0"
    divisor = math.gcd(width, height)
    return f"{width // divisor}:{height // divisor}"


def _parse_rational_fps(rate_str: Optional[str]) -> float:
    if not rate_str or rate_str == "0/0":
        return 0.0
    if "/" in rate_str:
        num_s, den_s = rate_str.split("/", 1)
        num, den = float(num_s), float(den_s)
        return round(num / den, 3) if den != 0.0 else 0.0
    return round(float(rate_str), 3)


def _to_kbps(raw_bps: object) -> Optional[float]:
    if raw_bps is None:
        return None
    try:
        return round(float(raw_bps) / 1000.0, 2)
    except (TypeError, ValueError):
        return None


def parse_ffprobe_json(payload: FFprobePayload) -> MediaInfoReport:
    """Parse raw ffprobe JSON output into typed video/audio stream summaries."""
    fmt = payload.format
    video_streams: List[VideoStreamSummary] = []
    audio_streams: List[AudioStreamSummary] = []

    for idx, s in enumerate(payload.streams):
        ctype = s.get("codec_type")
        stream_idx = int(s.get("index", idx))
        if ctype == "video":
            w = int(s.get("width", 0))
            h = int(s.get("height", 0))
            fps = _parse_rational_fps(s.get("avg_frame_rate") or s.get("r_frame_rate"))
            dar = s.get("display_aspect_ratio")
            aspect = str(dar) if dar and dar != "0:1" else compute_aspect_ratio(w, h)
            video_streams.append(
                VideoStreamSummary(
                    index=stream_idx,
                    codec_name=str(s.get("codec_name", "unknown")),
                    profile=s.get("profile"),
                    width=w,
                    height=h,
                    aspect_ratio=aspect,
                    fps=fps,
                    pix_fmt=s.get("pix_fmt"),
                    bitrate_kbps=_to_kbps(s.get("bit_rate")),
                )
            )
        elif ctype == "audio":
            audio_streams.append(
                AudioStreamSummary(
                    index=stream_idx,
                    codec_name=str(s.get("codec_name", "unknown")),
                    sample_rate_hz=int(s.get("sample_rate", 0)),
                    channels=int(s.get("channels", 0)),
                    channel_layout=s.get("channel_layout"),
                    bitrate_kbps=_to_kbps(s.get("bit_rate")),
                )
            )

    duration_sec = round(float(fmt.get("duration", 0.0) or 0.0), 3)
    size_bytes = int(fmt.get("size", 0) or 0)
    overall_kbps = _to_kbps(fmt.get("bit_rate")) or 0.0

    return MediaInfoReport(
        filename=fmt.get("filename"),
        format_name=str(fmt.get("format_name", "unknown")),
        duration_sec=duration_sec,
        size_bytes=size_bytes,
        overall_bitrate_kbps=overall_kbps,
        video_streams=video_streams,
        audio_streams=audio_streams,
    )
