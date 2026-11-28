# @workspace/ai-credits — AI Credits & Usage Metering

> **Domain**: 12. Security & Metering · **Layer**: Layer 2 · **Python**: `workspace-ai-credits`

Token/GPU-second usage ledger, reservation holds, quota enforcement, and metering dashboard API in SQLite WAL.

## What Is @workspace/ai-credits Used For?
- **Pre-Flight AI Cost Estimation**: Estimate USD and credit costs for LLM token calls (`estimate`) and GPU compute-second jobs (`estimateGpu`) before executing workloads.
- **Atomic Credit Reservations**: Hold credits before a long-running AI/GPU job (`reserve`), capture actual usage on completion (`capture`), or release unused holds (`release`).
- **Multi-Tenant Ledger & Transfers**: Top up, debit, refund, and transfer credits between accounts with idempotency keys and SQLite WAL-backed audit history.
- **Quota Caps & Usage Dashboards**: Enforce daily/monthly spending limits (`setQuota`) and render per-model usage breakdowns and low-balance alerts (`getSummary`, `isLowBalance`).

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: React 19, Vite 8, Tailwind 4 (`recharts`)
- **Backend (FastAPI + SQLite WAL)**: FastAPI, SQLite WAL (`fastapi`, `pydantic`, `aiosqlite`)

## Python Exports (`ai_credits.external`)
- **Router**: `router`
- **Functions / Classes**: `CreditLedger`, `InsufficientCreditsError`, `QuotaExceededError`, `estimate_cost`, `estimate_gpu_cost`, `get_default_ledger`, `get_health`, `list_model_pricing`, `register_model_pricing`
- **Models / Enums**: `AccountQuota`, `CaptureReservationRequest`, `CostEstimateRequest`, `CostEstimateResult`, `CreditBalance`, `CreditsHealthStatus`, `GpuEstimateRequest`, `GpuEstimateResult`, `LedgerHistoryResponse`, `LedgerTransactionRequest`, `ModelPricing`, `ModelUsageBreakdown`, `QuotaUpdateRequest`, `ReleaseReservationRequest`, `ReservationRecord`, `ReservationRequest`, `TransferRequest`, `TransferResult`, `UsageEvent`, `UsageSummaryResponse`

## FastAPI Routes
- `GET /api/ai-credits/health` -> `CreditsHealthStatus` — Report ai-credits service status.
- `GET /api/ai-credits/pricing` -> `List[ModelPricing]` — List token and GPU pricing rates.
- `POST /api/ai-credits/pricing` -> `ModelPricing` — Register or update custom model/GPU pricing.
- `POST /api/ai-credits/estimate` -> `CostEstimateResult` — Estimate USD and credit cost for token usage.
- `POST /api/ai-credits/estimate-gpu` -> `GpuEstimateResult` — Estimate USD and credit cost for GPU/compute seconds.
- `GET /api/ai-credits/accounts` -> `List[CreditBalance]` — List accounts and their balances.
- `GET /api/ai-credits/balance/{account_id}` -> `CreditBalance` — Get total, reserved, and available credit balance.
- `GET /api/ai-credits/history/{account_id}` -> `LedgerHistoryResponse` — Get balance and filtered usage events.
- `GET /api/ai-credits/summary/{account_id}` -> `UsageSummaryResponse` — Get aggregated spend, quota status, and per-model breakdown.
- `POST /api/ai-credits/top-up` -> `UsageEvent` — Atomically credit an account (supports `idempotency_key`).
- `POST /api/ai-credits/debit` -> `UsageEvent` — Atomically debit an account if sufficient credits & quota exist.
- `POST /api/ai-credits/refund` -> `UsageEvent` — Atomically refund credits for failed or cancelled jobs.
- `POST /api/ai-credits/reserve` -> `ReservationRecord` — Atomically hold credits before an AI/GPU invocation.
- `POST /api/ai-credits/capture` -> `ReservationRecord` — Capture actual credits from a hold and release the remainder.
- `POST /api/ai-credits/release` -> `ReservationRecord` — Release an active hold without debiting.
- `POST /api/ai-credits/transfer` -> `TransferResult` — Atomically transfer credits between two accounts.
- `GET /api/ai-credits/quota/{account_id}` -> `AccountQuota` — Get daily/monthly spend caps and low-balance threshold.
- `PUT /api/ai-credits/quota/{account_id}` -> `AccountQuota` — Update daily/monthly spend caps and low-balance threshold.

## TypeScript Exports (`@workspace/ai-credits`)
- **Functions**: `createAiCreditsClient`, `getPackageMeta`, `formatCredits`, `formatUsd`, `creditsToUsd`, `usdToCredits`, `hasSufficientCredits`, `isLowBalance`
- **Constants**: `CREDITS_PER_USD`
- **Types**: `AccountQuota`, `CaptureReservationRequest`, `CostEstimateRequest`, `CostEstimateResult`, `CreditBalance`, `CreditsHealthStatus`, `GpuEstimateRequest`, `GpuEstimateResult`, `LedgerHistoryResponse`, `LedgerTransactionRequest`, `ModelPricing`, `ModelUsageBreakdown`, `PackageMeta`, `QuotaUpdateRequest`, `ReleaseReservationRequest`, `ReservationRecord`, `ReservationRequest`, `TransferRequest`, `TransferResult`, `UsageEvent`, `UsageSummaryResponse`

## Quick Start

```ts
import { createAiCreditsClient, formatCredits, hasSufficientCredits } from '@workspace/ai-credits';

const credits = createAiCreditsClient();
const summary = await credits.getSummary('user-1');
```

```python
from ai_credits.external import router, CreditLedger, estimate_cost, estimate_gpu_cost, get_default_ledger
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_ai_credits.py` |
| **Demo Run** | `python Preview/run_ai_credits.py --demo` |
| **JSON Demo** | `python Preview/run_ai_credits.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
