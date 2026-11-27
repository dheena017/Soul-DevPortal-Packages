"""Core internal engine for ai-dubbing: model registry, timing alignment, subtitle I/O, and FFmpeg filter builder."""

import re
import shlex
from typing import Dict, List, Optional
from .models import (
    DubbingModelSpec,
    DubbingPlanRequest,
    DubbingPlanResult,
    DubbingSegmentPlan,
    DubbingStage,
    FfmpegMixPlan,
    FfmpegMixRequest,
    SubtitleFormat,
    TranscriptSegment,
)

_DUBBING_MODELS: Dict[str, DubbingModelSpec] = {
    "faster-whisper": DubbingModelSpec(
        id="faster-whisper",
        name="faster-whisper",
        stage=DubbingStage.ASR,
        languages=["en", "es", "fr", "de", "ja", "zh", "hi", "pt"],
        min_vram_gb=4.0,
        is_local=True,
        notes="CTranslate2-accelerated Whisper ASR with word-level timestamps.",
    ),
    "qwen3-asr": DubbingModelSpec(
        id="qwen3-asr",
        name="Qwen3-ASR",
        stage=DubbingStage.ASR,
        languages=["en", "zh", "ja", "ko", "es", "fr", "de"],
        min_vram_gb=6.0,
        is_local=True,
        notes="Multilingual ASR strong on East Asian and code-switched speech.",
    ),
    "kokoro-82m": DubbingModelSpec(
        id="kokoro-82m",
        name="Kokoro 82M",
        stage=DubbingStage.TTS,
        languages=["en", "es", "fr", "ja", "zh"],
        supports_voice_cloning=False,
        min_vram_gb=2.0,
        is_local=True,
        notes="Lightweight 82M-parameter preset-voice TTS for low-VRAM environments.",
    ),
    "xtts": DubbingModelSpec(
        id="xtts",
        name="XTTS",
        stage=DubbingStage.TTS,
        languages=["en", "es", "fr", "de", "it", "pt", "pl", "tr", "ru", "nl", "cs", "ar", "zh", "ja", "hi"],
        supports_voice_cloning=True,
        min_vram_gb=4.0,
        is_local=True,
        notes="Cross-lingual zero-shot voice cloning TTS from short reference clips.",
    ),
    "chatterbox-tts": DubbingModelSpec(
        id="chatterbox-tts",
        name="Chatterbox TTS",
        stage=DubbingStage.TTS,
        languages=["en", "es", "fr", "de", "ja", "zh", "hi", "pt", "ko", "ar"],
        supports_voice_cloning=True,
        min_vram_gb=4.0,
        is_local=True,
        notes="Expressive open-weight voice cloning TTS with emotion/exaggeration control.",
    ),
    "ai-router": DubbingModelSpec(
        id="ai-router",
        name="ai-router",
        stage=DubbingStage.TRANSLATION,
        languages=["en", "es", "fr", "de", "ja", "zh", "hi", "pt", "ko", "ar"],
        min_vram_gb=0.0,
        is_local=False,
        notes="Cloud LLM translation router with context-aware dubbing length hints.",
    ),
    "argostranslate": DubbingModelSpec(
        id="argostranslate",
        name="Argos Translate",
        stage=DubbingStage.TRANSLATION,
        languages=["en", "es", "fr", "de", "ja", "zh", "hi", "pt", "ko", "ar", "ru", "it"],
        min_vram_gb=0.0,
        is_local=True,
        notes="Offline neural machine translation using local OpenNMT language packs.",
    ),
}

_CJK_CHAR_RE = re.compile(r"[\u3040-\u30ff\u3400-\u4dbf\u4e00-\u9fff\uac00-\ud7af]")
_TAG_RE = re.compile(r"<[^>]+>")
_SPEAKER_BRACKET_RE = re.compile(r"^\[([^\]]+)\]\s*(.+)$")
_SPEAKER_VTT_RE = re.compile(r"^<v\s+([^>]+)>(.+)$")
_TIMESTAMP_LINE_RE = re.compile(
    r"^\s*((?:\d{1,2}:)?\d{2}:\d{2}[,.]\d{3})\s*-->\s*((?:\d{1,2}:)?\d{2}:\d{2}[,.]\d{3})"
)


def list_dubbing_models(stage: Optional[DubbingStage] = None) -> List[DubbingModelSpec]:
    """List registered ASR, TTS, and translation models."""
    models = list(_DUBBING_MODELS.values())
    if stage is not None:
        models = [m for m in models if m.stage == stage]
    return models


