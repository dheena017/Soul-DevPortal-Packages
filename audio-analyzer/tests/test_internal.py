"""Isolated internal unit tests for audio-analyzer."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import estimate_musical_key, estimate_tempo_and_beats, summarize_spectrum
from internal.models import BeatAnalysisRequest, SpectrumBin


def test_beat_estimation() -> None:
    # 120 BPM = 0.5s intervals
    req = BeatAnalysisRequest(onset_times_sec=[0.0, 0.5, 1.0, 1.5, 2.0, 2.5])
    res = estimate_tempo_and_beats(req)
    assert res.bpm == 120.0
    assert res.confidence == 1.0
    assert len(res.beat_times_sec) == 6


def test_key_and_spectrum() -> None:
    # Strong C major triad (C=0, E=4, G=7)
    c_major = [1.0, 0.05, 0.2, 0.05, 0.85, 0.2, 0.05, 0.9, 0.05, 0.2, 0.05, 0.1]
    key_res = estimate_musical_key(c_major)
    assert key_res.key == "C major"
    assert key_res.camelot_code == "8B"

    spec = summarize_spectrum([
        SpectrumBin(freq_hz=100.0, magnitude=0.2),
        SpectrumBin(freq_hz=1000.0, magnitude=1.0),
        SpectrumBin(freq_hz=4000.0, magnitude=0.1),
    ])
    assert spec.peak_freq_hz == 1000.0
    assert 900.0 < spec.spectral_centroid_hz < 1300.0


if __name__ == "__main__":
    test_beat_estimation()
    test_key_and_spectrum()
    print("OK internal: audio-analyzer")
