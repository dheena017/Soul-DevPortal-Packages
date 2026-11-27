export type { PackageMeta } from '../../internal/core';

export type TargetAspectRatio = '9:16' | '1:1' | '4:5' | '4:3' | '16:9';

export interface SubjectBBox {
  frame_index?: number;
  x: number;
  y: number;
  width: number;
  height: number;
  confidence?: number;
  label?: string;
}

export interface ReframeRequest {
  source_width: number;
  source_height: number;
  target_aspect?: TargetAspectRatio;
  subjects?: SubjectBBox[];
  smoothing_window?: number;
}

export interface CropKeyframe {
  frame_index: number;
  crop_x: number;
  crop_y: number;
  crop_w: number;
  crop_h: number;
}

export interface CropBoxResult {
  crop_w: number;
  crop_h: number;
  target_aspect: TargetAspectRatio;
}

export interface ReframePlan {
  source_width: number;
  source_height: number;
  target_aspect: TargetAspectRatio;
  crop_w: number;
  crop_h: number;
  average_crop_x: number;
  average_crop_y: number;
  keyframes: CropKeyframe[];
  ffmpeg_crop_filter: string;
}
