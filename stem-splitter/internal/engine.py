"""Core Demucs/UVR stem separation planner and mute/solo mixdown compiler."""

from pathlib import Path
from typing import Dict, List

from .models import (
    MixdownPlan,
    SeparationModel,
    SeparationPlan,
    SeparationRequest,
    StemMixChannel,
    StemName,
)

MODEL_STEMS: Dict[SeparationModel, List[StemName]] = {
    SeparationModel.HTDEMUCS: [StemName.VOCALS, StemName.DRUMS, StemName.BASS, StemName.OTHER],
    SeparationModel.HTDEMUCS_FT: [StemName.VOCALS, StemName.DRUMS, StemName.BASS, StemName.OTHER],
    SeparationModel.HTDEMUCS_6S: [
        StemName.VOCALS,
        StemName.DRUMS,
        StemName.BASS,
        StemName.OTHER,
        StemName.GUITAR,
        StemName.PIANO,
    ],
    SeparationModel.MDX_EXTRA: [StemName.VOCALS, StemName.DRUMS, StemName.BASS, StemName.OTHER],
}

MODEL_VRAM_MB: Dict[SeparationModel, int] = {
    SeparationModel.HTDEMUCS: 2800,
    SeparationModel.HTDEMUCS_FT: 3400,
    SeparationModel.HTDEMUCS_6S: 4200,
    SeparationModel.MDX_EXTRA: 3100,
}


def list_model_capabilities() -> Dict[str, List[str]]:
    return {m.value: [s.value for s in stems] for m, stems in MODEL_STEMS.items()}


def plan_separation(req: SeparationRequest) -> SeparationPlan:
    """Validate requested stems against the separation model and build a Demucs/UVR plan."""
    supported = MODEL_STEMS[req.model]
    warnings: List[str] = []
    valid_stems: List[StemName] = []
    for s in req.stems:
        if s in supported:
            valid_stems.append(s)
        else:
            warnings.append(f"Stem '{s.value}' is not supported by {req.model.value} (use htdemucs_6s for guitar/piano).")

    base_name = Path(req.input_path).stem or "track"
    output_files = {s.value: f"{base_name}_{s.value}.{req.output_format}" for s in valid_stems}

    # Demucs default segment ~7.8s with overlap step
    step_sec = max(1.0, 7.8 * (1.0 - req.overlap))
    chunk_count = max(1, int((req.duration_sec + step_sec - 0.001) // step_sec))

    cli_args = [
        "-n",
        req.model.value,
        "--shifts",
        str(req.shifts),
        "--overlap",
        f"{req.overlap:.2f}",
    ]
    if len(valid_stems) == 2 and StemName.VOCALS in valid_stems:
        cli_args.extend(["--two-stems", "vocals"])
    cli_args.append(req.input_path)

    return SeparationPlan(
        model=req.model,
        supported_stems=supported,
        requested_stems=valid_stems,
        output_files=output_files,
        chunk_count=chunk_count,
        estimated_vram_mb=MODEL_VRAM_MB[req.model],
        cli_args=cli_args,
        warnings=warnings,
    )


def compile_stem_mixdown(channels: List[StemMixChannel]) -> MixdownPlan:
    """Resolve mute/solo states and build an FFmpeg amix filter_complex graph."""
    any_solo = any(ch.solo for ch in channels)
    active: List[StemMixChannel] = []
    for ch in channels:
        if ch.muted:
            continue
        if any_solo and not ch.solo:
            continue
        active.append(ch)

    if not active:
        return MixdownPlan(active_stems=[], channel_gains_linear={}, ffmpeg_filter_complex="anullsrc=r=44100:cl=stereo[out]")

    gains_linear: Dict[str, float] = {}
    filter_parts: List[str] = []
    labels: List[str] = []

    for idx, ch in enumerate(active):
        lin = round(10.0 ** (ch.gain_db / 20.0), 4)
        gains_linear[ch.stem.value] = lin
        # Equal-power pan law approximation for FFmpeg stereotools/pan
        left_w = round(min(1.0, 1.0 - max(0.0, ch.pan)) * lin, 4)
        right_w = round(min(1.0, 1.0 + min(0.0, ch.pan)) * lin, 4)
        lbl = f"s{idx}"
        labels.append(f"[{lbl}]")
        filter_parts.append(f"[{idx}:a]pan=stereo|c0={left_w}*c0|c1={right_w}*c1[{lbl}]")

    amix = f"{''.join(labels)}amix=inputs={len(active)}:duration=longest:normalize=0[out]"
    filter_parts.append(amix)

    return MixdownPlan(
        active_stems=[ch.stem for ch in active],
        channel_gains_linear=gains_linear,
        ffmpeg_filter_complex=";".join(filter_parts),
    )
