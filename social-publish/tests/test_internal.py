"""Isolated internal unit tests for social-publish."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import format_caption, plan_social_publish
from internal.models import PublishAssetSpec, PublishPostRequest


def test_format_caption() -> None:
    out = format_caption("A" * 300, ["ai", "#video"], max_chars=280, max_tags=4)
    assert len(out) <= 280
    assert "#ai" in out


def test_plan_social_publish() -> None:
    req = PublishPostRequest(
        title="Launch Reel",
        caption="Check out our new 3D pipeline!",
        hashtags=["3d", "render"],
        asset=PublishAssetSpec(width=1080, height=1920, duration_sec=45.0),
        platforms=["youtube_shorts", "x_twitter"],
    )
    plan = plan_social_publish(req)
    assert plan.all_ready is True
    assert plan.posts[0].aspect_ratio == "9:16"
    # x_twitter warns about aspect mismatch but is still ready
    assert any(i.code == "ASPECT_MISMATCH" for i in plan.posts[1].issues)


if __name__ == "__main__":
    test_format_caption()
    test_plan_social_publish()
    print("OK internal: social-publish")
