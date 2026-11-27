export type { PackageMeta } from '../../internal/core';

export interface Vec3 {
  x: number;
  y: number;
  z: number;
}

export interface GaussianSplat {
  position: Vec3;
  scale?: Vec3;
  opacity?: number;
  color_dc?: Vec3;
}

export interface PLYProperty {
  name: string;
  dtype: string;
}

export interface PLYHeaderInfo {
  format: string;
  vertex_count: number;
  properties: PLYProperty[];
  has_gaussian_attributes: boolean;
  sh_degree: number;
}

export interface SplatSceneStats {
  splat_count: number;
  bounds_min: Vec3;
  bounds_max: Vec3;
  centroid: Vec3;
  bounding_radius: number;
  mean_opacity: number;
  mean_scale: number;
}

export interface CameraOrbitRequest {
  center?: Vec3;
  radius?: number;
  elevation_deg?: number;
  num_frames?: number;
  fov_deg?: number;
}

export interface CameraPose {
  frame_index: number;
  position: Vec3;
  target: Vec3;
  up: Vec3;
  fov_deg: number;
}
