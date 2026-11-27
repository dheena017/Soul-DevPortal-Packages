export type { PackageMeta } from '../../internal/core';

export type CleanupProfile =
  | 'podcast_voice'
  | 'studio_dialogue'
  | 'field_recording'
  | 'aggressive_denoise'
  | 'broadcast_stream'
  | 'voice_memo';

export interface NoiseFloorEstimate {
  noise_floor_dbfs: number;
  speech_rms_dbfs: number;
  estimated_snr_db: number;
  recommended_profile: CleanupProfile;
  recommended_attenuation_db: number;
  needs_deepfilternet: boolean;
}

export interface CleanupConfig {
  profile: CleanupProfile;
  sample_rate_hz?: number;
  enable_rnnoise_prepass?: boolean;
  enable_deepfilternet?: boolean;
  attenuation_limit_db?: number;
  highpass_cutoff_hz?: number;
  deesser_strength?: number;
  enable_dehum_notch?: boolean;
  hum_freq_hz?: number;
  target_rms_dbfs?: number | null;
}

export interface CleanupStage {
  name: string;
  engine: string;
  params: Record<string, number | string | boolean>;
}

export interface CleanupPipelinePlan {
  profile: CleanupProfile;
  sample_rate_hz: number;
  stages: CleanupStage[];
  ffmpeg_pre_filter: string;
  estimated_latency_ms: number;
}

export interface CleanupRecommendation {
  estimate: NoiseFloorEstimate;
  config: CleanupConfig;
  plan: CleanupPipelinePlan;
}

export interface AudioMetrics {
  sample_rate_hz: number;
  duration_sec: number;
  rms_dbfs: number;
  peak_dbfs: number;
  noise_floor_dbfs: number;
  estimated_snr_db: number;
  dc_offset: number;
  clipped_samples: number;
}

export interface PcmProcessRequest {
  samples: number[];
  sample_rate_hz?: number;
  config?: CleanupConfig | null;
}

export interface PcmProcessResult {
  cleaned_samples: number[];
  profile_used: CleanupProfile;
  before: AudioMetrics;
  after: AudioMetrics;
  snr_gain_db: number;
}

export interface CleanupJobRecord {
  id: number;
  profile: string;
  sample_rate_hz: number;
  duration_sec: number;
  before_snr_db: number;
  after_snr_db: number;
  snr_gain_db: number;
  created_at: string;
}

export interface AudioCleanupHealthStatus {
  package: string;
  domain: string;
  status: 'ok';
  storage: string;
}
