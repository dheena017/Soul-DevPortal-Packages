"""Isolated internal unit tests for audio-editor."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import (
    EFFECT_PRESETS,
    compute_waveform_peaks,
    detect_silence_regions,
    plan_edit_graph,
    validate_regions,
)
from internal.models import (
    EditGraphRequest,
    RegionSelection,
    SilenceDetectRequest,
    WaveformPeaksRequest,
)


def test_region_validation() -> None:
    ok = validate_regions(
        [RegionSelection(start_sec=0.0, end_sec=4.0, fade_in_sec=0.5, fade_out_sec=0.5)],
        source_duration_sec=10.0,
    )
    assert ok.valid is True
    assert ok.output_duration_sec == 4.0

    overlap = validate_regions(
        [
            RegionSelection(start_sec=0.0, end_sec=5.0),
            RegionSelection(start_sec=4.0, end_sec=8.0),
        ],
        source_duration_sec=10.0,
    )
    assert overlap.valid is False
    assert len(overlap.errors) == 1


def test_dsp_compilation_and_presets() -> None:
    assert "podcast_clean" in EFFECT_PRESETS
    assert "lofi_warm" in EFFECT_PRESETS

    req = EditGraphRequest(
        source_duration_sec=12.0,
        regions=[
            RegionSelection(start_sec=1.0, end_sec=5.0, fade_in_sec=0.2),
            RegionSelection(start_sec=6.0, end_sec=10.0, fade_out_sec=0.3),
        ],
        dsp_chain=EFFECT_PRESETS["radio_punch"],
    )
    plan = plan_edit_graph(req)
    assert plan.valid is True
    assert plan.output_duration_sec == 8.0
    assert "highpass=f=100.0" in plan.ffmpeg_af_chain
    assert "acompressor=" in plan.ffmpeg_af_chain
    assert "concat=n=2:v=0:a=1[joined]" in plan.ffmpeg_filter_complex
    assert "ffmpeg" in plan.ffmpeg_command_args
    assert plan.estimated_peak_gain_db == 3.0
    assert plan.estimated_output_bytes > 0

    podcast_plan = plan_edit_graph(
        EditGraphRequest(source_duration_sec=5.0, dsp_chain=EFFECT_PRESETS["podcast_clean"])
    )
    assert "agate=" in podcast_plan.ffmpeg_af_chain
    assert "loudnorm=" in podcast_plan.ffmpeg_af_chain


def test_waveform_peaks_and_silence_detection() -> None:
    samples = [0.0] * 100 + [0.5, -0.5, 1.0, -0.25] * 25 + [0.0] * 100
    peaks = compute_waveform_peaks(WaveformPeaksRequest(samples=samples, num_buckets=10))
    assert peaks.num_buckets == 10
    assert peaks.clipped_samples == 25
    assert peaks.peak_dbfs == 0.0

    silence = detect_silence_regions(
        SilenceDetectRequest(
            samples=samples,
            sample_rate_hz=100,
            threshold_db=-40.0,
            min_silence_sec=0.5,
            padding_sec=0.05,
        )
    )
    assert silence.source_duration_sec == 3.0
    assert len(silence.silent_regions) == 2
    assert len(silence.keep_regions) == 1


if __name__ == "__main__":
    test_region_validation()
    test_dsp_compilation_and_presets()
    test_waveform_peaks_and_silence_detection()
    print("OK internal: audio-editor")
