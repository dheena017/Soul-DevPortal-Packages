export type { PackageMeta } from '../../internal/core';

export interface Vec3 {
  x: number;
  y: number;
  z: number;
}

export interface Quaternion {
  x: number;
  y: number;
  z: number;
  w: number;
}

export interface Transform3D {
  position?: Vec3;
  rotation_deg?: Vec3;
  scale?: Vec3;
}

export interface SceneNode {
  id: string;
  name: string;
  parent_id?: string | null;
  transform?: Transform3D;
  local_half_extents?: Vec3;
}

export interface TRSMatrixResult {
  quaternion: Quaternion;
  matrix_4x4: number[][];
}

export interface BoundingBox3D {
  min_corner: Vec3;
  max_corner: Vec3;
  center: Vec3;
  size: Vec3;
}

export interface SceneGraphSummary {
  node_count: number;
  max_depth: number;
  world_bounds: BoundingBox3D;
}
