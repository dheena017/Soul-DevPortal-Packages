export type { PackageMeta } from '../../internal/core';

export interface RGBColor {
  r: number;
  g: number;
  b: number;
}

export interface ChromakeyConfig {
  key_color: RGBColor;
  similarity: number;
  smoothness: number;
  spill_reduction: number;
}

export interface VFXFilterResult {
  hex_color: string;
  yuv_chroma: [number, number, number];
  ffmpeg_filter: string;
  glsl_uniforms: Record<string, unknown>;
}

export interface MaskPolygon {
  points: [number, number][];
  feather_px?: number;
  inverted?: boolean;
}

export interface TrackPoint {
  frame: number;
  x: number;
  y: number;
  confidence?: number;
}

export interface MaskValidationResult {
  valid: boolean;
  area_normalized: number;
  errors: string[];
}

export interface SmoothTrackRequest {
  points: TrackPoint[];
  window?: number;
}

export interface StabilizationPlan {
  point_count: number;
  raw_jitter: number;
  smoothed_jitter: number;
  recommended_crop_pct: number;
  smoothed_points: TrackPoint[];
}
