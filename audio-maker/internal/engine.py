"""Core synthesis planning, SSML validation, voice/SFX presets, and dialogue planning for audio-maker."""

import re
import xml.etree.ElementTree as ET
from typing import Dict, List, Optional

from .models import (
    DialoguePlanRequest,
    DialoguePlanResult,
    DialogueSegment,
    EngineRecommendRequest,
    EngineRecommendResult,
    EngineSpec,
    MusicEngine,
    MusicRequest,
    SSMLValidationResult,
    SfxPreset,
    SynthesisJobPlan,
    TTSEngine,
    TTSRequest,
    VoicePreset,
)

ENGINE_SPECS: Dict[str, EngineSpec] = {
    TTSEngine.KOKORO_82M.value: EngineSpec(
        id=TTSEngine.KOKORO_82M.value,
        kind="tts",
        display_name="Kokoro 82M",
        native_sample_rate_hz=24000,
        supports_voice_cloning=False,
        supports_ssml=True,
        vram_mb=450,
    ),
    TTSEngine.FISH_DRAMA_3.value: EngineSpec(
        id=TTSEngine.FISH_DRAMA_3.value,
        kind="tts",
        display_name="Fish Audio Drama 3",
        native_sample_rate_hz=44100,
        supports_voice_cloning=True,
        supports_ssml=True,
        vram_mb=3200,
    ),
    TTSEngine.BREEZE_TTS_2.value: EngineSpec(
        id=TTSEngine.BREEZE_TTS_2.value,
        kind="tts",
        display_name="Breeze TTS 2",
        native_sample_rate_hz=24000,
        supports_voice_cloning=True,
        supports_ssml=False,
        vram_mb=1800,
    ),
    TTSEngine.CHATTERBOX.value: EngineSpec(
        id=TTSEngine.CHATTERBOX.value,
        kind="tts",
        display_name="Chatterbox",
        native_sample_rate_hz=24000,
        supports_voice_cloning=True,
        supports_ssml=False,
        vram_mb=2400,
    ),
    MusicEngine.ACE_STEP_1_5.value: EngineSpec(
        id=MusicEngine.ACE_STEP_1_5.value,
        kind="music",
        display_name="ACE-Step 1.5",
        native_sample_rate_hz=44100,
        supports_voice_cloning=False,
        supports_ssml=False,
        vram_mb=4800,
    ),
    MusicEngine.MUSICGEN_LARGE.value: EngineSpec(
        id=MusicEngine.MUSICGEN_LARGE.value,
        kind="music",
        display_name="Meta MusicGen Large",
        native_sample_rate_hz=32000,
        supports_voice_cloning=False,
        supports_ssml=False,
        vram_mb=6400,
    ),
}

VOICE_PRESETS: List[VoicePreset] = [
    VoicePreset(id="af_heart", engine=TTSEngine.KOKORO_82M, display_name="Heart (US Female)", language="en-US", gender="female", style="warm-conversational"),
    VoicePreset(id="af_bella", engine=TTSEngine.KOKORO_82M, display_name="Bella (US Female)", language="en-US", gender="female", style="clear-narration"),
    VoicePreset(id="am_adam", engine=TTSEngine.KOKORO_82M, display_name="Adam (US Male)", language="en-US", gender="male", style="studio-announcer"),
    VoicePreset(id="bf_emma", engine=TTSEngine.KOKORO_82M, display_name="Emma (UK Female)", language="en-GB", gender="female", style="crisp-editorial"),
    VoicePreset(id="drama_narrator", engine=TTSEngine.FISH_DRAMA_3, display_name="Drama Narrator", language="en-US", gender="neutral", style="expressive-storytelling"),
    VoicePreset(id="breeze_zh_en", engine=TTSEngine.BREEZE_TTS_2, display_name="Breeze Bilingual", language="zh-TW", gender="female", style="bilingual-natural"),
    VoicePreset(id="chatterbox_warm", engine=TTSEngine.CHATTERBOX, display_name="Chatterbox Warm", language="en-US", gender="male", style="expressive-clone"),
]

SFX_PRESETS: List[SfxPreset] = [
    SfxPreset(id="ui-chime", name="UI Success Chime", category="ui", oscillator_type="sine", frequency_hz=880.0, duration_sec=0.35, attack_sec=0.01, decay_sec=0.12, sustain=0.2, release_sec=0.22, filter_cutoff_hz=4200.0),
    SfxPreset(id="notification-pop", name="Notification Pop", category="ui", oscillator_type="triangle", frequency_hz=620.0, duration_sec=0.18, attack_sec=0.005, decay_sec=0.08, sustain=0.0, release_sec=0.09, filter_cutoff_hz=3000.0),
    SfxPreset(id="sci-fi-laser", name="Sci-Fi Pulse", category="sci-fi", oscillator_type="sawtooth", frequency_hz=440.0, duration_sec=0.45, attack_sec=0.01, decay_sec=0.25, sustain=0.1, release_sec=0.19, filter_cutoff_hz=2600.0),
    SfxPreset(id="ambient-pad", name="Warm Ambient Pad", category="ambient", oscillator_type="sine", frequency_hz=220.0, duration_sec=3.0, attack_sec=0.6, decay_sec=0.5, sustain=0.7, release_sec=1.2, filter_cutoff_hz=1200.0),
    SfxPreset(id="impact-boom", name="Sub Impact Boom", category="impact", oscillator_type="triangle", frequency_hz=65.0, duration_sec=0.9, attack_sec=0.005, decay_sec=0.45, sustain=0.15, release_sec=0.44, filter_cutoff_hz=380.0),
]

