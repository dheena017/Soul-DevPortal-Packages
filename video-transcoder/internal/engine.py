"""Core internal engine for video-transcoder."""

import shlex
from typing import Dict, List, Tuple
from .models import (
    ABRLadderRung,
    HWAccelBackend,
    TranscodeCommandSpec,
    TranscodeProfile,
    VideoCodec,
)

_ENCODER_MAP: Dict[Tuple[HWAccelBackend, VideoCodec], str] = {
    ("nvenc", "h264"): "h264_nvenc",
    ("nvenc", "hevc"): "hevc_nvenc",
    ("nvenc", "av1"): "av1_nvenc",
    ("vaapi", "h264"): "h264_vaapi",
    ("vaapi", "hevc"): "hevc_vaapi",
    ("vaapi", "av1"): "av1_vaapi",
    ("videotoolbox", "h264"): "h264_videotoolbox",
    ("videotoolbox", "hevc"): "hevc_videotoolbox",
    ("cpu", "h264"): "libx264",
    ("cpu", "hevc"): "libx265",
    ("cpu", "av1"): "libsvtav1",
}

_STANDARD_LADDER: List[ABRLadderRung] = [
    ABRLadderRung(label="1080p", width=1920, height=1080, video_bitrate_kbps=5000, audio_bitrate_kbps=192),
    ABRLadderRung(label="720p", width=1280, height=720, video_bitrate_kbps=2800, audio_bitrate_kbps=128),
    ABRLadderRung(label="480p", width=854, height=480, video_bitrate_kbps=1400, audio_bitrate_kbps=128),
    ABRLadderRung(label="360p", width=640, height=360, video_bitrate_kbps=800, audio_bitrate_kbps=96),
]


def resolve_encoder(hw_accel: HWAccelBackend, codec: VideoCodec) -> str:
    """Resolve FFmpeg video encoder name for a hardware backend and codec."""
    encoder = _ENCODER_MAP.get((hw_accel, codec))
    if not encoder:
        raise ValueError(f"Unsupported codec '{codec}' on backend '{hw_accel}'")
    return encoder


def generate_hls_abr_ladder(source_height: int) -> List[ABRLadderRung]:
    """Generate adaptive bitrate HLS rungs <= source_height to avoid upscaling."""
    if source_height <= 0:
        raise ValueError("source_height must be positive")
    rungs = [r for r in _STANDARD_LADDER if r.height <= source_height]
    return rungs if rungs else [_STANDARD_LADDER[-1]]


def build_transcode_command(profile: TranscodeProfile) -> TranscodeCommandSpec:
    """Build an FFmpeg transcode command with optional HW acceleration and HLS segmentation."""
    encoder = resolve_encoder(profile.hw_accel, profile.codec)
    args: List[str] = ["ffmpeg", "-y"]

    if profile.hw_accel == "nvenc":
        args.extend(["-hwaccel", "cuda"])
    elif profile.hw_accel == "vaapi":
        args.extend(["-vaapi_device", "/dev/dri/renderD128"])
    elif profile.hw_accel == "videotoolbox":
        args.extend(["-hwaccel", "videotoolbox"])

    args.extend(["-i", profile.input_path, "-c:v", encoder])

    if profile.hw_accel == "nvenc":
        args.extend(["-cq", str(profile.quality_cq), "-preset", profile.preset])
    elif profile.hw_accel == "cpu":
        args.extend(["-crf", str(profile.quality_cq), "-preset", profile.preset])
    else:
        args.extend(["-q:v", str(profile.quality_cq)])

    args.extend(["-c:a", "aac", "-b:a", f"{profile.audio_bitrate_kbps}k"])

    is_hls = profile.hls_segment_sec is not None
    if is_hls:
        args.extend([
            "-f", "hls",
            "-hls_time", str(profile.hls_segment_sec),
            "-hls_playlist_type", "vod",
        ])
    else:
        args.extend(["-movflags", "+faststart"])

    args.append(profile.output_path)
    return TranscodeCommandSpec(
        encoder=encoder,
        hw_accel=profile.hw_accel,
        is_hls=is_hls,
        args=args,
        command_str=" ".join(shlex.quote(a) for a in args),
    )
