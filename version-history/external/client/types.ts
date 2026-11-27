export type { PackageMeta } from '../../internal/core';

export type DiffKind = 'added' | 'removed' | 'changed';
export type SemVerPart = 'major' | 'minor' | 'patch';

export interface CreateSnapshotRequest {
  project_id: string;
  author: string;
  message: string;
  payload: Record<string, unknown>;
  parent_id?: string | null;
  version?: string | null;
}

export interface ProjectSnapshot {
  snapshot_id: string;
  project_id: string;
  parent_id: string | null;
  author: string;
  message: string;
  version: string;
  content_hash: string;
  payload: Record<string, unknown>;
  created_at: string;
}

export interface SnapshotDiffItem {
  path: string;
  kind: DiffKind;
  before?: unknown;
  after?: unknown;
}

export interface SnapshotDiffReport {
  total_changes: number;
  items: SnapshotDiffItem[];
}

export interface SemVerResult {
  previous: string;
  next_version: string;
  major: number;
  minor: number;
  patch: number;
}
