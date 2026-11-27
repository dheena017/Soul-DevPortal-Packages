import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  ExportedArtifact,
  ExportHealthStatus,
  ExportRequest,
  ExportTarget,
} from './types';

export type {
  ExportedArtifact,
  ExportHealthStatus,
  ExportRequest,
  ExportTarget,
  PackageMeta,
  UINode,
} from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function sanitizeComponentName(name: string): string {
  const parts = name.match(/[a-zA-Z0-9]+/g);
  if (!parts || parts.length === 0) return 'GeneratedView';
  return parts.map((p) => p[0].toUpperCase() + p.slice(1)).join('');
}

export function getExtensionForTarget(target: ExportTarget): string {
  if (target === 'react-tsx') return '.tsx';
  if (target === 'vue-sfc') return '.vue';
  return '.html';
}

export async function fetchExportHealth(baseUrl = ''): Promise<ExportHealthStatus> {
  const res = await fetch(`${baseUrl}/api/ui-export/health`);
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  return res.json() as Promise<ExportHealthStatus>;
}

export async function generateUiCode(
  req: ExportRequest,
  baseUrl = '',
): Promise<ExportedArtifact> {
  const res = await fetch(`${baseUrl}/api/ui-export/generate`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  return res.json() as Promise<ExportedArtifact>;
}
