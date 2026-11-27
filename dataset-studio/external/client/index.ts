import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  DatasetHealthStatus,
  DatasetRecord,
  DatasetStats,
  SplitRequest,
  SplitResult,
} from './types';

export type {
  DatasetHealthStatus,
  DatasetRecord,
  DatasetSplitConfig,
  DatasetStats,
  PackageMeta,
  SplitRequest,
  SplitResult,
} from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function validateSplitRatios(train: number, val: number, test: number): boolean {
  return Math.abs(train + val + test - 1.0) < 1e-4;
}

export function estimateTokenCount(text: string): number {
  const trimmed = text.trim();
  if (!trimmed) return 0;
  return Math.ceil(trimmed.length / 4);
}

export async function fetchDatasetHealth(baseUrl = ''): Promise<DatasetHealthStatus> {
  const res = await fetch(`${baseUrl}/api/dataset-studio/health`);
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  return res.json() as Promise<DatasetHealthStatus>;
}

export async function computeDatasetStats(
  records: DatasetRecord[],
  baseUrl = '',
): Promise<DatasetStats> {
  const res = await fetch(`${baseUrl}/api/dataset-studio/stats`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(records),
  });
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  return res.json() as Promise<DatasetStats>;
}

export async function splitDataset(
  req: SplitRequest,
  baseUrl = '',
): Promise<SplitResult> {
  const res = await fetch(`${baseUrl}/api/dataset-studio/split`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  return res.json() as Promise<SplitResult>;
}
