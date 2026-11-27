export type { PackageMeta } from '../../internal/core';

export interface BeatAnalysisRequest {
  onset_times_sec: number[];
  min_bpm?: number;
  max_bpm?: number;
}

export interface BeatGridResult {
  bpm: number;
  beat_interval_sec: number;
  confidence: number;
  beat_times_sec: number[];
}

export interface KeyEstimateResult {
  key: string;
  mode: 'major' | 'minor';
  correlation: number;
  camelot_code: string;
}

export interface SpectrumBin {
  freq_hz: number;
  magnitude: number;
}

export interface SpectralSummary {
  spectral_centroid_hz: number;
  spectral_rolloff_85_hz: number;
  spectral_flatness: number;
  peak_freq_hz: number;
}
