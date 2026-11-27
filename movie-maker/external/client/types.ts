export type { PackageMeta } from '../../internal/core';

export interface Resolution {
  width: number;
  height: number;
}

export type TransitionKind = 'cut' | 'crossfade' | 'dip_to_black' | 'wipe_left';

export interface SceneTransition {
  kind: TransitionKind;
  duration_sec: number;
}

export type LayerKind = 'video' | 'image' | 'text' | 'audio' | 'shape';

export interface SceneLayer {
  id: string;
  kind: LayerKind;
  source: string;
  start_sec: number;
  end_sec?: number | null;
  z_index?: number;
  opacity?: number;
}

export interface SceneSpec {
  id: string;
  title?: string;
  duration_sec: number;
  layers: SceneLayer[];
  transition_out?: SceneTransition;
}

export interface Storyboard {
  title: string;
  fps: number;
  resolution: Resolution;
  scenes: SceneSpec[];
}

export interface SceneOffset {
  scene_id: string;
  start_sec: number;
  end_sec: number;
  start_frame: number;
  end_frame: number;
}

export interface StoryboardValidation {
  valid: boolean;
  errors: string[];
  warnings: string[];
  scene_count: number;
}

export interface RenderPlan {
  title: string;
  fps: number;
  resolution: Resolution;
  total_duration_sec: number;
  total_frames: number;
  scene_offsets: SceneOffset[];
  ffmpeg_filter_script: string;
  warnings: string[];
}
