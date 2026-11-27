import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  CaptureConstraints,
  MediaRecorderProfile,
  RemuxCommandSpec,
  RemuxRequest,
} from './types';

export type * from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function estimateRecordingMb(bitrateKbps: number, durationSec: number): number {
  const bytes = (Math.max(0, bitrateKbps) * 1000 * Math.max(0, durationSec)) / 8;
  return Number((bytes / (1024 * 1024)).toFixed(2));
}

export async function recommendProfile(
  constraints: CaptureConstraints,
  baseUrl = '',
): Promise<MediaRecorderProfile> {
  const res = await fetch(`${baseUrl}/api/screen-recorder/profile`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(constraints),
  });
  if (!res.ok) throw new Error(`screen-recorder profile failed (${res.status})`);
  return (await res.json()) as MediaRecorderProfile;
}

export async function buildRemuxCommand(
  req: RemuxRequest,
  baseUrl = '',
): Promise<RemuxCommandSpec> {
  const res = await fetch(`${baseUrl}/api/screen-recorder/build-remux`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`screen-recorder build-remux failed (${res.status})`);
  return (await res.json()) as RemuxCommandSpec;
}
