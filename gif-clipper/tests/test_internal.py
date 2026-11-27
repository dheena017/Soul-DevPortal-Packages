"""Isolated internal unit tests for gif-clipper."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import build_palette_gif_command
from internal.models import GifExportConfig


def test_build_palette_gif_command() -> None:
    spec = build_palette_gif_command(
        GifExportConfig(input_path="demo.mp4", duration_sec=4.0, fps=15, width=480, max_colors=128)
    )
    assert spec.estimated_frames == 60
    assert "palettegen=max_colors=128" in spec.filter_complex
    assert "paletteuse=dither=bayer:bayer_scale=3" in spec.filter_complex
    assert spec.warnings == []

    heavy = build_palette_gif_command(GifExportConfig(input_path="long.mp4", duration_sec=20.0, fps=25, width=1080))
    assert len(heavy.warnings) == 2


if __name__ == "__main__":
    test_build_palette_gif_command()
    print("OK internal: gif-clipper")
