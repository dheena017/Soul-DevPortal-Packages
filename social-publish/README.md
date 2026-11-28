# @workspace/social-publish — Social Publishing & Scheduler

> **Domain**: 9. Studio Workflow & Delivery · **Layer**: Layer 2 · **Python**: `workspace-social-publish`

Calendar scheduler backed by APScheduler SQLite job store.

## What Is `@workspace/social-publish` Used For?

- **Multi-Platform Spec Discovery**: Inspect duration limits, caption character caps, hashtag limits, and recommended aspect ratios for YouTube Shorts, TikTok, Instagram Reels, X/Twitter, and LinkedIn.
- **Pre-Publish Asset & Caption Validation**: Validate video dimensions, duration, file size, and required titles against each target platform before scheduling.
- **Automated Caption & Hashtag Formatting**: Normalize hashtags and truncate or flag over-limit captions per platform in a single `PublishPlan` response.
- **Social Calendar Readiness**: Power `react-day-picker` scheduling UIs and APScheduler background publishers with deterministic per-platform readiness checks.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `react-day-picker`, `zod`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `httpx`, `apscheduler`, `google-api-python-client`

## Python Exports (`external/__init__.py`)

- `PLATFORM_SPECS`
- `FormattedPost`
- `PlatformSpec`
- `PlatformValidationIssue`
- `PublishAssetSpec`
- `PublishPlan`
- `PublishPostRequest`
- `SocialPlatform`
- `format_caption`
- `list_platform_specs`
- `plan_social_publish`
- `router`

## FastAPI Routes (`/api/social-publish`)

| Method | Path | Response Model | Description |
| --- | --- | --- | --- |
| `GET` | `/api/social-publish/platforms` | `List[PlatformSpec]` | List supported social platforms and their media/caption constraints. |
| `POST` | `/api/social-publish/plan` | `PublishPlan` | Validate and format a multi-platform social publish plan. |

## TypeScript Exports (`@workspace/social-publish`)

Re-exports all types from `external/client/types.ts` plus:

- `getPackageMeta`
- `listPlatforms`
- `planSocialPublish`

## Quick Start

```ts
import { getPackageMeta, listPlatforms, planSocialPublish } from '@workspace/social-publish';
```

```python
from social_publish.external import router, list_platform_specs, plan_social_publish, format_caption
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_social_publish.py` |
| **Demo Run** | `python Preview/run_social_publish.py --demo` |
| **JSON Demo** | `python Preview/run_social_publish.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
