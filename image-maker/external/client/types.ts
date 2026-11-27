export type { PackageMeta } from '../../internal/core';

export type ModelPreset = 'flux1-dev' | 'flux1-schnell' | 'sdxl-base';

export interface GenerationPrompt {
  positive: string;
  negative?: string;
  width: number;
  height: number;
  steps: number;
  cfg_scale: number;
  seed?: number;
  sampler?: 'euler' | 'euler_a' | 'dpmpp_2m' | 'ddim';
  scheduler?: 'normal' | 'karras' | 'sgm_uniform' | 'simple';
  model_preset: ModelPreset;
}

export interface ComfyWorkflowSpec {
  model_preset: ModelPreset;
  prompt_graph: Record<string, unknown>;
  estimated_vram_gb: number;
  warnings: string[];
}

export interface CanvasLayer {
  id: string;
  kind: 'rect' | 'text' | 'image';
  x: number;
  y: number;
  width: number;
  height: number;
  content?: string;
  fill?: string;
}

export interface CanvasComposition {
  width: number;
  height: number;
  background?: string;
  layers: CanvasLayer[];
}
