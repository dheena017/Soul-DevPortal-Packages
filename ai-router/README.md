# @workspace/ai-router — Multi-Model AI Router

> **Domain**: 0. Core AI Orchestration · **Layer**: Layer 1 · **Python**: `workspace-ai-router`

Unified FastAPI router dispatching AI workloads across Cloud APIs (`LiteLLM`, `fal.ai`, `Replicate`, `HeyGen`) and local GPUs (`@workspace/ai-local`), with multi-strategy routing, circuit breakers, and API key readiness checks.

## What Is `@workspace/ai-router` Used For?
- **Hybrid Cloud + Local Routing (`plan_route`)**: Automatically route `llm`, `image`, `video`, `audio`, `3d`, `avatar`, or `asr` tasks using `cost_optimized`, `quality_first`, `local_first`, or `low_latency` strategies.
- **Automatic Fallback & Circuit Breaker (`RouteHealthTracker`)**: Tracks consecutive failures and latency per provider, tripping the circuit breaker after failures so requests fail over to healthy fallbacks.
- **API Key Readiness (`check_provider_keys`)**: Safely inspects which provider keys (`OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, `GEMINI_API_KEY`, `FAL_KEY`, `REPLICATE_API_TOKEN`, `HEYGEN_API_KEY`) are set without exposing secrets.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `@tanstack/react-query`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `httpx`, `litellm`, `fal-client`, `replicate`

## Python Exports (`ai_router.external`)
- **Router & Tracker**: `router`, `RouteHealthTracker`
- **Functions**: `check_provider_keys`, `get_capabilities`, `plan_route`, `resolve_route`
- **Models**: `AITaskModality`, `CapabilityReport`, `ProviderHealthMetrics`, `RouteOutcomeRequest`, `RoutePlanRequest`, `RoutePlanResult`, `RouteTarget`, `RoutingStrategy`

```python
from ai_router.external import router, plan_route, RouteHealthTracker, check_provider_keys
```

## FastAPI Routes (`/api/ai-router`)
- `GET /api/ai-router/health` — Package readiness and installed optional engines.
- `GET /api/ai-router/providers/status` — Configured API keys (booleans) and circuit-breaker metrics.
- `POST /api/ai-router/route` — Resolve primary and fallback AI model route for a modality & strategy.
- `POST /api/ai-router/outcome` — Record provider call outcome (updates circuit breaker & avg latency).
- `GET /api/ai-router/metrics` — List latency and circuit-breaker health metrics per provider.

## TypeScript Exports (`@workspace/ai-router`)
- **Functions**: `getPackageMeta`, `planAIRoute`, `getRouterMetrics`

```ts
import { planAIRoute, getRouterMetrics } from '@workspace/ai-router';
```

## Testing

```bash
python tests/test_internal.py
python tests/test_external.py
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_ai_router.py` |
| **Demo Run** | `python Preview/run_ai_router.py --demo` |
| **JSON Demo** | `python Preview/run_ai_router.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
