export type { PackageMeta } from '../../internal/core';

export interface FFprobePayload {
  streams: Array<Record<string, unknown>>;
  format: Record<string, unknown>;
}

export interface VideoStreamSummary {
  index: number;
  codec_name: string;
  profile?: string | null;
  width: number;
  height: number;
  aspect_ratio: string;
  fps: number;
  pix_fmt?: string | null;
  bitrate_kbps?: number | null;
}

export interface AudioStreamSummary {
  index: number;
  codec_name: string;
  sample_rate_hz: number;
  channels: number;
  channel_layout?: string | null;
  bitrate_kbps?: number | null;
}

export interface MediaInfoReport {
  filename?: string | null;
  format_name: string;
  duration_sec: number;
  size_bytes: number;
  overall_bitrate_kbps: number;
  video_streams: VideoStreamSummary[];
  audio_streams: AudioStreamSummary[];
}
