import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  Physics3DHealthStatus,
  RayHit,
  RaycastRequest,
  Sim3DRequest,
  Sim3DResult,
  Vec3,
} from './types';

export type {
  PackageMeta,
  Physics3DHealthStatus,
  Ray3D,
  RayHit,
  RaycastRequest,
  RigidBody3D,
  Sim3DRequest,
  Sim3DResult,
  Vec3,
} from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function vec3Length(v: Vec3): number {
  return Math.hypot(v.x, v.y, v.z);
}

export function vec3Normalize(v: Vec3): Vec3 {
  const len = vec3Length(v);
  if (len === 0) throw new Error('Cannot normalize zero vector');
  return { x: v.x / len, y: v.y / len, z: v.z / len };
}

export async function fetchPhysics3DHealth(baseUrl = ''): Promise<Physics3DHealthStatus> {
  const res = await fetch(`${baseUrl}/api/physics-3d/health`);
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  return res.json() as Promise<Physics3DHealthStatus>;
}

export async function simulate3DStep(
  req: Sim3DRequest,
  baseUrl = '',
): Promise<Sim3DResult> {
  const res = await fetch(`${baseUrl}/api/physics-3d/simulate`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  return res.json() as Promise<Sim3DResult>;
}

export async function raycastSpheres(
  req: RaycastRequest,
  baseUrl = '',
): Promise<RayHit | null> {
  const res = await fetch(`${baseUrl}/api/physics-3d/raycast`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  return res.json() as Promise<RayHit | null>;
}
