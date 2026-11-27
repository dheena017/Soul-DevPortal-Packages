export type { PackageMeta } from '../../internal/core';

export type LoudnessPreset = 'podcast_standard' | 'streaming_loud' | 'broadcast_ebu_r128';
export type ChapterFormat = 'podlove_json' | 'ffmetadata' | 'webvtt';

export interface LoudnessMeasurements {
  input_i: number;
  input_tp: number;
  input_lra: number;
  input_thresh: number;
  target_offset?: number;
}

export interface MasteringRequest {
  input_path: string;
  output_path: string;
  preset?: LoudnessPreset;
  target_lufs?: number | null;
  target_tp_db?: number;
  target_lra?: number;
  sample_rate_hz?: number;
  measured?: LoudnessMeasurements | null;
}

export interface LoudnormTwoPassPlan {
  target_lufs: number;
  target_tp_db: number;
  target_lra: number;
  pass1_filter: string;
  pass1_cmd: string[];
  pass2_filter: string;
  pass2_cmd: string[];
  linear_mode: boolean;
}

export interface ChapterMarker {
  title: string;
  start_sec: number;
  end_sec?: number | null;
  url?: string | null;
}

export interface ChapterExportResult {
  format: ChapterFormat;
  chapter_count: number;
  content: string;
}
