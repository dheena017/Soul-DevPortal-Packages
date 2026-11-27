export type { PackageMeta } from '../../internal/core';

export type AvatarEngineTarget = 'local' | 'cloud';
export type EmotionTag = 'neutral' | 'happy' | 'serious' | 'excited' | 'empathetic';

export interface AvatarHealthStatus {
  package: string;
  domain: string;
  status: 'ok';
  registered_models: number;
}

export interface LipSyncModelSpec {
  id: string;
  name: string;
  target: AvatarEngineTarget;
  min_face_px: number;
  supports_full_head_pose: boolean;
  min_vram_gb: number;
  max_duration_sec: number;
}

export interface VisemeCue {
  viseme: string;
  start_ms: number;
  end_ms: number;
  mouth_open: number;
  jaw_width: number;
}

export interface AvatarRenderPlanRequest {
  script_text: string;
  model_id?: string;
  voice_wpm?: number;
  fps?: number;
  emotion?: EmotionTag;
  source_image_width?: number;
  source_image_height?: number;
  audio_duration_ms?: number | null;
}

export interface AvatarRenderPlan {
  valid: boolean;
  model_id: string;
  total_frames: number;
  duration_ms: number;
  viseme_cues: VisemeCue[];
  head_pose_amplitude: number;
  blink_frames: number[];
  estimated_vram_gb: number;
  warnings: string[];
}

export interface AvatarModelRecommendationRequest {
  available_vram_gb?: number;
  prefer_target?: AvatarEngineTarget | null;
  requires_full_head_pose?: boolean;
  duration_sec?: number;
  source_image_width?: number;
  source_image_height?: number;
}

export interface AvatarModelRecommendation {
  recommended: LipSyncModelSpec;
  alternatives: LipSyncModelSpec[];
  reasons: string[];
}

export interface VrmTrackRequest {
  script_text: string;
  duration_ms?: number;
  fps?: number;
  emotion?: EmotionTag;
}

export interface VrmKeyframe {
  time_ms: number;
  expressions: Record<string, number>;
}

export interface VrmExpressionTrack {
  fps: number;
  duration_ms: number;
  emotion: EmotionTag;
  keyframes: VrmKeyframe[];
}

export interface AiAvatarsClient {
  health: () => Promise<AvatarHealthStatus>;
  listModels: (target?: AvatarEngineTarget) => Promise<LipSyncModelSpec[]>;
  recommendModel: (req: AvatarModelRecommendationRequest) => Promise<AvatarModelRecommendation>;
  planLipSync: (req: AvatarRenderPlanRequest) => Promise<AvatarRenderPlan>;
  extractVisemes: (scriptText: string, durationMs?: number) => Promise<VisemeCue[]>;
  generateVrmTracks: (req: VrmTrackRequest) => Promise<VrmExpressionTrack>;
}
