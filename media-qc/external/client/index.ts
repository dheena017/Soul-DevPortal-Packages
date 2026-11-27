import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  MediaProbeInput,
  MediaQCHealthStatus,
  MediaQCReport,
} from './types';

export type {
  MediaKind,
  MediaProbeInput,
  MediaQCHealthStatus,
  MediaQCReport,
  PackageMeta,
  QCFinding,
  QCSeverity,
} from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function isBroadcastLoudnessOk(lufs: number, target = -14.0, tolerance = 2.0): boolean {
  return Math.abs(lufs - target) <= tolerance;
}

export function getResolutionLabel(width: number, height: number): string {
  if (width >= 3840 && height >= 2160) return '4K UHD';
  if (width >= 1920 && height >= 1080) return '1080p FHD';
  if (width >= 1280 && height >= 720) return '720p HD';
  return 'SD';
}

export async function fetchMediaQCHealth(baseUrl = ''): Promise<MediaQCHealthStatus> {
  const res = await fetch(`${baseUrl}/api/media-qc/health`);
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  return res.json() as Promise<MediaQCHealthStatus>;
}

export async function inspectMediaQc(
  probe: MediaProbeInput,
  baseUrl = '',
): Promise<MediaQCReport> {
  const res = await fetch(`${baseUrl}/api/media-qc/inspect`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(probe),
  });
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  return res.json() as Promise<MediaQCReport>;
}
