"""FastAPI public router for @workspace/audio-editor."""

from typing import Dict, List
from fastapi import APIRouter
from pydantic import BaseModel

from internal.engine import (
    EFFECT_PRESETS,
    compute_waveform_peaks,
    detect_silence_regions,
    plan_edit_graph,
    validate_regions,
)
from internal.models import (
    DSPNode,
    EditGraphPlan,
    EditGraphRequest,
    RegionSelection,
    RegionValidationResult,
    SilenceDetectRequest,
    SilenceDetectResult,
    WaveformPeaksRequest,
    WaveformPeaksResult,
)

router = APIRouter(prefix="/api/audio-editor", tags=["audio-editor"])


class RegionValidateBody(BaseModel):
    source_duration_sec: float
    regions: List[RegionSelection]


@router.get("/effects/presets", response_model=Dict[str, List[DSPNode]])
async def get_effect_presets() -> Dict[str, List[DSPNode]]:
    """Return built-in Pedalboard/FFmpeg DSP effect chain presets."""
    return EFFECT_PRESETS


@router.post("/regions/validate", response_model=RegionValidationResult)
async def validate_region_list(body: RegionValidateBody) -> RegionValidationResult:
    """Validate waveform trim/fade regions."""
    return validate_regions(body.regions, body.source_duration_sec)


@router.post("/graph/compile", response_model=EditGraphPlan)
async def compile_graph(req: EditGraphRequest) -> EditGraphPlan:
    """Compile an edit graph into FFmpeg -af/filter_complex filters and Pedalboard stages."""
    return plan_edit_graph(req)


@router.post("/waveform/peaks", response_model=WaveformPeaksResult)
async def get_waveform_peaks(req: WaveformPeaksRequest) -> WaveformPeaksResult:
    """Downsample PCM samples into min/max/RMS buckets with dBFS and clipping stats."""
    return compute_waveform_peaks(req)


@router.post("/silence/detect", response_model=SilenceDetectResult)
async def detect_silence(req: SilenceDetectRequest) -> SilenceDetectResult:
    """Detect silent spans and derive non-silent keep regions."""
    return detect_silence_regions(req)
