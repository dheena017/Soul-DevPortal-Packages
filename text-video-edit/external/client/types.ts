export type { PackageMeta } from '../../internal/core';

export type EDLAction = 'keep' | 'cut';

export interface WordToken {
  word: string;
  start_sec: number;
  end_sec: number;
  confidence?: number;
  speaker?: string | null;
}

export interface TimeRange {
  start_sec: number;
  end_sec: number;
  duration_sec: number;
}

export interface EDLCutEntry {
  index: number;
  action: EDLAction;
  start_sec: number;
  end_sec: number;
  text: string;
}

export interface TranscriptEditRequest {
  original_words: WordToken[];
  edited_text: string;
  padding_sec?: number;
  min_gap_merge_sec?: number;
}

export interface TextVideoEditPlan {
  kept_ranges: TimeRange[];
  cut_ranges: TimeRange[];
  edl_entries: EDLCutEntry[];
  original_duration_sec: number;
  edited_duration_sec: number;
  time_saved_sec: number;
  ffmpeg_select_filter: string;
  ffmpeg_aselect_filter: string;
  ffmpeg_filter_complex: string;
}

export interface FfmpegFilterResult {
  ffmpeg_select_filter: string;
  ffmpeg_aselect_filter: string;
  ffmpeg_filter_complex: string;
}
