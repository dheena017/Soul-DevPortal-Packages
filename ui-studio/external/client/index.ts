import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  AlignRequest,
  CanvasElement,
  OverlapReport,
  SnapRequest,
  StudioHealthStatus,
} from './types';

export type {
  AlignMode,
  AlignRequest,
  BoundingBox,
  CanvasElement,
  ElementKind,
  OverlapReport,
  PackageMeta,
  SnapRequest,
  StudioHealthStatus,
} from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function snapValue(value: number, gridSize = 8): number {
  if (gridSize <= 0) throw new Error('gridSize must be positive');
  return Math.round(value / gridSize) * gridSize;
}

export function computeAspectRatio(width: number, height: number): number {
  if (height === 0) return 0;
  return Number((width / height).toFixed(4));
}

export async function fetchStudioHealth(baseUrl = ''): Promise<StudioHealthStatus> {
  const res = await fetch(`${baseUrl}/api/ui-studio/health`);
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  return res.json() as Promise<StudioHealthStatus>;
}

export async function snapElements(
  req: SnapRequest,
  baseUrl = '',
): Promise<CanvasElement[]> {
  const res = await fetch(`${baseUrl}/api/ui-studio/snap`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  return res.json() as Promise<CanvasElement[]>;
}

export async function detectOverlaps(
  elements: CanvasElement[],
  baseUrl = '',
): Promise<OverlapReport> {
  const res = await fetch(`${baseUrl}/api/ui-studio/overlaps`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(elements),
  });
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  return res.json() as Promise<OverlapReport>;
}

export async function alignElements(
  req: AlignRequest,
  baseUrl = '',
): Promise<CanvasElement[]> {
  const res = await fetch(`${baseUrl}/api/ui-studio/align`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  return res.json() as Promise<CanvasElement[]>;
}
