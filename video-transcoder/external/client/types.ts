export type { PackageMeta } from '../../internal/core';

export type HWAccelBackend = 'nvenc' | 'vaapi' | 'videotoolbox' | 'cpu';
export type VideoCodec = 'h264' | 'hevc' | 'av1';

export interface TranscodeProfile {
  input_path: string;
  output_path?: string;
  hw_accel: HWAccelBackend;
  codec: VideoCodec;
  quality_cq?: number;
  preset?: string;
  audio_bitrate_kbps?: number;
  hls_segment_sec?: number | null;
}

export interface ABRLadderRung {
  label: string;
  width: number;
  height: number;
  video_bitrate_kbps: number;
  audio_bitrate_kbps: number;
}

export interface TranscodeCommandSpec {
  encoder: string;
  hw_accel: HWAccelBackend;
  is_hls: boolean;
  args: string[];
  command_str: string;
}
