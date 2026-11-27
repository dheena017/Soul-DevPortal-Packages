export type { PackageMeta } from '../../internal/core';

export type EffectType =
  | 'gain'
  | 'highpass'
  | 'lowpass'
  | 'bandpass'
  | 'compressor'
  | 'limiter'
  | 'noise_gate'
  | 'normalize'
  | 'reverb'
  | 'delay';

export interface DSPNode {
  id: string;
  effect: EffectType;
  enabled?: boolean;
  params: Record<string, number>;
}

export interface RegionSelection {
  start_sec: number;
  end_sec: number;
  fade_in_sec?: number;
  fade_out_sec?: number;
}

export interface EditGraphRequest {
  source_duration_sec: number;
  sample_rate_hz?: number;
  channels?: number;
  regions?: RegionSelection[];
  dsp_chain?: DSPNode[];
  output_format?: string;
  input_path?: string;
  output_path?: string | null;
}

export interface RegionValidationResult {
  valid: boolean;
  output_duration_sec: number;
  errors: string[];
}

export interface EditGraphPlan {
  valid: boolean;
  output_duration_sec: number;
  ffmpeg_af_chain: string;
  ffmpeg_filter_complex: string;
  ffmpeg_command_args: string[];
  pedalboard_stages: Array<Record<string, unknown>>;
  estimated_peak_gain_db: number;
  estimated_output_bytes: number;
  errors: string[];
}

export interface WaveformPeaksRequest {
  samples: number[];
  num_buckets?: number;
}

export interface WaveformPeaksResult {
  num_buckets: number;
  peaks_min: number[];
  peaks_max: number[];
  rms_buckets: number[];
  peak_dbfs: number;
  rms_dbfs: number;
  clipped_samples: number;
}

export interface SilenceDetectRequest {
  samples: number[];
  sample_rate_hz?: number;
  threshold_db?: number;
  min_silence_sec?: number;
  padding_sec?: number;
}

export interface SilenceDetectResult {
  source_duration_sec: number;
  silent_regions: RegionSelection[];
  keep_regions: RegionSelection[];
}
