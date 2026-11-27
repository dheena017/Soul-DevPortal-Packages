export type { PackageMeta } from '../../internal/core';

export type RoomRole = 'host' | 'cohost' | 'viewer';

export interface RoomGrantRequest {
  room_name: string;
  participant_identity: string;
  role?: RoomRole;
  ttl_seconds?: number;
}

export interface LiveKitGrantClaims {
  sub: string;
  iss: string;
  exp: number;
  video: Record<string, unknown>;
}

export interface ABRVariant {
  name: string;
  width: number;
  height: number;
  video_bitrate_kbps: number;
  audio_bitrate_kbps: number;
}

export interface HLSLadderRequest {
  input_source?: string;
  output_dir?: string;
  segment_duration_sec?: number;
  include_1080p?: boolean;
  include_720p?: boolean;
  include_480p?: boolean;
}

export interface HLSLadderPlan {
  variants: ABRVariant[];
  master_playlist_preview: string;
  ffmpeg_cmd: string[];
}
