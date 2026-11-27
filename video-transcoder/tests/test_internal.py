"""Isolated internal unit tests for video-transcoder."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import build_transcode_command, generate_hls_abr_ladder, resolve_encoder
from internal.models import TranscodeProfile


def test_encoder_and_command() -> None:
    assert resolve_encoder("nvenc", "hevc") == "hevc_nvenc"
    spec = build_transcode_command(
        TranscodeProfile(input_path="in.mov", output_path="master.m3u8", hw_accel="nvenc", codec="h264", hls_segment_sec=6)
    )
    assert spec.encoder == "h264_nvenc"
    assert spec.is_hls is True
    assert "-hls_time" in spec.args
    assert "cuda" in spec.args


def test_abr_ladder() -> None:
    rungs = generate_hls_abr_ladder(720)
    assert [r.label for r in rungs] == ["720p", "480p", "360p"]


if __name__ == "__main__":
    test_encoder_and_command()
    test_abr_ladder()
    print("OK internal: video-transcoder")
