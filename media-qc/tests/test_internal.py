"""Isolated internal unit tests for media-qc."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import inspect_media_qc
from internal.models import MediaProbeInput


def test_passing_hd_video() -> None:
    report = inspect_media_qc(
        MediaProbeInput(
            asset_id="clip-1",
            media_type="video",
            width=1920,
            height=1080,
            fps=30.0,
            peak_lufs=-14.2,
            true_peak_db=-1.5,
            codec="h264",
        )
    )
    assert report.passed is True
    assert report.score == 100.0
    assert report.findings == []


def test_clipping_and_low_res_failures() -> None:
    report = inspect_media_qc(
        MediaProbeInput(
            asset_id="clip-bad",
            media_type="video",
            width=640,
            height=360,
            fps=15.0,
            peak_lufs=-6.0,
            true_peak_db=0.4,
            codec="wmv1",
        )
    )
    assert report.passed is False
    checks = {f.check for f in report.findings}
    assert {"resolution", "frame_rate", "true_peak", "loudness_lufs", "codec_allowlist"} == checks


if __name__ == "__main__":
    test_passing_hd_video()
    test_clipping_and_low_res_failures()
    print("OK internal: media-qc")
