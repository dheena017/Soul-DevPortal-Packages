"""Isolated internal unit tests for branch-video."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import advance_playback, find_paths_to_endings, validate_branch_graph
from internal.models import BranchGraph, ChoiceOption, PlaybackState, VideoNode


def _sample_graph() -> BranchGraph:
    return BranchGraph(
        graph_id="demo",
        start_node_id="intro",
        nodes=[
            VideoNode(
                node_id="intro",
                title="Intro",
                video_uri="intro.mp4",
                choices=[
                    ChoiceOption(choice_id="c1", label="Left", target_node_id="end_a", set_flag="took_left"),
                    ChoiceOption(choice_id="c2", label="Right", target_node_id="end_b"),
                ],
            ),
            VideoNode(node_id="end_a", title="Ending A", video_uri="a.mp4", is_terminal=True),
            VideoNode(node_id="end_b", title="Ending B", video_uri="b.mp4", is_terminal=True),
        ],
    )


def test_validate_and_paths() -> None:
    graph = _sample_graph()
    report = validate_branch_graph(graph)
    assert report.valid is True
    assert report.has_cycle is False
    paths = find_paths_to_endings(graph)
    assert len(paths) == 2


def test_advance_playback() -> None:
    graph = _sample_graph()
    state = PlaybackState(current_node_id="intro")
    next_state = advance_playback(graph, state, "c1")
    assert next_state.current_node_id == "end_a"
    assert next_state.is_ended is True
    assert next_state.flags.get("took_left") is True


if __name__ == "__main__":
    test_validate_and_paths()
    test_advance_playback()
    print("OK internal: branch-video")