_BREAK_TIME_RE = re.compile(r"^(\d+(?:\.\d+)?)(ms|s)$")
_SENTENCE_SPLIT_RE = re.compile(r"(?<=[.!?])\s+")


def list_engine_specs() -> List[EngineSpec]:
    return list(ENGINE_SPECS.values())


def list_voice_presets(
    engine: Optional[TTSEngine] = None, language: Optional[str] = None
) -> List[VoicePreset]:
    """Return built-in TTS voice presets, optionally filtered by engine or language prefix."""
    items = VOICE_PRESETS
    if engine is not None:
        items = [v for v in items if v.engine == engine]
    if language:
        lang_lower = language.lower()
        items = [v for v in items if v.language.lower().startswith(lang_lower)]
    return list(items)


def list_sfx_presets() -> List[SfxPreset]:
    """Return Web Audio / Tone.js synthesizer SFX presets."""
    return list(SFX_PRESETS)


def _parse_break_ms(raw_time: str) -> int:
    match = _BREAK_TIME_RE.match(raw_time.strip())
    if not match:
        raise ValueError(f"Invalid break time '{raw_time}', expected e.g. '300ms' or '1.5s'")
    value = float(match.group(1))
    unit = match.group(2)
    return int(round(value if unit == "ms" else value * 1000.0))


def validate_ssml_or_text(text: str, is_ssml: bool = False, speed: float = 1.0) -> SSMLValidationResult:
    """Validate SSML markup (if enabled) or plain text and estimate speech duration."""
    errors: List[str] = []
    break_total_ms = 0
    plain_text = text.strip()

    if is_ssml or plain_text.startswith("<speak"):
        is_ssml = True
        try:
            root = ET.fromstring(plain_text)
            if root.tag != "speak":
                errors.append("Root SSML tag must be <speak>.")
            for elem in root.iter():
                if elem.tag == "break":
                    time_attr = elem.attrib.get("time", "250ms")
                    try:
                        break_total_ms += _parse_break_ms(time_attr)
                    except ValueError as exc:
                        errors.append(str(exc))
                elif elem.tag not in {"speak", "p", "s", "prosody", "emphasis", "say-as", "sub"}:
                    errors.append(f"Unsupported SSML tag <{elem.tag}>.")
            plain_text = " ".join(t.strip() for t in root.itertext() if t.strip())
        except ET.ParseError as exc:
            errors.append(f"Malformed SSML XML: {exc}")
            plain_text = re.sub(r"<[^>]+>", " ", plain_text)
            plain_text = " ".join(plain_text.split())

    words = [w for w in plain_text.split() if w]
    word_count = len(words)
    # Average conversational speech ~150 words/min = 2.5 words/sec
    speech_sec = (word_count / 2.5) / max(speed, 0.25)
    estimated_duration_sec = round(speech_sec + (break_total_ms / 1000.0), 2)

    return SSMLValidationResult(
        valid=len(errors) == 0 and word_count > 0,
        is_ssml=is_ssml,
        plain_text=plain_text,
        word_count=word_count,
        break_total_ms=break_total_ms,
        estimated_duration_sec=estimated_duration_sec,
        errors=errors,
    )


def _chunk_text(plain_text: str, max_chars: int = 320) -> List[str]:
    sentences = [s.strip() for s in _SENTENCE_SPLIT_RE.split(plain_text) if s.strip()]
    if not sentences:
        return [plain_text] if plain_text else []
    chunks: List[str] = []
    current = ""
    for sent in sentences:
        if not current:
            current = sent
        elif len(current) + 1 + len(sent) <= max_chars:
            current = f"{current} {sent}"
        else:
            chunks.append(current)
            current = sent
    if current:
        chunks.append(current)
    return chunks


