"""Isolated internal unit tests for code-video."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import build_code_timeline, compute_code_diff
from internal.models import CodeSlideSpec


def test_compute_code_diff() -> None:
    diff = compute_code_diff("x = 1\ny = 2", "x = 1\ny = 3\nz = 4")
    assert diff.unchanged_lines == 1
    assert diff.removed_lines == 1
    assert diff.added_lines == 2


def test_build_code_timeline() -> None:
    slides = [
        CodeSlideSpec(title="Step 1", code="def hi():\n    pass", hold_sec=1.0),
        CodeSlideSpec(title="Step 2", code="def hi():\n    return 42", hold_sec=1.0),
    ]
    tl = build_code_timeline(slides, chars_per_sec=20.0)
    assert len(tl.steps) == 2
    assert tl.steps[1].highlighted_lines == [2]
    assert tl.total_duration_sec > 2.0


if __name__ == "__main__":
    test_compute_code_diff()
    test_build_code_timeline()
    print("OK internal: code-video")
