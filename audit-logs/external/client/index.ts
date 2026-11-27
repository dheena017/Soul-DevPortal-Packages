import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type { AuditEventInput, AuditRecord, ChainVerifyResult } from './types';

export type {
  AuditEventInput,
  AuditRecord,
  ChainVerifyResult,
  PackageMeta,
} from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function maskSensitiveText(text: string): string {
  return text
    .replace(/(bearer\s+)[A-Za-z0-9._~+/=-]+/gi, '$1[REDACTED]')
    .replace(/\beyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\b/g, '[REDACTED_JWT]');
}

export function formatAuditSummary(record: AuditRecord): string {
  return `[${record.timestamp}] ${record.actor} ${record.action} ${record.resource} (${record.status})`;
}

export async function appendAuditEvent(
  event: AuditEventInput,
  baseUrl = ''
): Promise<AuditRecord> {
  const res = await fetch(`${baseUrl}/api/audit-logs/events`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(event),
  });
  if (!res.ok) throw new Error(`Failed to append audit event: ${res.status}`);
  return res.json() as Promise<AuditRecord>;
}

export async function queryAuditEvents(
  actor?: string,
  limit = 50,
  baseUrl = ''
): Promise<{ total: number; records: AuditRecord[] }> {
  const params = new URLSearchParams({ limit: String(limit) });
  if (actor) params.set('actor', actor);
  const res = await fetch(`${baseUrl}/api/audit-logs/events?${params.toString()}`);
  if (!res.ok) throw new Error(`Failed to query audit events: ${res.status}`);
  return res.json() as Promise<{ total: number; records: AuditRecord[] }>;
}

export async function verifyAuditChain(baseUrl = ''): Promise<ChainVerifyResult> {
  const res = await fetch(`${baseUrl}/api/audit-logs/verify-chain`);
  if (!res.ok) throw new Error(`Failed to verify audit chain: ${res.status}`);
  return res.json() as Promise<ChainVerifyResult>;
}
