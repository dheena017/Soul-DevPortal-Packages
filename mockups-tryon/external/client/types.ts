export type { PackageMeta } from '../../internal/core';

export type GarmentCategory = 'upper_body' | 'lower_body' | 'dresses' | 'accessories';
export type FitMode = 'contain' | 'cover';

export interface MockupSurface {
  id: string;
  name: string;
  canvas_width: number;
  canvas_height: number;
  print_x: number;
  print_y: number;
  print_width: number;
  print_height: number;
  physical_width_in: number;
  min_recommended_dpi: number;
}

export interface TryOnRequest {
  model_image_w: number;
  model_image_h: number;
  garment_image_w: number;
  garment_image_h: number;
  category?: GarmentCategory;
  guidance_scale?: number;
  num_inference_steps?: number;
  seed?: number | null;
}

export interface TryOnPlan {
  valid: boolean;
  engine: string;
  target_width: number;
  target_height: number;
  aspect_mismatch_ratio: number;
  estimated_vram_gb: number;
  warnings: string[];
}

export interface MockupPlacementRequest {
  surface_id: string;
  artwork_width: number;
  artwork_height: number;
  fit_mode?: FitMode;
}

export interface MockupPlacementResult {
  surface_id: string;
  placed_x: number;
  placed_y: number;
  placed_width: number;
  placed_height: number;
  scale: number;
  effective_dpi: number;
  dpi_ok: boolean;
  warnings: string[];
}
