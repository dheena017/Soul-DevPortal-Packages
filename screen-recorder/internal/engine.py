"""Core internal engine for screen-recorder."""

import shlex
from typing import List
from .models import (
    CaptureConstraints,
    MediaRecorderProfile,
    RemuxCommandSpec,
    RemuxRequest,
)


def recommend_mediarecorder_profile(constraints: CaptureConstraints) -> MediaRecorderProfile:
    """Build a browser MediaRecorder mimeType & bitrate profile from capture constraints."""
    has_audio = constraints.include_system_audio or constraints.include_mic
    codec_map = {
        "vp9": "vp9,opus" if has_audio else "vp9",
        "vp8": "vp8,opus" if has_audio else "vp8",
        "av1": "av01.0.04M.08,opus" if has_audio else "av01.0.04M.08",
        "h264": "avc1.42E01E,mp4a.40.2" if has_audio else "avc1.42E01E",
    }
    container = "video/mp4" if constraints.preferred_codec == "h264" else "video/webm"
    mime_type = f"{container};codecs={codec_map[constraints.preferred_codec]}"

    v_bps = constraints.video_bitrate_kbps * 1000
    a_bps = (constraints.audio_bitrate_kbps * 1000) if has_audio else 0
    mb_per_min = round(((v_bps + a_bps) * 60) / (8 * 1024 * 1024), 2)

    return MediaRecorderProfile(
        mime_type=mime_type,
        video_bits_per_second=v_bps,
        audio_bits_per_second=a_bps,
        estimated_mb_per_min=mb_per_min,
        timeslice_ms=1000,
    )


def build_webm_to_mp4_remux(req: RemuxRequest) -> RemuxCommandSpec:
    """Build an FFmpeg command to remux/transcode browser-recorded WebM to CFR MP4."""
    args: List[str] = ["ffmpeg", "-y", "-fflags", "+genpts", "-i", req.input_webm]
    if req.video_codec == "copy":
        args.extend(["-c:v", "copy"])
    else:
        args.extend(["-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-r", str(req.target_fps), "-pix_fmt", "yuv420p"])

    if req.audio_codec == "copy":
        args.extend(["-c:a", "copy"])
    else:
        args.extend(["-c:a", "aac", "-b:a", "192k"])

    if req.faststart:
        args.extend(["-movflags", "+faststart"])
    args.append(req.output_mp4)

    return RemuxCommandSpec(
        args=args,
        command_str=" ".join(shlex.quote(a) for a in args),
        reencodes_video=(req.video_codec != "copy"),
    )
