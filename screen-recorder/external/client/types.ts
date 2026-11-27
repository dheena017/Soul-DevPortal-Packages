export type { PackageMeta } from '../../internal/core';

export type RecorderCodec = 'vp9' | 'vp8' | 'av1' | 'h264';

export interface CaptureConstraints {
  width: number;
  height: number;
  fps: number;
  video_bitrate_kbps: number;
  audio_bitrate_kbps: number;
  include_system_audio: boolean;
  include_mic: boolean;
  preferred_codec: RecorderCodec;
}

export interface MediaRecorderProfile {
  mime_type: string;
  video_bits_per_second: number;
  audio_bits_per_second: number;
  estimated_mb_per_min: number;
  timeslice_ms: number;
}

export interface RemuxRequest {
  input_webm: string;
  output_mp4?: string;
  video_codec?: 'libx264' | 'copy';
  audio_codec?: 'aac' | 'copy';
  faststart?: boolean;
  target_fps?: number;
}

export interface RemuxCommandSpec {
  args: string[];
  command_str: string;
  reencodes_video: boolean;
}
