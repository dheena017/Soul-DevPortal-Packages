"""Isolated internal unit tests for podcast-studio."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import build_loudnorm_two_pass, export_chapters
from internal.models import (
    ChapterFormat,
    ChapterMarker,
    LoudnessMeasurements,
    LoudnessPreset,
    MasteringRequest,
)


def test_loudnorm_two_pass() -> None:
    req = MasteringRequest(
        input_path="ep1_raw.wav",
        output_path="ep1_master.mp3",
        preset=LoudnessPreset.PODCAST_STANDARD,
        measured=LoudnessMeasurements(
            input_i=-21.4,
            input_tp=-3.2,
            input_lra=6.8,
            input_thresh=-31.5,
            target_offset=0.4,
        ),
    )
    plan = build_loudnorm_two_pass(req)
    assert plan.target_lufs == -16.0
    assert plan.target_tp_db == -1.0
    assert plan.linear_mode is True
    assert "measured_I=-21.40" in plan.pass2_filter
    assert "linear=true" in plan.pass2_filter


def test_chapter_export() -> None:
    chapters = [
        ChapterMarker(title="Intro", start_sec=0.0),
        ChapterMarker(title="Main Topic", start_sec=45.5, end_sec=180.0),
    ]
    ff = export_chapters(chapters, ChapterFormat.FFMETADATA)
    assert ";FFMETADATA1" in ff.content
    assert "START=45500" in ff.content
    assert ff.chapter_count == 2

    vtt = export_chapters(chapters, ChapterFormat.WEBVTT)
    assert vtt.content.startswith("WEBVTT")


if __name__ == "__main__":
    test_loudnorm_two_pass()
    test_chapter_export()
    print("OK internal: podcast-studio")
