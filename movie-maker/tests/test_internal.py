"""Isolated internal unit tests for movie-maker."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import compile_render_plan, validate_storyboard
from internal.models import SceneLayer, SceneSpec, SceneTransition, Storyboard


def test_validate_and_compile_storyboard() -> None:
    board = Storyboard(
        title="Product Launch",
        fps=30,
        scenes=[
            SceneSpec(
                id="intro",
                duration_sec=5.0,
                layers=[SceneLayer(id="bg", kind="video", source="intro.mp4", start_sec=0.0, end_sec=5.0)],
                transition_out=SceneTransition(kind="crossfade", duration_sec=1.0),
            ),
            SceneSpec(
                id="outro",
                duration_sec=4.0,
                layers=[SceneLayer(id="title", kind="text", source="Launch Now", start_sec=0.5)],
            ),
        ],
    )
    val = validate_storyboard(board)
    assert val.valid, val.errors
    plan = compile_render_plan(board)
    assert plan.total_duration_sec == 8.0
    assert plan.total_frames == 240
    assert plan.scene_offsets[1].start_sec == 4.0
    assert "xfade=transition=fade" in plan.ffmpeg_filter_script


def test_duplicate_scene_id_fails_validation() -> None:
    board = Storyboard(
        title="Bad",
        scenes=[
            SceneSpec(id="s1", duration_sec=2.0),
            SceneSpec(id="s1", duration_sec=3.0),
        ],
    )
    val = validate_storyboard(board)
    assert not val.valid
    assert any("Duplicate scene id" in e for e in val.errors)


if __name__ == "__main__":
    test_validate_and_compile_storyboard()
    test_duplicate_scene_id_fails_validation()
    print("OK internal: movie-maker")
