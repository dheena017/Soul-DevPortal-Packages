"""Isolated internal unit tests for text-video-edit."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import diff_transcript_to_edl
from internal.models import EDLAction, TranscriptEditRequest, WordToken


def test_diff_removes_filler_words() -> None:
    words = [
        WordToken(word="Hello", start_sec=0.0, end_sec=0.4),
        WordToken(word="um", start_sec=0.5, end_sec=0.9),
        WordToken(word="uh", start_sec=1.0, end_sec=1.4),
        WordToken(word="everyone", start_sec=1.5, end_sec=2.0),
        WordToken(word="today", start_sec=2.1, end_sec=2.6),
    ]
    req = TranscriptEditRequest(
        original_words=words,
        edited_text="Hello everyone today",
        padding_sec=0.0,
        min_gap_merge_sec=0.05,
    )
    plan = diff_transcript_to_edl(req)
    assert len(plan.kept_ranges) == 2
    assert plan.kept_ranges[0].start_sec == 0.0
    assert plan.kept_ranges[0].end_sec == 0.4
    assert plan.kept_ranges[1].start_sec == 1.5
    assert plan.kept_ranges[1].end_sec == 2.6
    assert any(e.action == EDLAction.CUT and "um" in e.text for e in plan.edl_entries)
    assert "between(t,0.000,0.400)+between(t,1.500,2.600)" in plan.ffmpeg_select_filter
    assert plan.time_saved_sec > 1.0


if __name__ == "__main__":
    test_diff_removes_filler_words()
    print("OK internal: text-video-edit")
