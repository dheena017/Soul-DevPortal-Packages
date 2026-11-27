"""Core internal engine for ai-agents: model catalog, prompt enhancement, shot-list planning, JSON extraction, and SQLite WAL run store."""

from __future__ import annotations

import importlib.util
import json
import re
import sqlite3
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

from .models import (
    AgentModelSpec,
    AgentRunRecord,
    AgentRunRequest,
    CapabilityReport,
    EnhancePromptRequest,
    EnhancePromptResult,
    LLMProvider,
    PromptTaskType,
    ShotItem,
    ShotListPlan,
)

_PROBE_MODULES = ["fastapi", "pydantic", "httpx", "pydantic_ai", "google_genai", "openai", "anthropic"]

_AGENT_MODELS: Dict[str, AgentModelSpec] = {
    "gemini-2.5-pro": AgentModelSpec(
        id="gemini-2.5-pro",
        provider=LLMProvider.GEMINI,
        display_name="Gemini 2.5 Pro",
        context_window=1_000_000,
        input_cost_per_1m=1.25,
        output_cost_per_1m=10.0,
    ),
    "gemini-2.5-flash": AgentModelSpec(
        id="gemini-2.5-flash",
        provider=LLMProvider.GEMINI,
        display_name="Gemini 2.5 Flash",
        context_window=1_000_000,
        input_cost_per_1m=0.15,
        output_cost_per_1m=0.60,
    ),
    "gpt-4o": AgentModelSpec(
        id="gpt-4o",
        provider=LLMProvider.OPENAI,
        display_name="GPT-4o",
        context_window=128_000,
        input_cost_per_1m=2.50,
        output_cost_per_1m=10.0,
    ),
    "claude-3-7-sonnet": AgentModelSpec(
        id="claude-3-7-sonnet",
        provider=LLMProvider.ANTHROPIC,
        display_name="Claude 3.7 Sonnet",
        context_window=200_000,
        input_cost_per_1m=3.00,
        output_cost_per_1m=15.0,
    ),
}

_SYSTEM_INSTRUCTIONS: Dict[PromptTaskType, str] = {
    PromptTaskType.SCRIPTWRITING: "You are a screenplay writer. Output structured Fountain scenes with clear action lines and dialogue.",
    PromptTaskType.SHOT_LIST: "You are a film director of photography. Break scenes into numbered camera shots with lens, angle, and timing.",
    PromptTaskType.VIDEO_PROMPT: "Expand the concept into a vivid video-generation prompt specifying camera motion, lighting, and subject action.",
    PromptTaskType.IMAGE_PROMPT: "Expand the concept into a detailed still-image prompt with composition, lens, lighting, and material cues.",
    PromptTaskType.GENERAL: "You are a precise studio AI assistant. Return concise, structured responses.",
}


def probe_engines() -> Dict[str, bool]:
    """Check which optional/core Python engines are installed in the active environment."""
    return {mod: importlib.util.find_spec(mod.split(".")[0]) is not None for mod in _PROBE_MODULES}


def build_capability_report() -> CapabilityReport:
    return CapabilityReport(available_engines=probe_engines())


def list_agent_models(provider: Optional[LLMProvider] = None) -> List[AgentModelSpec]:
    """List supported LLM models across Gemini, OpenAI, and Anthropic."""
    models = list(_AGENT_MODELS.values())
    if provider is not None:
        models = [m for m in models if m.provider == provider]
    return models


def enhance_prompt(req: EnhancePromptRequest) -> EnhancePromptResult:
    """Enhance a raw user prompt with studio task directives and pacing cues."""
    clean = req.prompt.strip()
    if not clean:
        raise ValueError("Prompt cannot be empty.")

    parts = [clean, f"Style/Tone: {req.tone}"]
    if req.target_duration_sec:
        parts.append(f"Target Duration: {req.target_duration_sec}s")
    if req.task_type == PromptTaskType.VIDEO_PROMPT:
        parts.append("Include camera movement, volumetric lighting, and temporal continuity.")
    elif req.task_type == PromptTaskType.IMAGE_PROMPT:
        parts.append("Specify focal length, color palette, and surface textures.")
    elif req.task_type == PromptTaskType.SHOT_LIST:
        parts.append("Provide numbered shots with camera angle, duration, and audio cues.")

    return EnhancePromptResult(
        original_prompt=clean,
        enhanced_prompt=" | ".join(parts),
        system_instruction=_SYSTEM_INSTRUCTIONS[req.task_type],
        task_type=req.task_type,
    )