def _validate_model_stage(model_id: str, expected_stage: DubbingStage) -> DubbingModelSpec:
    """Validate that a model ID exists in the registry and matches the expected pipeline stage."""
    key = model_id.lower()
    spec = _DUBBING_MODELS.get(key)
    if spec is None:
        raise ValueError(f"Unknown {expected_stage.value.upper()} model '{model_id}'.")
    if spec.stage != expected_stage:
        raise ValueError(
            f"Model '{model_id}' is registered for '{spec.stage.value}', not '{expected_stage.value}'."
        )
    return spec


def build_atempo_chain(speed_ratio: float) -> str:
    """Build an FFmpeg-valid atempo filter chain (each stage constrained to [0.5, 2.0])."""
    if speed_ratio <= 0:
        raise ValueError("speed_ratio must be positive")
    if abs(speed_ratio - 1.0) < 1e-3:
        return "atempo=1.0"

    stages: List[str] = []
    remaining = float(speed_ratio)
    while remaining > 2.0:
        stages.append("atempo=2.0")
        remaining /= 2.0
    while remaining < 0.5:
        stages.append("atempo=0.5")
        remaining /= 0.5
    stages.append(f"atempo={remaining:.4f}".rstrip("0").rstrip("."))
    return ",".join(stages)


def estimate_tts_duration_ms(text: str, wpm: int, lang: str = "en") -> int:
    """Estimate spoken TTS duration in milliseconds, supporting both spaced and CJK scripts."""
    cjk_chars = len(_CJK_CHAR_RE.findall(text))
    non_cjk_text = _CJK_CHAR_RE.sub(" ", text)
    words = len(re.findall(r"\S+", non_cjk_text))

    if cjk_chars > 0 and words == 0:
        # Typical CJK speech rate is ~4.0 characters/sec at 145 WPM equivalent.
        chars_per_min = max(120.0, (wpm / 145.0) * 240.0)
        ms = (cjk_chars / chars_per_min) * 60_000
    else:
        effective_words = words + (cjk_chars / 2.0)
        effective_words = max(1.0, effective_words)
        ms = (effective_words / wpm) * 60_000

    return max(250, int(round(ms)))


def build_segments_filter_complex(segments: List[DubbingSegmentPlan]) -> str:
    """Build an FFmpeg filter_complex string placing each dubbed segment at its source_start_ms."""
    if not segments:
        return ""

    chains: List[str] = []
    labels: List[str] = []
    for idx, seg in enumerate(segments):
        label = f"[dub{idx}]"
        filters: List[str] = []
        if seg.needs_time_stretch and seg.ffmpeg_atempo_filter != "atempo=1.0":
            filters.append(seg.ffmpeg_atempo_filter)
        if seg.source_start_ms > 0:
            filters.append(f"adelay={seg.source_start_ms}|{seg.source_start_ms}")
        filter_body = ",".join(filters) if filters else "anull"
        chains.append(f"[{idx}:a]{filter_body}{label}")
        labels.append(label)

    if len(labels) == 1:
        chains.append(f"{labels[0]}anull[dubbed_mix]")
    else:
        chains.append(f"{''.join(labels)}amix=inputs={len(labels)}:duration=longest:normalize=0[dubbed_mix]")

    return ";".join(chains)


