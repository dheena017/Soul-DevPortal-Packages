"""FastAPI public router for @workspace/audio-maker."""

from typing import List, Optional
from fastapi import APIRouter
from pydantic import BaseModel

from internal.engine import (
    list_engine_specs,
    list_sfx_presets,
    list_voice_presets,
    plan_dialogue_job,
    plan_music_job,
    plan_tts_job,
    recommend_engine,
    validate_ssml_or_text,
)
from internal.models import (
    DialoguePlanRequest,
    DialoguePlanResult,
    EngineRecommendRequest,
    EngineRecommendResult,
    EngineSpec,
    MusicRequest,
    SSMLValidationResult,
    SfxPreset,
    SynthesisJobPlan,
    TTSEngine,
    TTSRequest,
    VoicePreset,
)

router = APIRouter(prefix="/api/audio-maker", tags=["audio-maker"])


class ValidateTextBody(BaseModel):
    text: str
    is_ssml: bool = False
    speed: float = 1.0


@router.get("/models", response_model=List[EngineSpec])
async def get_models() -> List[EngineSpec]:
    """List supported local TTS and music generation engines."""
    return list_engine_specs()


@router.get("/voices", response_model=List[VoicePreset])
async def get_voices(
    engine: Optional[TTSEngine] = None,
    language: Optional[str] = None,
) -> List[VoicePreset]:
    """List built-in TTS voice presets, optionally filtered by engine or language."""
    return list_voice_presets(engine=engine, language=language)


@router.get("/sfx-presets", response_model=List[SfxPreset])
async def get_sfx_presets() -> List[SfxPreset]:
    """List Tone.js / Web Audio synthesizer SFX presets."""
    return list_sfx_presets()


@router.post("/tts/validate", response_model=SSMLValidationResult)
async def validate_tts_input(body: ValidateTextBody) -> SSMLValidationResult:
    """Validate SSML or plain text and estimate speech duration."""
    return validate_ssml_or_text(body.text, is_ssml=body.is_ssml, speed=body.speed)


@router.post("/tts/plan", response_model=SynthesisJobPlan)
async def create_tts_plan(req: TTSRequest) -> SynthesisJobPlan:
    """Create a chunked TTS synthesis execution plan."""
    return plan_tts_job(req)


@router.post("/tts/dialogue-plan", response_model=DialoguePlanResult)
async def create_dialogue_plan(req: DialoguePlanRequest) -> DialoguePlanResult:
    """Create a timed multi-speaker dialogue synthesis timeline."""
    return plan_dialogue_job(req)


@router.post("/music/plan", response_model=SynthesisJobPlan)
async def create_music_plan(req: MusicRequest) -> SynthesisJobPlan:
    """Create a music/SFX generation execution plan."""
    return plan_music_job(req)


@router.post("/recommend", response_model=EngineRecommendResult)
async def get_engine_recommendation(req: EngineRecommendRequest) -> EngineRecommendResult:
    """Recommend the best local TTS or music engine for VRAM and feature constraints."""
    return recommend_engine(req)
