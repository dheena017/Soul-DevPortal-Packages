"""Isolated internal unit tests for video-editor."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import build_ffmpeg_trim_concat, format_timecode, parse_timecode, validate_edl
from internal.models import ClipItem, TimelineEDL, TrackSpec


def test_timecode_parsing() -> None:
    assert parse_timecode("00:01:02.500") == 62.5
    assert parse_timecode("00:00:01:15", fps=30.0) == 1.5
    assert format_timecode(62.5) == "00:01:02.500"


def test_edl_validation_and_ffmpeg() -> None:
    edl = TimelineEDL(
        fps=30.0,
        tracks=[TrackSpec(id="v1", kind="video"), TrackSpec(id="a1", kind="audio")],
        clips=[
            ClipItem(id="c1", source="a.mp4", track_id="v1", in_sec=1.0, out_sec=4.0, timeline_start_sec=0.0),
            ClipItem(id="c2", source="b.mp4", track_id="v1", in_sec=0.0, out_sec=2.0, timeline_start_sec=3.0),
            ClipItem(id="c3", source="bgm.wav", track_id="a1", in_sec=0.0, out_sec=5.0, timeline_start_sec=0.0, volume=0.8),
        ],
    )
    res = validate_edl(edl)
    assert res.valid, res.errors
    assert res.total_duration_sec == 5.0
    cmd = build_ffmpeg_trim_concat(edl, "out.mp4")
    assert "trim=start=1.0:end=4.0" in cmd.filter_complex
    assert "concat=n=2:v=1:a=0[vout]" in cmd.filter_complex
    assert "volume=0.8" in cmd.filter_complex


def test_overlap_detection() -> None:
    edl = TimelineEDL(
        tracks=[TrackSpec(id="v1", kind="video")],
        clips=[
            ClipItem(id="c1", source="a.mp4", track_id="v1", in_sec=0.0, out_sec=3.0, timeline_start_sec=0.0),
            ClipItem(id="c2", source="b.mp4", track_id="v1", in_sec=0.0, out_sec=2.0, timeline_start_sec=2.0),
        ],
    )
    res = validate_edl(edl)
    assert not res.valid
    assert any("Overlap" in e for e in res.errors)


if __name__ == "__main__":
    test_timecode_parsing()
    test_edl_validation_and_ffmpeg()
    test_overlap_detection()
    print("OK internal: video-editor")