def plan_dubbing(req: DubbingPlanRequest) -> DubbingPlanResult:
    """Compute per-segment TTS timing, speed-up ratios, and FFmpeg atempo/mix plans."""
    asr_spec = _validate_model_stage(req.asr_model, DubbingStage.ASR)
    tts_spec = _validate_model_stage(req.tts_model, DubbingStage.TTS)
    trans_spec = _validate_model_stage(req.translation_model, DubbingStage.TRANSLATION)

    warnings: List[str] = []
    src = req.source_lang.lower()
    tgt = req.target_lang.lower()

    if src not in asr_spec.languages:
        warnings.append(f"Source language '{req.source_lang}' is not listed for ASR model '{asr_spec.id}'.")
    if tgt not in tts_spec.languages:
        warnings.append(f"Target language '{req.target_lang}' is not listed for TTS model '{tts_spec.id}'.")
    if src not in trans_spec.languages or tgt not in trans_spec.languages:
        warnings.append(
            f"Language pair '{req.source_lang}->{req.target_lang}' may not be supported by '{trans_spec.id}'."
        )

    wants_cloning = req.voice_cloning or any(p.reference_audio for p in req.speaker_profiles)
    if wants_cloning and not tts_spec.supports_voice_cloning:
        warnings.append(
            f"Voice cloning requested, but TTS model '{tts_spec.id}' does not support voice cloning (use 'xtts' or 'chatterbox-tts')."
        )

    planned_segments: List[DubbingSegmentPlan] = []
    speakers_seen: List[str] = []
    total_source_ms = 0
    total_dubbed_ms = 0
    total_overflow_ms = 0
    max_ratio_used = 1.0
    prev_end_ms: Optional[int] = None

    for seg in req.segments:
        if seg.end_ms <= seg.start_ms:
            raise ValueError(f"Segment '{seg.id}' has end_ms <= start_ms.")

        if seg.speaker_id not in speakers_seen:
            speakers_seen.append(seg.speaker_id)

        gap_before_ms = 0 if prev_end_ms is None else seg.start_ms - prev_end_ms
        if prev_end_ms is not None and gap_before_ms < 0:
            warnings.append(
                f"Segment '{seg.id}' overlaps previous segment by {-gap_before_ms}ms."
            )
        prev_end_ms = seg.end_ms

        source_dur = seg.end_ms - seg.start_ms
        est_tts = estimate_tts_duration_ms(seg.text, req.target_wpm, lang=tgt)
        raw_ratio = est_tts / source_dur

        clamped_ratio = min(max(raw_ratio, req.min_speed_ratio), req.max_speed_ratio)
        if raw_ratio > req.max_speed_ratio:
            warnings.append(
                f"Segment '{seg.id}' requires {raw_ratio:.2f}x speed-up, clamped to {req.max_speed_ratio:.2f}x."
            )

        needs_stretch = abs(clamped_ratio - 1.0) >= 0.03
        atempo_filter = build_atempo_chain(clamped_ratio) if needs_stretch else "atempo=1.0"
        dubbed_dur = int(round(est_tts / clamped_ratio))
        overflow_ms = max(0, dubbed_dur - source_dur)

        total_source_ms += source_dur
        total_dubbed_ms += dubbed_dur
        total_overflow_ms += overflow_ms
        max_ratio_used = max(max_ratio_used, clamped_ratio)

        planned_segments.append(
            DubbingSegmentPlan(
                id=seg.id,
                speaker_id=seg.speaker_id,
                source_start_ms=seg.start_ms,
                source_end_ms=seg.end_ms,
                source_duration_ms=source_dur,
                target_text=seg.text,
                estimated_tts_ms=est_tts,
                dubbed_duration_ms=dubbed_dur,
                overflow_ms=overflow_ms,
                gap_before_ms=gap_before_ms,
                speed_ratio=round(clamped_ratio, 3),
                needs_time_stretch=needs_stretch,
                ffmpeg_atempo_filter=atempo_filter,
            )
        )

    filter_complex = build_segments_filter_complex(planned_segments)

    return DubbingPlanResult(
        asr_model=req.asr_model,
        tts_model=req.tts_model,
        translation_model=req.translation_model,
        source_lang=req.source_lang,
        target_lang=req.target_lang,
        speakers=speakers_seen,
        segments=planned_segments,
        total_source_ms=total_source_ms,
        total_dubbed_ms=total_dubbed_ms,
        total_overflow_ms=total_overflow_ms,
        max_speed_ratio_used=round(max_ratio_used, 3),
        ffmpeg_filter_complex=filter_complex,
        warnings=warnings,
    )


def _parse_timestamp_ms(ts: str) -> int:
    """Convert SRT/VTT timestamp (HH:MM:SS,mmm or MM:SS.mmm) to milliseconds."""
    normalized = ts.strip().replace(",", ".")
    parts = normalized.split(":")
    if len(parts) == 2:
        hours = 0
        minutes, sec_ms = parts
    elif len(parts) == 3:
        hours_str, minutes, sec_ms = parts
        hours = int(hours_str)
    else:
        raise ValueError(f"Invalid subtitle timestamp: '{ts}'")

    sec_str, ms_str = sec_ms.split(".")
    return ((hours * 3600) + (int(minutes) * 60) + int(sec_str)) * 1000 + int(ms_str)


def _format_srt_timestamp(ms: int) -> str:
    """Format milliseconds as HH:MM:SS,mmm for SRT output."""
    total_seconds, millis = divmod(max(0, ms), 1000)
    hours, rem = divmod(total_seconds, 3600)
    minutes, seconds = divmod(rem, 60)
    return f"{hours:02d}:{minutes:02d}:{seconds:02d},{millis:03d}"


