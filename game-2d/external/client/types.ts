export type { PackageMeta } from '../../internal/core';

export interface Vec2 {
  x: number;
  y: number;
}

export interface AABBBody {
  id: string;
  x: number;
  y: number;
  width: number;
  height: number;
  vx?: number;
  vy?: number;
  restitution?: number;
  is_static?: boolean;
}

export interface CollisionPair2D {
  body_a: string;
  body_b: string;
  overlap_x: number;
  overlap_y: number;
}

export interface Step2DResult {
  bodies: AABBBody[];
  collisions: CollisionPair2D[];
  elapsed_dt: number;
}

export interface Step2DRequest {
  bodies: AABBBody[];
  dt?: number;
  gravity_y?: number;
  bounds_width?: number;
  bounds_height?: number;
}

export interface Game2DHealthStatus {
  package: string;
  domain: string;
  status: 'ok';
  integrator: string;
}
