import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  CameraOrbitRequest,
  CameraPose,
  GaussianSplat,
  PLYHeaderInfo,
  SplatSceneStats,
} from './types';

export type * from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export async function parsePlyHeader(
  headerText: string,
  baseUrl = '/api/splats-3d'
): Promise<PLYHeaderInfo> {
  const res = await fetch(`${baseUrl}/parse-ply-header`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ header_text: headerText }),
  });
  if (!res.ok) throw new Error(`parsePlyHeader failed: ${res.status}`);
  return res.json() as Promise<PLYHeaderInfo>;
}

export async function analyzeSplatCloud(
  splats: GaussianSplat[],
  baseUrl = '/api/splats-3d'
): Promise<SplatSceneStats> {
  const res = await fetch(`${baseUrl}/analyze`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ splats }),
  });
  if (!res.ok) throw new Error(`analyzeSplatCloud failed: ${res.status}`);
  return res.json() as Promise<SplatSceneStats>;
}

export async function generateCameraOrbit(
  req: CameraOrbitRequest,
  baseUrl = '/api/splats-3d'
): Promise<CameraPose[]> {
  const res = await fetch(`${baseUrl}/camera-orbit`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`generateCameraOrbit failed: ${res.status}`);
  return res.json() as Promise<CameraPose[]>;
}
