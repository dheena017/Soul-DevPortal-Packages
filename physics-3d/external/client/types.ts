export type { PackageMeta } from '../../internal/core';

export interface Vec3 {
  x: number;
  y: number;
  z: number;
}

export interface RigidBody3D {
  id: string;
  position: Vec3;
  velocity?: Vec3;
  radius?: number;
  mass?: number;
  restitution?: number;
  is_static?: boolean;
}

export interface Ray3D {
  origin: Vec3;
  direction: Vec3;
}

export interface RayHit {
  body_id: string;
  distance: number;
  point: Vec3;
}

export interface Sim3DResult {
  bodies: RigidBody3D[];
  contacts: [string, string][];
  kinetic_energy: number;
}

export interface RaycastRequest {
  ray: Ray3D;
  bodies: RigidBody3D[];
}

export interface Sim3DRequest {
  bodies: RigidBody3D[];
  dt?: number;
  gravity?: Vec3;
  ground_y?: number;
}

export interface Physics3DHealthStatus {
  package: string;
  domain: string;
  status: 'ok';
  solver: string;
}
