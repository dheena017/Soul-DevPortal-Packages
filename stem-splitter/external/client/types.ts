export type { PackageMeta } from '../../internal/core';

export type SeparationModel = 'htdemucs' | 'htdemucs_ft' | 'htdemucs_6s' | 'mdx_extra';
export type StemName = 'vocals' | 'drums' | 'bass' | 'other' | 'guitar' | 'piano';

export interface SeparationRequest {
  input_path: string;
  duration_sec: number;
  model?: SeparationModel;
  stems?: StemName[];
  shifts?: number;
  overlap?: number;
  output_format?: string;
}

export interface SeparationPlan {
  model: SeparationModel;
  supported_stems: StemName[];
  requested_stems: StemName[];
  output_files: Record<string, string>;
  chunk_count: number;
  estimated_vram_mb: number;
  cli_args: string[];
  warnings: string[];
}

export interface StemMixChannel {
  stem: StemName;
  gain_db?: number;
  pan?: number;
  muted?: boolean;
  solo?: boolean;
}

export interface MixdownPlan {
  active_stems: StemName[];
  channel_gains_linear: Record<string, number>;
  ffmpeg_filter_complex: string;
}
