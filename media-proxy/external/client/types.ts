export type { PackageMeta } from '../../internal/core';

export type ProxyPreset = 'edit_720p' | 'review_1080p' | 'mobile_480p' | 'prores_proxy';

export interface SourceMediaSpec {
  width: number;
  height: number;
  duration_sec: number;
  fps?: number;
  has_audio?: boolean;
}

export interface ProxyProfilePlan {
  preset: ProxyPreset;
  target_width: number;
  target_height: number;
  video_codec: string;
  audio_codec: string;
  video_bitrate_kbps: number;
  audio_bitrate_kbps: number;
  container: string;
  estimated_size_mb: number;
}

export interface FFmpegCommandSpec {
  executable: string;
  args: string[];
  plan: ProxyProfilePlan;
}
