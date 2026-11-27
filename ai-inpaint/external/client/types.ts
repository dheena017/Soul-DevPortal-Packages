export type { PackageMeta } from '../../internal/core';

export type InpaintTarget = 'local' | 'cloud';
export type MaskShape = 'bbox' | 'polygon';

export interface InpaintHealthStatus {
  package: string;
  domain: string;
  status: 'ok';
  registered_models: number;
}

export interface InpaintModelSpec {
  id: string;
  name: string;
  target: InpaintTarget;
  role: string;
  supports_temporal_propagation: boolean;
  default_temporal_window: number;
  min_vram_gb: number;
}

export interface MaskPoint {
  x: number;
  y: number;
}

export interface MaskBBox {
  x: number;
  y: number;
  width: number;
  height: number;
}

export interface MaskRegion {
  id: string;
  shape: MaskShape;
  bbox?: MaskBBox | null;
  points?: MaskPoint[];
  feather_px?: number;
  start_frame?: number;
  end_frame?: number | null;
}

export interface InpaintJobRequest {
  model_id?: string;
  frame_width: number;
  frame_height: number;
  total_frames: number;
  fps?: number;
  regions: MaskRegion[];
  temporal_window?: number | null;
  temporal_overlap?: number;
}

export interface FrameChunk {
  chunk_index: number;
  start_frame: number;
  end_frame: number;
}

export interface InpaintJobPlan {
  valid: boolean;
  model_id: string;
  total_masked_area_px: number;
  mask_coverage_pct: number;
  chunk_ranges: FrameChunk[];
  estimated_vram_gb: number;
  ffmpeg_delogo_fallback?: string | null;
  warnings: string[];
}

export interface KonvaStrokeRequest {
  region_id?: string;
  flat_points: number[];
  stroke_width?: number;
  frame_width: number;
  frame_height: number;
  as_bbox?: boolean;
}

export interface MaskSvgRequest {
  frame_width: number;
  frame_height: number;
  regions: MaskRegion[];
}

export interface MaskSvgResult {
  svg: string;
  width: number;
  height: number;
  region_count: number;
}

export interface InpaintModelRecommendationRequest {
  available_vram_gb?: number;
  role?: string;
  prefer_target?: InpaintTarget | null;
  frame_width?: number;
  frame_height?: number;
}

export interface InpaintModelRecommendation {
  recommended: InpaintModelSpec;
  alternatives: InpaintModelSpec[];
  reasons: string[];
}

export interface AiInpaintClient {
  health: () => Promise<InpaintHealthStatus>;
  listModels: (target?: InpaintTarget) => Promise<InpaintModelSpec[]>;
  recommendModel: (req: InpaintModelRecommendationRequest) => Promise<InpaintModelRecommendation>;
  planJob: (req: InpaintJobRequest) => Promise<InpaintJobPlan>;
  strokeToMask: (req: KonvaStrokeRequest) => Promise<MaskRegion>;
  maskSvg: (req: MaskSvgRequest) => Promise<MaskSvgResult>;
}
