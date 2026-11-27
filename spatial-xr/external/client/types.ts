export type { PackageMeta } from '../../internal/core';

export interface Vec3 {
  x: number;
  y: number;
  z: number;
}

export interface EulerAnglesDeg {
  roll: number;
  pitch: number;
  yaw: number;
}

export interface Quaternion {
  x: number;
  y: number;
  z: number;
  w: number;
}

export interface HitTestRay {
  origin: Vec3;
  direction: Vec3;
}

export interface PlaneTarget {
  point: Vec3;
  normal: Vec3;
}

export interface HitTestResult {
  hit: boolean;
  distance: number | null;
  hit_point: Vec3 | null;
}

export interface ProjectPointRequest {
  point_world: Vec3;
  camera_position?: Vec3;
  fov_y_deg?: number;
  aspect_ratio?: number;
  viewport_width?: number;
  viewport_height?: number;
}

export interface ProjectionResult {
  visible: boolean;
  ndc_x: number;
  ndc_y: number;
  pixel_x: number;
  pixel_y: number;
  depth: number;
}
