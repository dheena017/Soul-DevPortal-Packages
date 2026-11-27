export type { PackageMeta } from '../../internal/core';

export interface WordTimestamp {
  word: string;
  start_sec: number;
  end_sec: number;
  confidence?: number;
}

export interface SubtitleCue {
  index: number;
  start_sec: number;
  end_sec: number;
  text: string;
}

export interface ReadabilityIssue {
  cue_index: number;
  cps: number;
  duration_sec: number;
  reason: string;
}

export interface ReadabilityReport {
  total_cues: number;
  avg_cps: number;
  max_cps: number;
  passed: boolean;
  issues: ReadabilityIssue[];
}

export type SubtitleFormat = 'srt' | 'vtt';

export interface ConvertSubtitleRequest {
  content: string;
  source_format: SubtitleFormat;
  target_format: SubtitleFormat;
}

export interface ConvertSubtitleResponse {
  cue_count: number;
  cues: SubtitleCue[];
  output: string;
}

export interface KaraokeGroupRequest {
  words: WordTimestamp[];
  max_chars?: number;
  max_duration_sec?: number;
}
