export type { PackageMeta } from '../../internal/core';

export interface AuditEventInput {
  actor: string;
  action: string;
  resource: string;
  status?: string;
  metadata?: Record<string, unknown>;
  ip_address?: string | null;
}

export interface AuditRecord {
  id: number;
  timestamp: string;
  actor: string;
  action: string;
  resource: string;
  status: string;
  metadata: Record<string, unknown>;
  ip_address?: string | null;
  prev_hash: string;
  record_hash: string;
}

export interface ChainVerifyResult {
  valid: boolean;
  checked_records: number;
  broken_at_id?: number | null;
}
