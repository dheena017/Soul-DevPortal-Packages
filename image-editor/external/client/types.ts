export type { PackageMeta } from '../../internal/core';

export interface CropRect {
  x: number;
  y: number;
  width: number;
  height: number;
}

export interface ResizeSpec {
  width: number;
  height: number;
  mode: 'fit' | 'fill' | 'exact';
}

export interface RotateFlipSpec {
  angle_deg: 0 | 90 | 180 | 270;
  flip_h: boolean;
  flip_v: boolean;
}

export interface FilterAdjustments {
  brightness?: number;
  contrast?: number;
  saturation?: number;
  blur_sigma?: number;
}

export interface TransformPipeline {
  source_width: number;
  source_height: number;
  crop?: CropRect | null;
  resize?: ResizeSpec | null;
  rotate_flip?: RotateFlipSpec;
  filters?: FilterAdjustments;
}

export interface TransformPlan {
  valid: boolean;
  output_width: number;
  output_height: number;
  vips_ops: string[];
  ffmpeg_vf: string;
  errors: string[];
}