def extract_structured_json(raw_text: str) -> Dict[str, Any]:
    """Extract and parse JSON from raw LLM output (stripping markdown code fences)."""
    cleaned = raw_text.strip()
    fence_match = re.search(r"```(?:json)?\s*([\s\S]*?)```", cleaned, re.IGNORECASE)
    if fence_match:
        cleaned = fence_match.group(1).strip()
    parsed = json.loads(cleaned)
    if not isinstance(parsed, dict):
        raise ValueError("Expected top-level JSON object.")
    return parsed


def build_shot_list_plan(concept: str, num_shots: int = 3, total_duration_sec: float = 15.0) -> ShotListPlan:
    """Generate a deterministic structured shot-list scaffold for a concept."""
    angles = ["Wide Establishing", "Medium Tracking", "Close-Up Detail", "Over-The-Shoulder", "Low-Angle Hero"]
    per_shot = round(total_duration_sec / max(1, num_shots), 2)
    shots = [
        ShotItem(
            shot_number=idx + 1,
            camera_angle=angles[idx % len(angles)],
            visual_description=f"{concept.strip()} — beat {idx + 1}",
            duration_sec=per_shot,
            audio_cue="Ambient score" if idx == 0 else "Voiceover / SFX transition",
        )
        for idx in range(max(1, num_shots))
    ]
    return ShotListPlan(title=concept.strip()[:60], total_duration_sec=total_duration_sec, shots=shots)


class AgentRunStore:
    """SQLite WAL-backed store for LLM agent runs and structured JSON outputs."""

    def __init__(self, db_path: str | Path = ":memory:") -> None:
        self.db_path = str(db_path)
        self._conn = sqlite3.connect(self.db_path, check_same_thread=False)
        self._conn.row_factory = sqlite3.Row
        if self.db_path != ":memory:":
            self._conn.execute("PRAGMA journal_mode=WAL;")
            self._conn.execute("PRAGMA synchronous=NORMAL;")
        self._conn.execute(
            """
            CREATE TABLE IF NOT EXISTS agent_runs (
                run_id TEXT PRIMARY KEY,
                agent_role TEXT NOT NULL,
                model_id TEXT NOT NULL,
                prompt TEXT NOT NULL,
                output_json TEXT,
                tokens_used INTEGER NOT NULL,
                latency_ms REAL NOT NULL,
                created_at TEXT NOT NULL
            )
            """
        )
        self._conn.commit()

    def record_run(self, req: AgentRunRequest) -> AgentRunRecord:
        run = AgentRunRecord(
            run_id=f"run_{uuid.uuid4().hex[:12]}",
            agent_role=req.agent_role,
            model_id=req.model_id,
            prompt=req.prompt,
            output_json=req.output_json,
            tokens_used=req.tokens_used,
            latency_ms=req.latency_ms,
            created_at=datetime.now(timezone.utc).isoformat(),
        )
        self._conn.execute(
            """
            INSERT INTO agent_runs (run_id, agent_role, model_id, prompt, output_json, tokens_used, latency_ms, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                run.run_id,
                run.agent_role,
                run.model_id,
                run.prompt,
                json.dumps(run.output_json) if run.output_json is not None else None,
                run.tokens_used,
                run.latency_ms,
                run.created_at,
            ),
        )
        self._conn.commit()
        return run

    def list_runs(self, limit: int = 25) -> List[AgentRunRecord]:
        rows = self._conn.execute(
            "SELECT * FROM agent_runs ORDER BY created_at DESC LIMIT ?",
            (limit,),
        ).fetchall()
        return [
            AgentRunRecord(
                run_id=r["run_id"],
                agent_role=r["agent_role"],
                model_id=r["model_id"],
                prompt=r["prompt"],
                output_json=json.loads(r["output_json"]) if r["output_json"] else None,
                tokens_used=r["tokens_used"],
                latency_ms=r["latency_ms"],
                created_at=r["created_at"],
            )
            for r in rows
        ]

    def close(self) -> None:
        self._conn.close()
