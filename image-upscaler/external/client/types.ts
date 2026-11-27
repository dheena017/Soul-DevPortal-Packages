export type { PackageMeta } from '../../internal/core';

export type UpscaleModel = 'realesrgan-x4plus' | 'realesrgan-x4plus-anime' | 'swinir-4x' | 'lanczos';

export interface UpscaleRequest {
  source_width: number;
  source_height: number;
  scale: 2 | 4;
  model: UpscaleModel;
  tile_size?: number;
  tile_pad?: number;
  face_restore?: boolean;
  denoise_strength?: number;
}

export interface UpscaleModelInfo {
  id: UpscaleModel;
  native_scale: number;
  domain: string;
  base_vram_mb: number;
}

export interface TileGridPlan {
  model: UpscaleModel;
  scale: number;
  output_width: number;
  output_height: number;
  tiles_x: number;
  tiles_y: number;
  total_tiles: number;
  effective_tile_px: number;
  estimated_vram_mb: number;
  pipeline_steps: string[];
  warnings: string[];
}
