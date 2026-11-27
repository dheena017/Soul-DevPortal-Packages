export type { PackageMeta } from '../../internal/core';

export type ToneMapMode = 'none' | 'aces' | 'reinhard' | 'hable';

export interface CubeLUTMetadata {
  valid: boolean;
  title: string;
  lut_3d_size: number;
  domain_min: [number, number, number];
  domain_max: [number, number, number];
  entry_count: number;
  expected_entries: number;
  errors: string[];
}

export interface ColorGradeConfig {
  exposure: number;
  contrast: number;
  saturation: number;
  gamma: number;
  lut_path?: string | null;
  tone_map: ToneMapMode;
}

export interface CubeParseRequest {
  content: string;
}

export interface ColorFilterResult {
  ffmpeg_filter: string;
  threejs_uniforms: Record<string, unknown>;
}
