import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  EulerAnglesDeg,
  HitTestRay,
  HitTestResult,
  PlaneTarget,
  ProjectPointRequest,
  ProjectionResult,
  Quaternion,
} from './types';

export type * from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export async function eulerToQuaternion(
  euler: EulerAnglesDeg,
  baseUrl = '/api/spatial-xr'
): Promise<Quaternion> {
  const res = await fetch(`${baseUrl}/convert/euler-to-quat`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(euler),
  });
  if (!res.ok) throw new Error(`eulerToQuaternion failed: ${res.status}`);
  return res.json() as Promise<Quaternion>;
}

export async function quaternionToEuler(
  quat: Quaternion,
  baseUrl = '/api/spatial-xr'
): Promise<EulerAnglesDeg> {
  const res = await fetch(`${baseUrl}/convert/quat-to-euler`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(quat),
  });
  if (!res.ok) throw new Error(`quaternionToEuler failed: ${res.status}`);
  return res.json() as Promise<EulerAnglesDeg>;
}

export async function raycastPlane(
  ray: HitTestRay,
  plane: PlaneTarget,
  baseUrl = '/api/spatial-xr'
): Promise<HitTestResult> {
  const res = await fetch(`${baseUrl}/raycast`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ ray, plane }),
  });
  if (!res.ok) throw new Error(`raycastPlane failed: ${res.status}`);
  return res.json() as Promise<HitTestResult>;
}

export async function projectPoint(
  req: ProjectPointRequest,
  baseUrl = '/api/spatial-xr'
): Promise<ProjectionResult> {
  const res = await fetch(`${baseUrl}/project`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`projectPoint failed: ${res.status}`);
  return res.json() as Promise<ProjectionResult>;
}
