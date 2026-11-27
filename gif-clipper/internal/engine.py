"""Core internal engine for gif-clipper."""

import shlex
from typing import Dict, List
from .models import GifCommandSpec, GifExportConfig, GifPreset

GIF_PRESETS: Dict[str, GifPreset] = {
    "slack_emoji": GifPreset(name="slack_emoji", width=128, fps=12, max_colors=64, dither="bayer"),
    "discord_sticker": GifPreset(name="discord_sticker", width=320, fps=15, max_colors=128, dither="sierra2_4a"),
    "social_clip": GifPreset(name="social_clip", width=480, fps=20, max_colors=256, dither="floyd_steinberg"),
}


def build_palette_gif_command(cfg: GifExportConfig) -> GifCommandSpec:
    """Build a palettegen + paletteuse FFmpeg command for high-quality GIF export."""
    estimated_frames = int(round(cfg.duration_sec * cfg.fps))
    warnings: List[str] = []
    if estimated_frames > 300:
        warnings.append(f"High frame count ({estimated_frames} frames) may produce a large GIF")
    if cfg.width > 720:
        warnings.append(f"Width {cfg.width}px is large for GIF; consider <= 720px")

    dither_part = f"dither={cfg.dither}"
    if cfg.dither == "bayer":
        dither_part += f":bayer_scale={cfg.bayer_scale}"

    filter_complex = (
        f"fps={cfg.fps},scale={cfg.width}:-1:flags=lanczos,split[s0][s1];"
        f"[s0]palettegen=max_colors={cfg.max_colors}:stats_mode=diff[p];"
        f"[s1][p]paletteuse={dither_part}"
    )

    args: List[str] = [
        "ffmpeg",
        "-y",
        "-ss",
        str(cfg.start_sec),
        "-t",
        str(cfg.duration_sec),
        "-i",
        cfg.input_path,
        "-filter_complex",
        filter_complex,
        "-loop",
        str(cfg.loop_count),
        cfg.output_path,
    ]
    return GifCommandSpec(
        filter_complex=filter_complex,
        args=args,
        command_str=" ".join(shlex.quote(a) for a in args),
        estimated_frames=estimated_frames,
        warnings=warnings,
    )
