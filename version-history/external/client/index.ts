import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  CreateSnapshotRequest,
  ProjectSnapshot,
  SemVerPart,
  SemVerResult,
  SnapshotDiffReport,
} from './types';

export type * from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export async function createSnapshot(
  req: CreateSnapshotRequest,
  baseUrl = '/api/version-history'
): Promise<ProjectSnapshot> {
  const res = await fetch(`${baseUrl}/snapshots`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`createSnapshot failed: ${res.status}`);
  return res.json() as Promise<ProjectSnapshot>;
}

export async function listSnapshots(
  projectId: string,
  baseUrl = '/api/version-history'
): Promise<ProjectSnapshot[]> {
  const res = await fetch(`${baseUrl}/snapshots/${encodeURIComponent(projectId)}`);
  if (!res.ok) throw new Error(`listSnapshots failed: ${res.status}`);
  return res.json() as Promise<ProjectSnapshot[]>;
}

export async function diffSnapshots(
  basePayload: Record<string, unknown>,
  targetPayload: Record<string, unknown>,
  baseUrl = '/api/version-history'
): Promise<SnapshotDiffReport> {
  const res = await fetch(`${baseUrl}/diff`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ base_payload: basePayload, target_payload: targetPayload }),
  });
  if (!res.ok) throw new Error(`diffSnapshots failed: ${res.status}`);
  return res.json() as Promise<SnapshotDiffReport>;
}

export async function bumpSemVer(
  version: string,
  part: SemVerPart = 'patch',
  baseUrl = '/api/version-history'
): Promise<SemVerResult> {
  const res = await fetch(`${baseUrl}/semver/bump`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ version, part }),
  });
  if (!res.ok) throw new Error(`bumpSemVer failed: ${res.status}`);
  return res.json() as Promise<SemVerResult>;
}
