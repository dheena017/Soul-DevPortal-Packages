import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  ColorFilterResult,
  ColorGradeConfig,
  CubeLUTMetadata,
  CubeParseRequest,
} from './types';

export type * from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function createNeutralGrade(): ColorGradeConfig {
  return {
    exposure: 0,
    contrast: 1,
    saturation: 1,
    gamma: 1,
    lut_path: null,
    tone_map: 'none',
  };
}

export async function parseCubeLut(
  req: CubeParseRequest,
  baseUrl = '',
): Promise<CubeLUTMetadata> {
  const res = await fetch(`${baseUrl}/api/color-luts/parse-cube`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`color-luts parse-cube failed (${res.status})`);
  return (await res.json()) as CubeLUTMetadata;
}

export async function buildColorGrade(
  cfg: ColorGradeConfig,
  baseUrl = '',
): Promise<ColorFilterResult> {
  const res = await fetch(`${baseUrl}/api/color-luts/build-grade`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(cfg),
  });
  if (!res.ok) throw new Error(`color-luts build-grade failed (${res.status})`);
  return (await res.json()) as ColorFilterResult;
}
