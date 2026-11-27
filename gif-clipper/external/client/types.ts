export type { PackageMeta } from '../../internal/core';

export type DitherMode = 'bayer' | 'floyd_steinberg' | 'sierra2_4a' | 'none';

export interface GifExportConfig {
  input_path: string;
  output_path?: string;
  start_sec?: number;
  duration_sec?: number;
  width?: number;
  fps?: number;
  max_colors?: number;
  dither?: DitherMode;
  bayer_scale?: number;
  loop_count?: number;
}

export interface GifPreset {
  name: string;
  width: number;
  fps: number;
  max_colors: number;
  dither: DitherMode;
}

export interface GifCommandSpec {
  filter_complex: string;
  args: string[];
  command_str: string;
  estimated_frames: number;
  warnings: string[];
}
