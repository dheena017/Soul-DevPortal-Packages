import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  AccountQuota,
  CaptureReservationRequest,
  CostEstimateRequest,
  CostEstimateResult,
  CreditBalance,
  CreditsHealthStatus,
  GpuEstimateRequest,
  GpuEstimateResult,
  LedgerHistoryResponse,
  LedgerTransactionRequest,
  ModelPricing,
  QuotaUpdateRequest,
  ReleaseReservationRequest,
  ReservationRecord,
  ReservationRequest,
  TransferRequest,
  TransferResult,
  UsageEvent,
  UsageSummaryResponse,
} from './types';

export type {
  AccountQuota,
  CaptureReservationRequest,
  CostEstimateRequest,
  CostEstimateResult,
  CreditBalance,
  CreditsHealthStatus,
  GpuEstimateRequest,
  GpuEstimateResult,
  LedgerHistoryResponse,
  LedgerTransactionRequest,
  ModelPricing,
  ModelUsageBreakdown,
  PackageMeta,
  QuotaUpdateRequest,
  ReleaseReservationRequest,
  ReservationRecord,
  ReservationRequest,
  TransferRequest,
  TransferResult,
  UsageEvent,
  UsageSummaryResponse,
} from './types';

export const CREDITS_PER_USD = 1000;

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function formatCredits(credits: number): string {
  return `${credits.toLocaleString()} cr`;
}

export function creditsToUsd(credits: number): number {
  return Number((credits / CREDITS_PER_USD).toFixed(4));
}

export function usdToCredits(usd: number): number {
  if (usd <= 0) return 0;
  return Math.max(1, Math.ceil(usd * CREDITS_PER_USD));
}

export function formatUsd(usd: number): string {
  return `$${usd.toFixed(4)}`;
}

export function hasSufficientCredits(balanceCredits: number, requiredCredits: number): boolean {
  return balanceCredits >= requiredCredits;
}

export function isLowBalance(balance: CreditBalance, threshold = 100): boolean {
  const available = balance.available_credits ?? balance.balance_credits;
  return available <= threshold;
}

export function createAiCreditsClient(
  baseUrl = '/api/ai-credits',
  fetchImpl: typeof fetch = fetch,
) {
  const cleanBase = baseUrl.replace(/\/$/, '');

  async function request<T>(path: string, init?: RequestInit): Promise<T> {
    const res = await fetchImpl(`${cleanBase}${path}`, {
      headers: { 'Content-Type': 'application/json', ...(init?.headers ?? {}) },
      ...init,
    });
    if (!res.ok) {
      const text = await res.text();
      throw new Error(`ai-credits API error (${res.status}): ${text}`);
    }
    return (await res.json()) as T;
  }

  return {
    health: () => request<CreditsHealthStatus>('/health'),
    getPricing: () => request<ModelPricing[]>('/pricing'),
    registerPricing: (body: ModelPricing) =>
      request<ModelPricing>('/pricing', { method: 'POST', body: JSON.stringify(body) }),
    estimate: (body: CostEstimateRequest) =>
      request<CostEstimateResult>('/estimate', { method: 'POST', body: JSON.stringify(body) }),
    estimateGpu: (body: GpuEstimateRequest) =>
      request<GpuEstimateResult>('/estimate-gpu', { method: 'POST', body: JSON.stringify(body) }),
    listAccounts: (limit = 100) => request<CreditBalance[]>(`/accounts?limit=${limit}`),
    getBalance: (accountId: string) =>
      request<CreditBalance>(`/balance/${encodeURIComponent(accountId)}`),
    getHistory: (accountId: string, limit = 50) =>
      request<LedgerHistoryResponse>(`/history/${encodeURIComponent(accountId)}?limit=${limit}`),
    getSummary: (accountId: string) =>
      request<UsageSummaryResponse>(`/summary/${encodeURIComponent(accountId)}`),
    topUp: (body: LedgerTransactionRequest) =>
      request<UsageEvent>('/top-up', { method: 'POST', body: JSON.stringify(body) }),
    debit: (body: LedgerTransactionRequest) =>
      request<UsageEvent>('/debit', { method: 'POST', body: JSON.stringify(body) }),
    refund: (body: LedgerTransactionRequest) =>
      request<UsageEvent>('/refund', { method: 'POST', body: JSON.stringify(body) }),
    reserve: (body: ReservationRequest) =>
      request<ReservationRecord>('/reserve', { method: 'POST', body: JSON.stringify(body) }),
    capture: (body: CaptureReservationRequest) =>
      request<ReservationRecord>('/capture', { method: 'POST', body: JSON.stringify(body) }),
    release: (body: ReleaseReservationRequest) =>
      request<ReservationRecord>('/release', { method: 'POST', body: JSON.stringify(body) }),
    transfer: (body: TransferRequest) =>
      request<TransferResult>('/transfer', { method: 'POST', body: JSON.stringify(body) }),
    getQuota: (accountId: string) =>
      request<AccountQuota>(`/quota/${encodeURIComponent(accountId)}`),
    setQuota: (accountId: string, body: QuotaUpdateRequest) =>
      request<AccountQuota>(`/quota/${encodeURIComponent(accountId)}`, {
        method: 'PUT',
        body: JSON.stringify(body),
      }),
  };
}
