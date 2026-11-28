# @workspace/ai-agents — LLM & AI Agents

> **Domain**: 0. Core AI Orchestration · **Layer**: Layer 1 · **Python**: `workspace-ai-agents`

Unified LLM & agent orchestration layer for scriptwriting, shot-list planning, prompt enhancement, structured JSON extraction, SSE streaming, and SQLite WAL run tracking across Gemini, OpenAI, and Anthropic.

## What Is `@workspace/ai-agents` Used For?
- **Scriptwriting & Shot Lists**: Break creative concepts into numbered camera shots (`build_shot_list_plan`) with lens/angle, duration, and audio cues.
- **Prompt Enhancement**: Expand short user ideas into studio-grade video, image, or screenplay prompts (`enhance_prompt`) with matching system instructions.
- **Structured JSON Agents**: Parse and validate JSON payloads out of LLM responses (`extract_structured_json`) for downstream pipelines.
- **Real-Time SSE Streaming**: Emit `text-delta` and `finish` Server-Sent Events (`format_sse_event`) compatible with `@ai-sdk/react` and native `EventSource`.
- **SQLite WAL Run History**: Log every agent run, token count, latency, and JSON output in SQLite WAL (`AgentRunStore`).

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `@ai-sdk/react`, native `EventSource`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `httpx`, `pydantic-ai`, `google-genai`, `openai`, `anthropic`

## Python Exports (`ai_agents.external`)

- **Functions & Store**: `list_llm_providers`, `list_agent_models`, `enhance_prompt`, `extract_structured_json`, `build_shot_list_plan`, `format_sse_event`, `AgentRunStore`, `get_capabilities`, `router`
- **Models**: `AgentModelSpec`, `AgentRunRecord`, `AgentRunRequest`, `CapabilityReport`, `EnhancePromptRequest`, `EnhancePromptResult`, `LLMProvider`, `PromptTaskType`, `ShotItem`, `ShotListPlan`

```python
from ai_agents.external import (
    AgentRunStore,
    build_shot_list_plan,
    enhance_prompt,
    format_sse_event,
    list_agent_models,
    router,
)
```

## FastAPI Routes (`/api/ai-agents`)

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/api/ai-agents/health` | Package readiness and installed optional engines. |
| `GET` | `/api/ai-agents/providers` | Check installed LLM SDKs (`pydantic-ai`, `google-genai`, `openai`, `anthropic`). |
| `GET` | `/api/ai-agents/models` | List supported LLM models, context windows, and pricing. |
| `POST` | `/api/ai-agents/enhance-prompt` | Enhance a raw prompt with studio task instructions and pacing cues. |
| `GET` | `/api/ai-agents/shot-list/plan` | Generate a structured shot-list scaffold for a creative concept. |
| `POST` | `/api/ai-agents/runs` | Record an LLM agent execution in SQLite WAL. |
| `GET` | `/api/ai-agents/runs` | List recent LLM agent runs. |
| `GET` | `/api/ai-agents/stream/demo` | Stream SSE `text-delta` and `finish` events. |

## TypeScript Exports (`@workspace/ai-agents`)

- **Functions**: `getPackageMeta`, `listAgentModels`, `enhancePrompt`, `planShotList`, `createAgentRun`, `listAgentRuns`

```ts
import { listAgentModels, enhancePrompt, planShotList, createAgentRun } from '@workspace/ai-agents';
```

## Testing

```bash
python tests/test_internal.py
python tests/test_external.py
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_ai_agents.py` |
| **Demo Run** | `python Preview/run_ai_agents.py --demo` |
| **JSON Demo** | `python Preview/run_ai_agents.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
