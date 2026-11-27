"""Isolated internal unit tests for media-info."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import compute_aspect_ratio, parse_ffprobe_json
from internal.models import FFprobePayload


def test_ffprobe_parser() -> None:
    assert compute_aspect_ratio(1920, 1080) == "16:9"
    assert compute_aspect_ratio(1080, 1920) == "9:16"

    payload = FFprobePayload(
        streams=[
            {
                "index": 0,
                "codec_type": "video",
                "codec_name": "h264",
                "profile": "High",
                "width": 1920,
                "height": 1080,
                "avg_frame_rate": "30000/1001",
                "pix_fmt": "yuv420p",
                "bit_rate": "4500000",
            },
            {
                "index": 1,
                "codec_type": "audio",
                "codec_name": "aac",
                "sample_rate": "48000",
                "channels": 2,
                "channel_layout": "stereo",
                "bit_rate": "192000",
            },
        ],
        format={
            "filename": "clip.mp4",
            "format_name": "mov,mp4,m4a,3gp,3g2,mj2",
            "duration": "12.500",
            "size": "7340032",
            "bit_rate": "4697620",
        },
    )
    report = parse_ffprobe_json(payload)
    assert report.duration_sec == 12.5
    assert len(report.video_streams) == 1
    assert report.video_streams[0].fps == 29.97
    assert report.video_streams[0].aspect_ratio == "16:9"
    assert report.audio_streams[0].sample_rate_hz == 48000


if __name__ == "__main__":
    test_ffprobe_parser()
    print("OK internal: media-info")
