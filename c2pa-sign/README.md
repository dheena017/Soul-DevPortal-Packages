# @workspace/c2pa-sign — Content Credentials & C2PA

> **Domain**: 9. Studio Workflow & Delivery · **Layer**: Layer 2 · **Python**: `workspace-c2pa-sign`

Client & Rust-backed C2PA provenance signing and verification.

## What Is `@workspace/c2pa-sign` Used For?

- **Content Credentials & Provenance Signing**: Generate structured C2PA manifests with SHA-256 asset digests, authoring assertions, edit actions, and HMAC-SHA256 signatures.
- **Tamper & Integrity Verification**: Verify a C2PA manifest against raw UTF-8 payloads or precomputed asset SHA-256 hashes to detect unauthorized edits or signature mismatches.
- **AI-Generated Media Disclosure**: Attach standardized `claim_generator` and action history metadata to exported images, audio, and video deliverables.
- **Publishing Gate Checks**: Validate provenance credentials in automated delivery pipelines before distributing assets externally.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `@contentauth/c2pa-web`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `c2pa-python`

## Python Exports (`external/__init__.py`)

- `C2PAAssertion`
- `C2PAClaimRequest`
- `C2PAManifest`
- `VerifyDigestRequest`
- `VerifyDigestResult`
- `build_c2pa_manifest`
- `compute_sha256_bytes`
- `router`
- `verify_c2pa_manifest`

## FastAPI Routes (`/api/c2pa-sign`)

| Method | Path | Response Model | Description |
| --- | --- | --- | --- |
| `POST` | `/api/c2pa-sign/manifest` | `C2PAManifest (201)` | Build and sign a C2PA Content Credentials manifest. |
| `POST` | `/api/c2pa-sign/verify` | `VerifyDigestResult` | Verify a C2PA manifest against an asset digest or UTF-8 payload. |

## TypeScript Exports (`@workspace/c2pa-sign`)

Re-exports all types from `external/client/types.ts` plus:

- `getPackageMeta`
- `buildC2PAManifest`
- `verifyC2PAManifest`

## Quick Start

```ts
import { getPackageMeta, buildC2PAManifest, verifyC2PAManifest } from '@workspace/c2pa-sign';
```

```python
from c2pa_sign.external import router, build_c2pa_manifest, verify_c2pa_manifest, compute_sha256_bytes
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_c2pa_sign.py` |
| **Demo Run** | `python Preview/run_c2pa_sign.py --demo` |
| **JSON Demo** | `python Preview/run_c2pa_sign.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
