"""Isolated internal unit tests for ai-dubbing."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import (
    build_atempo_chain,
    build_ffmpeg_mix_plan,
    estimate_tts_duration_ms,
    export_srt,
    list_dubbing_models,
    parse_subtitles,
    plan_dubbing,
)
from internal.models import (
    DubbingPlanRequest,
    DubbingStage,
    FfmpegMixRequest,
    SubtitleFormat,
    TranscriptSegment,
)


def test_atempo_chain() -> None:
    assert build_atempo_chain(1.0) == "atempo=1.0"
    assert build_atempo_chain(1.5) == "atempo=1.5"
    assert build_atempo_chain(2.5) == "atempo=2.0,atempo=1.25"
    assert build_atempo_chain(0.25) == "atempo=0.5,atempo=0.5"


def test_model_registry_and_cjk_estimation() -> None:
    assert len(list_dubbing_models(DubbingStage.ASR)) == 2
    assert len(list_dubbing_models(DubbingStage.TTS)) == 3
    assert len(list_dubbing_models(DubbingStage.TRANSLATION)) == 2

    ja_ms = estimate_tts_duration_ms("こんにちは世界これはテストです", wpm=145, lang="ja")
    assert ja_ms > 1000


def test_plan_dubbing_and_warnings() -> None:
    req = DubbingPlanRequest(
        segments=[
            TranscriptSegment(
                id="seg-1",
                start_ms=0,
                end_ms=2000,
                text="Hola amigos bienvenidos a nuestro canal de tecnologia hoy",
                speaker_id="host",
            ),
            TranscriptSegment(
                id="seg-2",
                start_ms=1500,
                end_ms=3500,
                text="Gracias por acompañarnos",
                speaker_id="guest",
            ),
        ],
        tts_model="kokoro-82m",
        voice_cloning=True,
        target_wpm=150,
        max_speed_ratio=1.5,
    )
    res = plan_dubbing(req)
    assert len(res.segments) == 2
    assert res.speakers == ["host", "guest"]
    assert res.segments[0].speed_ratio > 1.0
    assert "atempo=" in res.segments[0].ffmpeg_atempo_filter
    assert res.segments[1].gap_before_ms == -500
    assert "adelay=1500|1500" in res.ffmpeg_filter_complex
    assert any("voice cloning" in w.lower() for w in res.warnings)
    assert any("overlaps" in w.lower() for w in res.warnings)


def test_subtitles_and_ffmpeg_mix() -> None:
    srt_input = (
        "1\n"
        "00:00:00,000 --> 00:00:02,000\n"
        "[host] Hello world\n\n"
        "2\n"
        "00:00:02,500 --> 00:00:04,000\n"
        "<i>Welcome back</i>\n"
    )
    parsed = parse_subtitles(srt_input, fmt=SubtitleFormat.SRT)
    assert len(parsed) == 2
    assert parsed[0].speaker_id == "host"
    assert parsed[0].text == "Hello world"
    assert parsed[1].text == "Welcome back"

    vtt_input = "WEBVTT\n\n00:01.000 --> 00:03.500\n<v alice>Testing WebVTT\n"
    vtt_parsed = parse_subtitles(vtt_input)
    assert len(vtt_parsed) == 1
    assert vtt_parsed[0].speaker_id == "alice"
    assert vtt_parsed[0].start_ms == 1000

    exported = export_srt(parsed, include_speaker_prefix=True)
    assert "00:00:00,000 --> 00:00:02,000" in exported
    assert "[host] Hello world" in exported

    plan = plan_dubbing(DubbingPlanRequest(segments=parsed, tts_model="chatterbox-tts", voice_cloning=True))
    mix = build_ffmpeg_mix_plan(FfmpegMixRequest(plan=plan, background_audio_input="bg.wav", duck_db=-14.0))
    assert "volume=-14.0dB[bg_ducked]" in mix.filter_complex
    assert "bg.wav" in mix.command_args


if __name__ == "__main__":
    test_atempo_chain()
    test_model_registry_and_cjk_estimation()
    test_plan_dubbing_and_warnings()
    test_subtitles_and_ffmpeg_mix()
    print("OK internal: ai-dubbing")
