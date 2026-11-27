"""Isolated internal unit tests for ai-avatars."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import (
    generate_viseme_cues,
    generate_vrm_expression_track,
    list_avatar_models,
    plan_avatar_render,
    recommend_avatar_model,
)
from internal.models import (
    AvatarEngineTarget,
    AvatarModelRecommendationRequest,
    AvatarRenderPlanRequest,
    EmotionTag,
    VrmTrackRequest,
)


def test_avatar_models_and_recommendation() -> None:
    assert len(list_avatar_models(AvatarEngineTarget.LOCAL)) == 4
    assert len(list_avatar_models(AvatarEngineTarget.CLOUD)) == 2

    rec = recommend_avatar_model(
        AvatarModelRecommendationRequest(
            available_vram_gb=6.0,
            requires_full_head_pose=True,
            duration_sec=60.0,
        )
    )
    assert rec.recommended.id == "sadtalker"
    assert len(rec.alternatives) == 3

    cloud_rec = recommend_avatar_model(
        AvatarModelRecommendationRequest(
            available_vram_gb=0.0,
            prefer_target=AvatarEngineTarget.CLOUD,
            duration_sec=900.0,
        )
    )
    assert cloud_rec.recommended.target == AvatarEngineTarget.CLOUD


def test_viseme_cues_and_vrm_tracks() -> None:
    cues = generate_viseme_cues("Hello, world! That is cool.", 3000)
    assert len(cues) > 0
    assert cues[0].start_ms == 0
    assert cues[-1].end_ms == 3000
    assert any(c.viseme == "TH" for c in cues)

    track = generate_vrm_expression_track(
        VrmTrackRequest(script_text="Happy birthday!", duration_ms=4000, fps=30, emotion=EmotionTag.HAPPY)
    )
    assert track.fps == 30
    assert len(track.keyframes) > 0
    assert track.keyframes[0].expressions["happy"] == 0.6
    assert any(kf.expressions["blink"] == 1.0 for kf in track.keyframes)


def test_plan_avatar_render() -> None:
    req = AvatarRenderPlanRequest(
        script_text="Welcome to our product demo today.",
        model_id="sadtalker",
        fps=25,
        emotion=EmotionTag.HAPPY,
        audio_duration_ms=4000,
    )
    plan = plan_avatar_render(req)
    assert plan.valid is True
    assert plan.total_frames == 100
    assert plan.head_pose_amplitude == 0.65
    assert len(plan.blink_frames) >= 1


if __name__ == "__main__":
    test_avatar_models_and_recommendation()
    test_viseme_cues_and_vrm_tracks()
    test_plan_avatar_render()
    print("OK internal: ai-avatars")
