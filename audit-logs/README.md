# @workspace/audit-logs — Audit & Compliance Logs

> **Domain**: 12. Security & Metering · **Layer**: Layer 2 · **Python**: `workspace-audit-logs`

Immutable SQLite WAL audit log viewer with PII masking, tamper-evident SHA-256 hash chaining, and NDJSON compliance export.

## What Is `@workspace/audit-logs` Used For?
- **Tamper-Evident Security Trail (`AuditLogger`)**: Stores every user/AI/admin action in SQLite WAL with `BEFORE UPDATE` / `BEFORE DELETE` triggers that block tampering.
- **Automatic PII & Secret Masking (`mask_pii_dict`)**: Redacts `api_key`, `password`, `bearer`, and `jwt` tokens before writing to disk.
- **Cryptographic Verification (`verify_chain`)**: Verifies the SHA-256 hash chain across all stored records.
- **Compliance Export (`export_ndjson`)**: Exports immutable NDJSON logs for SIEM / SOC2 archiving.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: React 19, Vite 8, Tailwind 4 (`@tanstack/react-table`)
- **Backend (FastAPI + SQLite WAL)**: FastAPI, SQLite WAL (`fastapi`, `pydantic`, `aiosqlite`)

## Python Exports (`audit_logs.external`)
- **Router**: `router`
- **Functions / Classes**: `AuditLogger`, `get_default_logger`, `get_health`, `mask_pii_dict`, `mask_sensitive_string`
- **Models / Enums**: `AuditEventInput`, `AuditHealthStatus`, `AuditQueryResult`, `AuditRecord`, `ChainVerifyResult`

## FastAPI Routes
- `GET /api/audit-logs/health` -> `AuditHealthStatus` — Report audit-logs service status.
- `POST /api/audit-logs/events` -> `AuditRecord` — Mask PII/secrets and append an immutable audit log record.
- `GET /api/audit-logs/events` -> `AuditQueryResult` — Query recent audit log records (`actor`, `limit`).
- `GET /api/audit-logs/verify-chain` -> `ChainVerifyResult` — Verify cryptographic hash chain integrity of stored audit logs.

## TypeScript Exports (`@workspace/audit-logs`)
- **Functions**: `getPackageMeta`, `maskSensitiveText`, `formatAuditSummary`
- **Types**: `AuditEventInput`, `AuditRecord`, `ChainVerifyResult`, `PackageMeta`

## Quick Start

```ts
import { getPackageMeta, maskSensitiveText, formatAuditSummary } from '@workspace/audit-logs';
```

```python
from audit_logs.external import router, AuditLogger, get_default_logger, mask_pii_dict
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_audit_logs.py` |
| **Demo Run** | `python Preview/run_audit_logs.py --demo` |
| **JSON Demo** | `python Preview/run_audit_logs.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
