"""Core DSP beat-grid, Krumhansl-Schmuckler key, and spectral feature analyzer."""

import math
import statistics
from typing import List

from .models import (
    BeatAnalysisRequest,
    BeatGridResult,
    KeyEstimateResult,
    SpectralSummary,
    SpectrumBin,
)

# Krumhansl-Schmuckler pitch-class profiles (C..B)
_MAJOR_PROFILE = [6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88]
_MINOR_PROFILE = [6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17]
_PITCH_NAMES = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"]
_CAMELOT_MAJOR = ["8B", "3B", "10B", "5B", "12B", "7B", "2B", "9B", "4B", "11B", "6B", "1B"]
_CAMELOT_MINOR = ["5A", "12A", "7A", "2A", "9A", "4A", "11A", "6A", "1A", "8A", "3A", "10A"]


def _pearson_r(xs: List[float], ys: List[float]) -> float:
    n = len(xs)
    mean_x = sum(xs) / n
    mean_y = sum(ys) / n
    num = sum((x - mean_x) * (y - mean_y) for x, y in zip(xs, ys))
    den_x = math.sqrt(sum((x - mean_x) ** 2 for x in xs))
    den_y = math.sqrt(sum((y - mean_y) ** 2 for y in ys))
    if den_x == 0.0 or den_y == 0.0:
        return 0.0
    return num / (den_x * den_y)


def estimate_tempo_and_beats(req: BeatAnalysisRequest) -> BeatGridResult:
    """Estimate BPM from onset timestamps with octave folding and beat-grid synthesis."""
    onsets = sorted(req.onset_times_sec)
    iois = [onsets[i + 1] - onsets[i] for i in range(len(onsets) - 1) if onsets[i + 1] > onsets[i]]
    if not iois:
        raise ValueError("Onsets must contain at least two distinct timestamps")

    median_ioi = statistics.median(iois)
    raw_bpm = 60.0 / median_ioi
    while raw_bpm < req.min_bpm:
        raw_bpm *= 2.0
    while raw_bpm > req.max_bpm:
        raw_bpm /= 2.0

    bpm = round(raw_bpm, 2)
    beat_interval = 60.0 / bpm

    # Confidence based on IOI consistency around beat_interval (or integer multiples)
    residuals = [abs((ioi / beat_interval) - round(ioi / beat_interval)) for ioi in iois]
    mean_err = sum(residuals) / len(residuals)
    confidence = round(max(0.0, min(1.0, 1.0 - 2.0 * mean_err)), 3)

    t = onsets[0]
    end_t = onsets[-1]
    beats: List[float] = []
    while t <= end_t + 1e-6:
        beats.append(round(t, 4))
        t += beat_interval

    return BeatGridResult(
        bpm=bpm,
        beat_interval_sec=round(beat_interval, 4),
        confidence=confidence,
        beat_times_sec=beats,
    )


def estimate_musical_key(chroma_12: List[float]) -> KeyEstimateResult:
    """Estimate musical key & Camelot code using Krumhansl-Schmuckler profile correlation."""
    if len(chroma_12) != 12:
        raise ValueError("chroma_12 must have exactly 12 pitch-class energy bins")

    best_r = -2.0
    best_idx = 0
    best_mode = "major"

    for shift in range(12):
        rotated = chroma_12[shift:] + chroma_12[:shift]
        r_maj = _pearson_r(rotated, _MAJOR_PROFILE)
        if r_maj > best_r:
            best_r = r_maj
            best_idx = shift
            best_mode = "major"
        r_min = _pearson_r(rotated, _MINOR_PROFILE)
        if r_min > best_r:
            best_r = r_min
            best_idx = shift
            best_mode = "minor"

    camelot = _CAMELOT_MAJOR[best_idx] if best_mode == "major" else _CAMELOT_MINOR[best_idx]
    return KeyEstimateResult(
        key=f"{_PITCH_NAMES[best_idx]} {best_mode}",
        mode=best_mode,
        correlation=round(best_r, 4),
        camelot_code=camelot,
    )


def summarize_spectrum(bins: List[SpectrumBin]) -> SpectralSummary:
    """Compute spectral centroid, 85% rolloff, Wiener entropy flatness, and peak frequency."""
    if not bins:
        raise ValueError("Spectrum must contain at least one bin")
    ordered = sorted(bins, key=lambda b: b.freq_hz)
    total_mag = sum(b.magnitude for b in ordered)
    if total_mag <= 0.0:
        return SpectralSummary(
            spectral_centroid_hz=0.0,
            spectral_rolloff_85_hz=0.0,
            spectral_flatness=0.0,
            peak_freq_hz=0.0,
        )

    centroid = sum(b.freq_hz * b.magnitude for b in ordered) / total_mag
    threshold = 0.85 * total_mag
    cum = 0.0
    rolloff = ordered[-1].freq_hz
    for b in ordered:
        cum += b.magnitude
        if cum >= threshold:
            rolloff = b.freq_hz
            break

    eps = 1e-12
    log_mean = sum(math.log(max(b.magnitude, eps)) for b in ordered) / len(ordered)
    arith_mean = total_mag / len(ordered)
    flatness = math.exp(log_mean) / max(arith_mean, eps)
    peak_bin = max(ordered, key=lambda b: b.magnitude)

    return SpectralSummary(
        spectral_centroid_hz=round(centroid, 2),
        spectral_rolloff_85_hz=round(rolloff, 2),
        spectral_flatness=round(min(1.0, flatness), 4),
        peak_freq_hz=round(peak_bin.freq_hz, 2),
    )
