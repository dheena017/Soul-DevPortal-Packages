"""FastAPI public router for @workspace/audio-analyzer."""

from typing import List
from fastapi import APIRouter, HTTPException

from internal.engine import estimate_musical_key, estimate_tempo_and_beats, summarize_spectrum
from internal.models import (
    BeatAnalysisRequest,
    BeatGridResult,
    KeyAnalysisRequest,
    KeyEstimateResult,
    SpectralSummary,
    SpectrumBin,
)

router = APIRouter(prefix="/api/audio-analyzer", tags=["audio-analyzer"])


@router.post("/analyze/beats", response_model=BeatGridResult)
async def analyze_beats(req: BeatAnalysisRequest) -> BeatGridResult:
    """Estimate BPM and synthesize a beat grid from onset timestamps."""
    try:
        return estimate_tempo_and_beats(req)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/analyze/key", response_model=KeyEstimateResult)
async def analyze_key(req: KeyAnalysisRequest) -> KeyEstimateResult:
    """Estimate musical key and Camelot wheel code from a 12-bin chromagram."""
    try:
        return estimate_musical_key(req.chroma_12)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/analyze/spectrum", response_model=SpectralSummary)
async def analyze_spectrum(bins: List[SpectrumBin]) -> SpectralSummary:
    """Compute spectral centroid, 85% rolloff, flatness, and peak frequency."""
    try:
        return summarize_spectrum(bins)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
