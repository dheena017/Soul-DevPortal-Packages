"""Isolated internal unit tests for screen-recorder."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import build_webm_to_mp4_remux, recommend_mediarecorder_profile
from internal.models import CaptureConstraints, RemuxRequest


def test_profile_and_remux() -> None:
    prof = recommend_mediarecorder_profile(
        CaptureConstraints(video_bitrate_kbps=4000, audio_bitrate_kbps=128, include_system_audio=True)
    )
    assert prof.mime_type == "video/webm;codecs=vp9,opus"
    assert prof.video_bits_per_second == 4_000_000
    assert prof.estimated_mb_per_min > 25.0

    remux = build_webm_to_mp4_remux(RemuxRequest(input_webm="raw.webm", output_mp4="out.mp4", faststart=True))
    assert "-fflags" in remux.args
    assert "+faststart" in remux.args
    assert remux.reencodes_video is True


if __name__ == "__main__":
    test_profile_and_remux()
    print("OK internal: screen-recorder")