def plan_tts_job(req: TTSRequest) -> SynthesisJobPlan:
    """Build a chunked TTS synthesis plan with engine compatibility checks."""
    spec = ENGINE_SPECS[req.engine.value]
    validation = validate_ssml_or_text(req.text, is_ssml=req.is_ssml, speed=req.speed)
    warnings: List[str] = list(validation.errors)

    if req.reference_audio_path and not spec.supports_voice_cloning:
        warnings.append(f"{spec.display_name} does not support reference voice cloning; using preset voice '{req.voice_id}'.")
    if validation.is_ssml and not spec.supports_ssml:
        warnings.append(f"{spec.display_name} does not natively parse SSML; tags will be stripped to plain text.")
    if req.sample_rate_hz != spec.native_sample_rate_hz:
        warnings.append(
            f"Requested {req.sample_rate_hz} Hz differs from native {spec.native_sample_rate_hz} Hz; resampling will be applied."
        )

    chunks = _chunk_text(validation.plain_text)
    return SynthesisJobPlan(
        job_type="tts",
        engine=spec.id,
        chunks=chunks,
        chunk_count=len(chunks),
        estimated_duration_sec=validation.estimated_duration_sec,
        sample_rate_hz=req.sample_rate_hz,
        estimated_vram_mb=spec.vram_mb,
        warnings=warnings,
        metadata={
            "voice_id": req.voice_id,
            "language": req.language,
            "word_count": str(validation.word_count),
        },
    )


def plan_music_job(req: MusicRequest) -> SynthesisJobPlan:
    """Build a music/SFX generation plan with frame/segment budgeting."""
    spec = ENGINE_SPECS[req.engine.value]
    warnings: List[str] = []
    if req.engine == MusicEngine.MUSICGEN_LARGE and req.duration_sec > 30.0:
        warnings.append("MusicGen Large generates 30s windows; sliding-window continuation will be used.")
    if req.lyrics and req.engine == MusicEngine.MUSICGEN_LARGE:
        warnings.append("MusicGen Large is instrumental-only; lyrics will be ignored (use ACE-Step 1.5 for vocals).")

    window_sec = 30.0 if req.engine == MusicEngine.MUSICGEN_LARGE else 60.0
    segment_count = max(1, int((req.duration_sec + window_sec - 0.001) // window_sec))
    segments = [f"{req.prompt} [segment {i + 1}/{segment_count}]" for i in range(segment_count)]

    return SynthesisJobPlan(
        job_type="music",
        engine=spec.id,
        chunks=segments,
        chunk_count=segment_count,
        estimated_duration_sec=req.duration_sec,
        sample_rate_hz=spec.native_sample_rate_hz,
        estimated_vram_mb=spec.vram_mb,
        warnings=warnings,
        metadata={
            "bpm": str(req.bpm or "auto"),
            "musical_key": req.musical_key or "auto",
            "guidance_scale": str(req.guidance_scale),
        },
    )


def plan_dialogue_job(req: DialoguePlanRequest) -> DialoguePlanResult:
    """Build a timed multi-speaker dialogue timeline for podcasts, NPCs, or character scenes."""
    segments: List[DialogueSegment] = []
    speakers_seen: List[str] = []
    cursor_sec = 0.0

    for idx, line in enumerate(req.lines):
        if line.speaker not in speakers_seen:
            speakers_seen.append(line.speaker)
        val = validate_ssml_or_text(line.text, is_ssml=line.text.strip().startswith("<speak"), speed=req.speed)
        start_sec = round(cursor_sec, 2)
        end_sec = round(start_sec + val.estimated_duration_sec, 2)
        segments.append(
            DialogueSegment(
                index=idx,
                speaker=line.speaker,
                engine=(line.engine or req.default_engine).value,
                voice_id=line.voice_id or req.default_voice_id,
                text=val.plain_text,
                start_sec=start_sec,
                end_sec=end_sec,
            )
        )
        cursor_sec = end_sec + (line.pause_after_ms / 1000.0)

    return DialoguePlanResult(
        segment_count=len(segments),
        total_duration_sec=round(cursor_sec, 2),
        speakers=speakers_seen,
        segments=segments,
    )


def recommend_engine(req: EngineRecommendRequest) -> EngineRecommendResult:
    """Recommend the best local TTS or music engine for the given hardware and feature constraints."""
    candidates = [s for s in ENGINE_SPECS.values() if s.kind == req.kind]
    if req.max_vram_mb is not None:
        candidates = [s for s in candidates if s.vram_mb <= req.max_vram_mb]
    if req.kind == "tts":
        if req.needs_voice_cloning:
            candidates = [s for s in candidates if s.supports_voice_cloning]
        if req.needs_ssml:
            candidates = [s for s in candidates if s.supports_ssml]
    elif req.kind == "music" and req.needs_vocals:
        candidates = [s for s in candidates if s.id == MusicEngine.ACE_STEP_1_5.value]

    candidates.sort(key=lambda s: s.vram_mb)
    if not candidates:
        return EngineRecommendResult(
            recommended=None,
            alternatives=[],
            reason="No local engine matches all requested VRAM and feature constraints.",
        )

    best = candidates[0]
    return EngineRecommendResult(
        recommended=best,
        alternatives=candidates[1:],
        reason=f"Selected {best.display_name} ({best.vram_mb} MB VRAM) as lowest-overhead match.",
    )
