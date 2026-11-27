"""Isolated internal unit tests for audio-maker."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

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
    DialogueLine,
    DialoguePlanRequest,
    EngineRecommendRequest,
    MusicEngine,
    MusicRequest,
    TTSEngine,
    TTSRequest,
)


def test_ssml_validation() -> None:
    ssml = '<speak>Hello world.<break time="500ms"/>Welcome back.</speak>'
    res = validate_ssml_or_text(ssml, is_ssml=True)
    assert res.valid is True
    assert res.word_count == 4
    assert res.break_total_ms == 500
    assert res.estimated_duration_sec > 1.5

    bad = validate_ssml_or_text("<speak><unknown>bad</unknown></speak>", is_ssml=True)
    assert bad.valid is False
    assert len(bad.errors) == 1


def test_tts_planning() -> None:
    req = TTSRequest(
        text="First sentence here. Second sentence follows. " * 12,
        engine=TTSEngine.KOKORO_82M,
        reference_audio_path="voice.wav",
    )
    plan = plan_tts_job(req)
    assert plan.job_type == "tts"
    assert plan.chunk_count >= 2
    assert any("does not support reference voice cloning" in w for w in plan.warnings)


def test_music_planning() -> None:
    req = MusicRequest(
        prompt="Upbeat synthwave track",
        engine=MusicEngine.MUSICGEN_LARGE,
        duration_sec=45.0,
        lyrics="La la la",
    )
    plan = plan_music_job(req)
    assert plan.chunk_count == 2
    assert len(plan.warnings) == 2
    assert len(list_engine_specs()) == 6


def test_voices_sfx_dialogue_and_recommend() -> None:
    kokoro_voices = list_voice_presets(engine=TTSEngine.KOKORO_82M)
    assert len(kokoro_voices) >= 4
    uk_voices = list_voice_presets(language="en-GB")
    assert any(v.id == "bf_emma" for v in uk_voices)

    sfx = list_sfx_presets()
    assert len(sfx) >= 5

    dialogue = plan_dialogue_job(
        DialoguePlanRequest(
            lines=[
                DialogueLine(speaker="Alice", text="Welcome to the studio.", voice_id="af_heart"),
                DialogueLine(speaker="Bob", text="Glad to be here.", voice_id="am_adam", pause_after_ms=500),
            ]
        )
    )
    assert dialogue.segment_count == 2
    assert dialogue.speakers == ["Alice", "Bob"]
    assert dialogue.segments[1].start_sec > dialogue.segments[0].start_sec

    rec = recommend_engine(
        EngineRecommendRequest(kind="tts", max_vram_mb=3500, needs_voice_cloning=True, needs_ssml=True)
    )
    assert rec.recommended is not None
    assert rec.recommended.id == TTSEngine.FISH_DRAMA_3.value


if __name__ == "__main__":
    test_ssml_validation()
    test_tts_planning()
    test_music_planning()
    test_voices_sfx_dialogue_and_recommend()
    print("OK internal: audio-maker")
