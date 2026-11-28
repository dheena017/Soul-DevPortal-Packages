"""Isolated public facade and FastAPI route tests for ai-agents."""

import sys
from pathlib import Path
from fastapi import FastAPI
from fastapi.testclient import TestClient

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from external import (
    AgentRunStore,
    build_shot_list_plan,
    enhance_prompt,
    extract_structured_json,
    format_sse_event,
    get_capabilities,
    list_agent_models,
    list_llm_providers,
    router,
)


def test_fastapi_routes() -> None:
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    assert client.get("/api/ai-agents/health").status_code == 200
    assert client.get("/api/ai-agents/providers").status_code == 200
    assert len(client.get("/api/ai-agents/models").json()) >= 4

    enh = client.post(
        "/api/ai-agents/enhance-prompt",
        json={"prompt": "hero reveal", "task_type": "shot_list"},
    )
    assert enh.status_code == 200
    assert "hero reveal" in enh.json()["enhanced_prompt"]

    shots = client.get("/api/ai-agents/shot-list/plan?concept=demo&num_shots=2")
    assert shots.status_code == 200
    assert len(shots.json()["shots"]) == 2

    run = client.post(
        "/api/ai-agents/runs",
        json={"agent_role": "director", "model_id": "gpt-4o", "prompt": "scene 1"},
    )
    assert run.status_code == 200
    assert len(client.get("/api/ai-agents/runs").json()) >= 1


def test_preview_runner() -> None:
    """Verify Preview/run_ai_agents.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_ai_agents.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_ai_agents", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    assert callable(get_capabilities)
    assert callable(list_llm_providers)
    assert callable(list_agent_models)
    assert callable(enhance_prompt)
    assert callable(extract_structured_json)
    assert callable(build_shot_list_plan)
    assert callable(format_sse_event)
    assert AgentRunStore is not None
    test_fastapi_routes()
    print("OK external: ai-agents")
