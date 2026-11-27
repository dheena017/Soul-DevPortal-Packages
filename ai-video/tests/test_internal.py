"""Isolated internal unit tests for ai-video."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import (
    get_model,
    list_models,
    recommend_video_model,
    snap_resolution,
    validate_generation_request,
)
from internal.models import (
    DeploymentTarget,
    SnapResolutionRequest,
    VideoGenRequest,
    VideoModelRecommendationRequest,
)


def test_model_registry_and_snap() -> None:
    local_models = list_models(DeploymentTarget.LOCAL)
    cloud_models = list_models(DeploymentTarget.CLOUD)
    assert len(local_models) == 4
    assert len(cloud_models) == 5
    assert get_model("ltx-2.5").name == "LTX-2.5"
    assert get_model("veo-3.1").target == DeploymentTarget.CLOUD

    snapped = snap_resolution(
        SnapResolutionRequest(model_id="ltx-2.5", target_width=1260, target_height=760)
    )
    assert snapped.changed is True
    assert snapped.width % 32 == 0 and snapped.height % 32 == 0


def test_recommend_video_model() -> None:
    local_rec = recommend_video_model(
        VideoModelRecommendationRequest(
            available_vram_gb=16.0,
            width=1280,
            height=720,
            duration_sec=5.0,
            fps=24,
        )
    )
    assert local_rec.recommended.target == DeploymentTarget.LOCAL
    assert len(local_rec.alternatives) == 3

    cloud_rec = recommend_video_model(
        VideoModelRecommendationRequest(
            available_vram_gb=4.0,
            duration_sec=12.0,
            width=1920,
            height=1080,
            fps=30,
        )
    )
    assert cloud_rec.recommended.target == DeploymentTarget.CLOUD


def test_validate_local_vram_and_steps() -> None:
    ok_req = VideoGenRequest(
        prompt="A cinematic drone shot over misty mountains",
        model_id="ltx-2.5",
        width=1280,
        height=768,
        duration_sec=5.0,
        fps=24,
        available_vram_gb=24.0,
    )
    res = validate_generation_request(ok_req)
    assert res.valid is True
    assert res.normalized_frames == 120
    assert res.estimated_cost_usd == 0.0

    bad_req = VideoGenRequest(
        prompt="Test",
        model_id="ltx-2.5",
        width=1260,
        height=768,
        duration_sec=12.0,
        fps=60,
        available_vram_gb=8.0,
    )
    bad_res = validate_generation_request(bad_req)
    assert bad_res.valid is False
    assert len(bad_res.errors) == 4


def test_validate_cloud_cost() -> None:
    req = VideoGenRequest(
        prompt="Product showcase",
        model_id="veo-3.1",
        width=1920,
        height=1080,
        duration_sec=10.0,
        fps=30,
    )
    res = validate_generation_request(req)
    assert res.valid is True
    assert res.estimated_cost_usd == 3.5
    assert res.estimated_vram_gb == 0.0


if __name__ == "__main__":
    test_model_registry_and_snap()
    test_recommend_video_model()
    test_validate_local_vram_and_steps()
    test_validate_cloud_cost()
    print("OK internal: ai-video")
