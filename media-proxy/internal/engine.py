"""Core internal engine for media-proxy (aspect-preserving scaler, bitrate estimator, FFmpeg args)."""

from typing import Dict, List, Tuple
from .models import (
    FFmpegCommandSpec,
    ProxyPreset,
    ProxyProfilePlan,
    SourceMediaSpec,
)

_PRESET_CONFIG: Dict[ProxyPreset, dict] = {
    "mobile_480p": {
        "max_height": 480,
        "video_codec": "libx264",
        "audio_codec": "aac",
        "video_kbps": 1200,
        "audio_kbps": 96,
        "container": "mp4",
    },
    "edit_720p": {
        "max_height": 720,
        "video_codec": "libx264",
        "audio_codec": "aac",
        "video_kbps": 3500,
        "audio_kbps": 128,
        "container": "mp4",
    },
    "review_1080p": {
        "max_height": 1080,
        "video_codec": "libx264",
        "audio_codec": "aac",
        "video_kbps": 6500,
        "audio_kbps": 192,
        "container": "mp4",
    },
    "prores_proxy": {
        "max_height": 1080,
        "video_codec": "prores_ks",
        "audio_codec": "pcm_s16le",
        "video_kbps": 45000,
        "audio_kbps": 1536,
        "container": "mov",
    },
}


def compute_scaled_dimensions(src_w: int, src_h: int, max_height: int) -> Tuple[int, int]:
    """Compute even-aligned target dimensions preserving aspect ratio without upscaling."""
    target_h = min(src_h, max_height)
    target_h = max(2, target_h - (target_h % 2))
    scale = target_h / float(src_h)
    target_w = max(2, int(round(src_w * scale)))
    target_w -= target_w % 2
    return (target_w, target_h)


def plan_proxy_transcode(source: SourceMediaSpec, preset: ProxyPreset = "edit_720p") -> ProxyProfilePlan:
    """Calculate target proxy resolution, codecs, and estimated file size in MB."""
    cfg = _PRESET_CONFIG[preset]
    tw, th = compute_scaled_dimensions(source.width, source.height, cfg["max_height"])
    v_kbps = cfg["video_kbps"]
    a_kbps = cfg["audio_kbps"] if source.has_audio else 0
    total_kbps = v_kbps + a_kbps
    est_mb = round((total_kbps * 1000.0 / 8.0) * source.duration_sec / (1024.0 * 1024.0), 3)

    return ProxyProfilePlan(
        preset=preset,
        target_width=tw,
        target_height=th,
        video_codec=cfg["video_codec"],
        audio_codec=cfg["audio_codec"] if source.has_audio else "none",
        video_bitrate_kbps=v_kbps,
        audio_bitrate_kbps=a_kbps,
        container=cfg["container"],
        estimated_size_mb=est_mb,
    )


def build_ffmpeg_args(
    source: SourceMediaSpec,
    preset: ProxyPreset,
    input_path: str,
    output_path: str,
) -> FFmpegCommandSpec:
    """Build deterministic FFmpeg CLI arguments for a proxy transcode job."""
    plan = plan_proxy_transcode(source, preset)
    args: List[str] = [
        "-y",
        "-i",
        input_path,
        "-vf",
        f"scale={plan.target_width}:{plan.target_height}",
        "-c:v",
        plan.video_codec,
        "-b:v",
        f"{plan.video_bitrate_kbps}k",
    ]
    if plan.video_codec == "prores_ks":
        args.extend(["-profile:v", "0"])
    else:
        args.extend(["-preset", "fast", "-pix_fmt", "yuv420p", "-movflags", "+faststart"])

    if source.has_audio:
        args.extend(["-c:a", plan.audio_codec, "-b:a", f"{plan.audio_bitrate_kbps}k"])
    else:
        args.append("-an")

    args.append(output_path)
    return FFmpegCommandSpec(executable="ffmpeg", args=args, plan=plan)
