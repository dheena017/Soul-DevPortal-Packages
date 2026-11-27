"""Isolated internal unit tests for ai-agents."""

import sys
import tempfile
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.agent_registry import format_sse_event, list_llm_providers
from internal.engine import (
    AgentRunStore,
    build_capability_report,
    build_shot_list_plan,
    enhance_prompt,
    extract_structured_json,
    list_agent_models,
)
from internal.models import AgentRunRequest, EnhancePromptRequest, LLMProvider, PromptTaskType


def test_models_and_providers() -> None:
    providers = list_llm_providers()
    assert "pydantic-ai" in providers
    assert len(list_agent_models()) >= 4
    assert len(list_agent_models(provider=LLMProvider.GEMINI)) >= 2
    assert build_capability_report().package == "ai-agents"


def test_prompt_enhancer_and_json_extractor() -> None:
    res = enhance_prompt(
        EnhancePromptRequest(
            prompt="neon alley chase",
            task_type=PromptTaskType.VIDEO_PROMPT,
            tone="cyberpunk",
            target_duration_sec=10,
        )
    )
    assert "neon alley chase" in res.enhanced_prompt
    assert "camera movement" in res.enhanced_prompt

    parsed = extract_structured_json('```json\n{"scene": 1, "title": "Intro"}\n```')
    assert parsed["scene"] == 1


def test_shot_list_and_sse_and_store() -> None:
    plan = build_shot_list_plan("product launch", num_shots=3, total_duration_sec=12.0)
    assert len(plan.shots) == 3
    assert plan.shots[0].duration_sec == 4.0

    sse = format_sse_event("text-delta", {"delta": "hello"})
    assert sse.startswith("event: text-delta\n")

    with tempfile.TemporaryDirectory() as tmp:
        store = AgentRunStore(Path(tmp) / "runs.db")
        run = store.record_run(
            AgentRunRequest(
                agent_role="scriptwriter",
                model_id="gemini-2.5-flash",
                prompt="write intro",
                output_json={"ok": True},
                tokens_used=120,
                latency_ms=42.5,
            )
        )
        assert run.tokens_used == 120
        assert len(store.list_runs()) == 1
        store.close()


if __name__ == "__main__":
    test_models_and_providers()
    test_prompt_enhancer_and_json_extractor()
    test_shot_list_and_sse_and_store()
    print("OK internal: ai-agents")
