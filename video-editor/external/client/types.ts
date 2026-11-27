export type { PackageMeta } from '../../internal/core';

export interface TrackSpec {
  id: string;
  kind: 'video' | 'audio';
  muted?: boolean;
  locked?: boolean;
}

export interface ClipItem {
  id: string;
  source: string;
  track_id: string;
  in_sec: number;
  out_sec: number;
  timeline_start_sec: number;
  speed?: number;
  volume?: number;
}

export interface TimelineEDL {
  fps: number;
  tracks: TrackSpec[];
  clips: ClipItem[];
}

export interface EDLValidationResult {
  valid: boolean;
  errors: string[];
  warnings: string[];
  total_duration_sec: number;
}

export interface FFmpegCommandSpec {
  inputs: string[];
  filter_complex: string;
  args: string[];
  command_str: string;
}

export interface TimecodeParseRequest {
  timecode: string;
  fps?: number;
}

export interface TimecodeParseResponse {
  timecode: string;
  seconds: number;
  frames: number;
}

export interface FFmpegBuildRequest {
  edl: TimelineEDL;
  output_path?: string;
}