def parse_subtitles(
    content: str,
    fmt: Optional[SubtitleFormat] = None,
    default_speaker_id: str = "speaker_1",
) -> List[TranscriptSegment]:
    """Parse SRT or WebVTT subtitle text into TranscriptSegment objects."""
    lines = content.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    detected_fmt = fmt
    if detected_fmt is None:
        detected_fmt = SubtitleFormat.VTT if lines and lines[0].strip().upper().startswith("WEBVTT") else SubtitleFormat.SRT

    segments: List[TranscriptSegment] = []
    i = 0
    counter = 1

    while i < len(lines):
        line = lines[i].strip()
        if not line or (detected_fmt == SubtitleFormat.VTT and line.upper().startswith(("WEBVTT", "NOTE", "STYLE", "REGION"))):
            i += 1
            continue

        match = _TIMESTAMP_LINE_RE.match(line)
        if not match:
            # Could be a numeric SRT cue index or VTT cue identifier; check next line for timestamps.
            if i + 1 < len(lines) and _TIMESTAMP_LINE_RE.match(lines[i + 1].strip()):
                i += 1
                match = _TIMESTAMP_LINE_RE.match(lines[i].strip())
            else:
                i += 1
                continue

        start_ms = _parse_timestamp_ms(match.group(1))
        end_ms = _parse_timestamp_ms(match.group(2))
        i += 1

        text_lines: List[str] = []
        while i < len(lines) and lines[i].strip():
            text_lines.append(lines[i].strip())
            i += 1

        raw_text = " ".join(text_lines).strip()
        if not raw_text or end_ms <= start_ms:
            continue

        speaker_id = default_speaker_id
        vtt_speaker = _SPEAKER_VTT_RE.match(raw_text)
        bracket_speaker = _SPEAKER_BRACKET_RE.match(raw_text)
        if vtt_speaker:
            speaker_id = vtt_speaker.group(1).strip()
            raw_text = vtt_speaker.group(2).strip()
        elif bracket_speaker:
            speaker_id = bracket_speaker.group(1).strip()
            raw_text = bracket_speaker.group(2).strip()

        clean_text = _TAG_RE.sub("", raw_text).strip()
        if not clean_text:
            continue

        segments.append(
            TranscriptSegment(
                id=f"seg-{counter}",
                start_ms=start_ms,
                end_ms=end_ms,
                text=clean_text,
                speaker_id=speaker_id,
            )
        )
        counter += 1

    if not segments:
        raise ValueError("No valid subtitle cues found in content.")
    return segments


def export_srt(segments: List[TranscriptSegment], include_speaker_prefix: bool = False) -> str:
    """Export TranscriptSegment items to standard SRT format."""
    blocks: List[str] = []
    for idx, seg in enumerate(segments, start=1):
        start_ts = _format_srt_timestamp(seg.start_ms)
        end_ts = _format_srt_timestamp(seg.end_ms)
        body = f"[{seg.speaker_id}] {seg.text}" if include_speaker_prefix else seg.text
        blocks.append(f"{idx}\n{start_ts} --> {end_ts}\n{body}")
    return "\n\n".join(blocks) + "\n"


def build_ffmpeg_mix_plan(req: FfmpegMixRequest) -> FfmpegMixPlan:
    """Build a complete FFmpeg CLI argument list and filter_complex graph for mixing dubbed segments."""
    segments = req.plan.segments
    if not segments:
        raise ValueError("Cannot build FFmpeg mix plan for empty segment list.")

    args: List[str] = ["ffmpeg", "-y"]
    for seg in segments:
        args.extend(["-i", f"seg_{seg.id}.wav"])

    filter_complex = build_segments_filter_complex(segments)
    output_label = "[dubbed_mix]"

    if req.background_audio_input:
        bg_idx = len(segments)
        args.extend(["-i", req.background_audio_input])
        filter_complex = (
            f"{filter_complex};"
            f"[{bg_idx}:a]volume={req.duck_db}dB[bg_ducked];"
            f"[dubbed_mix][bg_ducked]amix=inputs=2:duration=longest:normalize=0[final_mix]"
        )
        output_label = "[final_mix]"

    args.extend(["-filter_complex", filter_complex, "-map", output_label, req.output_path])
    command_preview = " ".join(shlex.quote(a) for a in args)

    return FfmpegMixPlan(
        filter_complex=filter_complex,
        command_args=args,
        command_preview=command_preview,
    )
