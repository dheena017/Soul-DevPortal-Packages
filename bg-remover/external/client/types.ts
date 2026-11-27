export type { PackageMeta } from '../../internal/core';

export type SegmentationModel = 'u2net' | 'isnet-general-use' | 'rmbg-1.4' | 'modnet';

export interface MattingConfig {
  model: SegmentationModel;
  alpha_matting: boolean;
  foreground_threshold: number;
  background_threshold: number;
  erode_px: number;
  feather_px: number;
}

export interface PlanMattingRequest {
  config?: Partial<MattingConfig>;
  width: number;
  height: number;
}

export interface MattingPlan {
  valid: boolean;
  model: SegmentationModel;
  input_size: [number, number];
  expected_memory_mb: number;
  postprocess_ops: string[];
  warnings: string[];
  errors: string[];
}

export interface AnalyzeMaskRequest {
  mask_rows: number[][];
  threshold?: number;
}

export interface MaskMetrics {
  width: number;
  height: number;
  total_pixels: number;
  foreground_pixels: number;
  foreground_ratio: number;
  bounding_box: [number, number, number, number] | null;
}
