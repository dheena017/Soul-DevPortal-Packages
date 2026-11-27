"""Isolated internal unit tests for color-luts."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import build_color_grade_filter, parse_cube_lut
from internal.models import ColorGradeConfig


def test_parse_cube_lut() -> None:
    cube = 'TITLE "Teal Orange"\nLUT_3D_SIZE 2\n' + "\n".join(
        f"{r} {g} {b}" for b in (0.0, 1.0) for g in (0.0, 1.0) for r in (0.0, 1.0)
    )
    meta = parse_cube_lut(cube)
    assert meta.valid, meta.errors
    assert meta.title == "Teal Orange"
    assert meta.lut_3d_size == 2
    assert meta.entry_count == 8


def test_build_color_grade_filter() -> None:
    res = build_color_grade_filter(
        ColorGradeConfig(exposure=0.6, contrast=1.2, saturation=1.1, lut_path="film.cube", tone_map="aces")
    )
    assert "eq=brightness=0.2:contrast=1.200:saturation=1.100" in res.ffmpeg_filter
    assert "lut3d=file='film.cube'" in res.ffmpeg_filter
    assert "tonemap=aces" in res.ffmpeg_filter


if __name__ == "__main__":
    test_parse_cube_lut()
    test_build_color_grade_filter()
    print("OK internal: color-luts")
