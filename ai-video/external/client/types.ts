export type { PackageMeta } from '../../internal/core';

export type DeploymentTarget = 'local' | 'cloud';

export interface VideoHealthStatus {
  package: string;
  domain: string;
  status: 'ok';
  registered_models: number;
}

export interface VideoModelSpec {
  id: string;
  name: string;
  target: DeploymentTarget;
  max_width: number;
  max_height: number;
  dimension_step: number;
  min_vram_gb: number;
  recommended_vram_gb: number;
  max_duration_sec: number;
  supported_fps: number[];
  supports_i2v: boolean;
  cost_per_sec_usd: number;
}

export interface VideoGenRequest {
  prompt: string;
  model_id: string;
  width?: number;
  height?: number;
  duration_sec?: number;
  fps?: number;
  seed?: number | null;
  image_url?: string | null;
  available_vram_gb?: number | null;
}

export interface VideoValidationResult {
  valid: boolean;
  model_id: string;
  target: DeploymentTarget;
  errors: string[];
  warnings: string[];
  estimated_vram_gb: number;
  estimated_cost_usd: number;
  normalized_frames: number;
}

export interface SnapResolutionRequest {
  model_id?: string;
  target_width?: number;
  target_height?: number;
}

export interface SnapResolutionResult {
  model_id: string;
  width: number;
  height: number;
  dimension_step: number;
  changed: boolean;
}

export interface VideoModelRecommendationRequest {
  available_vram_gb?: number;
  max_cost_usd?: number | null;
  prefer_target?: DeploymentTarget | null;
  duration_sec?: number;
  width?: number;
  height?: number;
  fps?: number;
  requires_i2v?: boolean;
}

export interface VideoModelRecommendation {
  recommended: VideoModelSpec;
  alternatives: VideoModelSpec[];
  estimated_vram_gb: number;
  estimated_cost_usd: number;
  reasons: string[];
}

export interface AiVideoClient {
  health: () => Promise<VideoHealthStatus>;
  listModels: (target?: DeploymentTarget) => Promise<VideoModelSpec[]>;
  getModel: (modelId: string) => Promise<VideoModelSpec>;
  recommendModel: (req: VideoModelRecommendationRequest) => Promise<VideoModelRecommendation>;
  snapResolution: (req: SnapResolutionRequest) => Promise<SnapResolutionResult>;
  validate: (req: VideoGenRequest) => Promise<VideoValidationResult>;
}
