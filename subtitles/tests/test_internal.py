"""Isolated internal unit tests for subtitles."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import (
    check_readability,
    group_karaoke_words,
    parse_srt,
    parse_vtt,
    serialize_srt,
    serialize_vtt,
)
from internal.models import WordTimestamp


def test_srt_vtt_roundtrip() -> None:
    srt = "1\n00:00:01,000 --> 00:00:03,500\nHello world\n\n2\n00:00:04,000 --> 00:00:06,000\nSecond line\n"
    cues = parse_srt(srt)
    assert len(cues) == 2
    assert cues[0].start_sec == 1.0
    vtt = serialize_vtt(cues)
    assert vtt.startswith("WEBVTT")
    cues2 = parse_vtt(vtt)
    assert len(cues2) == 2
    assert serialize_srt(cues2).startswith("1\n00:00:01,000")


def test_readability_and_karaoke_grouping() -> None:
    words = [
        WordTimestamp(word="Welcome", start_sec=0.0, end_sec=0.5),
        WordTimestamp(word="to", start_sec=0.5, end_sec=0.7),
        WordTimestamp(word="the", start_sec=0.7, end_sec=0.9),
        WordTimestamp(word="studio", start_sec=0.9, end_sec=1.5),
    ]
    cues = group_karaoke_words(words, max_chars=25, max_duration_sec=4.0)
    assert len(cues) == 1
    assert cues[0].text == "Welcome to the studio"
    split_cues = group_karaoke_words(words, max_chars=15, max_duration_sec=4.0)
    assert len(split_cues) == 2
    report = check_readability(cues)
    assert report.passed


if __name__ == "__main__":
    test_srt_vtt_roundtrip()
    test_readability_and_karaoke_grouping()
    print("OK internal: subtitles")
