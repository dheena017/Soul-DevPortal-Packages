export type { PackageMeta } from '../../internal/core';

export interface CostEstimateRequest {
  model_id: string;
  input_tokens: number;
  output_tokens: number;
}

export interface CostEstimateResult {
  model_id: string;
  estimated_usd: number;
  estimated_credits: number;
}

export interface GpuEstimateRequest {
  gpu_tier: string;
  seconds: number;
}

export interface GpuEstimateResult {
  gpu_tier: string;
  seconds: number;
  estimated_usd: number;
  estimated_credits: number;
}

export interface ModelPricing {
  model_id: string;
  input_per_1k_usd: number;
  output_per_1k_usd: number;
  gpu_per_second_usd: number;
  kind: 'token' | 'gpu';
}

export interface CreditBalance {
  account_id: string;
  balance_credits: number;
  reserved_credits?: number;
  available_credits?: number;
  updated_at: string;
}

export interface LedgerTransactionRequest {
  account_id: string;
  amount_credits: number;
  model_id?: string;
  description?: string;
  idempotency_key?: string;
}

export interface UsageEvent {
  id: number;
  account_id: string;
  delta_credits: number;
  balance_after: number;
  model_id: string;
  description: string;
  event_type?: string;
  idempotency_key?: string | null;
  created_at: string;
}

export interface LedgerHistoryResponse {
  account_id: string;
  balance_credits: number;
  reserved_credits?: number;
  available_credits?: number;
  events: UsageEvent[];
}

export interface ReservationRequest {
  account_id: string;
  amount_credits: number;
  model_id?: string;
  description?: string;
  idempotency_key?: string;
}

export interface ReservationRecord {
  reservation_id: string;
  account_id: string;
  reserved_credits: number;
  captured_credits: number;
  status: 'active' | 'captured' | 'released';
  model_id: string;
  description: string;
  created_at: string;
  updated_at: string;
}

export interface CaptureReservationRequest {
  reservation_id: string;
  actual_credits?: number;
  description?: string;
}

export interface ReleaseReservationRequest {
  reservation_id: string;
  description?: string;
}

export interface TransferRequest {
  from_account_id: string;
  to_account_id: string;
  amount_credits: number;
  description?: string;
  idempotency_key?: string;
}

export interface TransferResult {
  from_event: UsageEvent;
  to_event: UsageEvent;
}

export interface QuotaUpdateRequest {
  daily_limit_credits?: number | null;
  monthly_limit_credits?: number | null;
  low_balance_threshold?: number;
}

export interface AccountQuota {
  account_id: string;
  daily_limit_credits: number | null;
  monthly_limit_credits: number | null;
  low_balance_threshold: number;
  updated_at: string;
}

export interface ModelUsageBreakdown {
  model_id: string;
  total_debited_credits: number;
  event_count: number;
}

export interface UsageSummaryResponse {
  account_id: string;
  balance_credits: number;
  reserved_credits: number;
  available_credits: number;
  total_topped_up: number;
  total_debited: number;
  total_refunded: number;
  daily_spent: number;
  monthly_spent: number;
  low_balance_alert: boolean;
  by_model: ModelUsageBreakdown[];
}

export interface CreditsHealthStatus {
  package: string;
  domain: string;
  status: 'ok';
  storage: string;
}
