export type { PackageMeta } from '../../internal/core';

export type RenderEngine = 'CYCLES' | 'BLENDER_EEVEE_NEXT' | 'BLENDER_WORKBENCH';
export type DenoiseBackend = 'OPENIMAGEDENOISE' | 'OPTIX' | 'NONE';
export type ColorTransform = 'AgX' | 'Filmic' | 'Standard';

export interface RenderPresetRequest {
  blend_file: string;
  output_pattern?: string;
  engine?: RenderEngine;
  width?: number;
  height?: number;
  samples?: number;
  denoiser?: DenoiseBackend;
  color_transform?: ColorTransform;
  max_bounces?: number;
  frame_start?: number;
  frame_end?: number;
  use_gpu?: boolean;
}

export interface RenderJobSpec {
  engine: RenderEngine;
  cli_args: string[];
  bpy_overrides: Record<string, unknown>;
  total_frames: number;
  estimated_seconds_per_frame: number;
  estimated_total_seconds: number;
}
