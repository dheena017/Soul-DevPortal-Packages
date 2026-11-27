"""Core internal engine for social-publish (platform constraint validator & caption formatter)."""

import math
from typing import Dict, List
from .models import (
    FormattedPost,
    PlatformSpec,
    PlatformValidationIssue,
    PublishPlan,
    PublishPostRequest,
    SocialPlatform,
)

PLATFORM_SPECS: Dict[SocialPlatform, PlatformSpec] = {
    "youtube_shorts": PlatformSpec(
        platform="youtube_shorts",
        max_duration_sec=60.0,
        max_caption_chars=5000,
        max_hashtags=15,
        recommended_aspect="9:16",
        requires_title=True,
    ),
    "tiktok": PlatformSpec(
        platform="tiktok",
        max_duration_sec=600.0,
        max_caption_chars=2200,
        max_hashtags=10,
        recommended_aspect="9:16",
        requires_title=False,
    ),
    "instagram_reels": PlatformSpec(
        platform="instagram_reels",
        max_duration_sec=90.0,
        max_caption_chars=2200,
        max_hashtags=30,
        recommended_aspect="9:16",
        requires_title=False,
    ),
    "x_twitter": PlatformSpec(
        platform="x_twitter",
        max_duration_sec=140.0,
        max_caption_chars=280,
        max_hashtags=4,
        recommended_aspect="16:9",
        requires_title=False,
    ),
    "linkedin": PlatformSpec(
        platform="linkedin",
        max_duration_sec=600.0,
        max_caption_chars=3000,
        max_hashtags=5,
        recommended_aspect="16:9",
        requires_title=True,
    ),
}


def list_platform_specs() -> List[PlatformSpec]:
    """Return all supported social platform constraints."""
    return list(PLATFORM_SPECS.values())


def _aspect_label(w: int, h: int) -> str:
    g = math.gcd(w, h)
    return f"{w // g}:{h // g}"


def format_caption(caption: str, hashtags: List[str], max_chars: int, max_tags: int) -> str:
    """Normalize hashtags and truncate caption cleanly within platform limits."""
    clean_tags = [
        f"#{t.lstrip('#').strip()}" for t in hashtags[:max_tags] if t.lstrip("#").strip()
    ]
    tag_block = (" " + " ".join(clean_tags)) if clean_tags else ""
    body = caption.strip()

    if len(body) + len(tag_block) <= max_chars:
        return body + tag_block

    avail = max(0, max_chars - len(tag_block) - 3)
    if avail == 0:
        return (body + tag_block)[:max_chars]
    return body[:avail].rstrip() + "..." + tag_block


def plan_social_publish(req: PublishPostRequest) -> PublishPlan:
    """Validate media & metadata against each target platform and format payloads."""
    posts: List[FormattedPost] = []
    aspect = _aspect_label(req.asset.width, req.asset.height)

    for plat in req.platforms:
        spec = PLATFORM_SPECS[plat]
        issues: List[PlatformValidationIssue] = []

        if req.asset.duration_sec > spec.max_duration_sec:
            issues.append(
                PlatformValidationIssue(
                    severity="error",
                    code="DURATION_EXCEEDED",
                    message=f"Duration {req.asset.duration_sec}s exceeds {spec.max_duration_sec}s limit for {plat}",
                )
            )

        if spec.requires_title and not (req.title and req.title.strip()):
            issues.append(
                PlatformValidationIssue(
                    severity="error",
                    code="TITLE_REQUIRED",
                    message=f"{plat} requires a non-empty title",
                )
            )

        if len(req.hashtags) > spec.max_hashtags:
            issues.append(
                PlatformValidationIssue(
                    severity="warning",
                    code="HASHTAGS_TRIMMED",
                    message=f"Trimmed hashtags from {len(req.hashtags)} to {spec.max_hashtags}",
                )
            )

        if aspect != spec.recommended_aspect:
            issues.append(
                PlatformValidationIssue(
                    severity="warning",
                    code="ASPECT_MISMATCH",
                    message=f"Asset aspect {aspect} differs from recommended {spec.recommended_aspect}",
                )
            )

        formatted_cap = format_caption(
            req.caption, req.hashtags, spec.max_caption_chars, spec.max_hashtags
        )
        has_error = any(i.severity == "error" for i in issues)
        posts.append(
            FormattedPost(
                platform=plat,
                ready=not has_error,
                formatted_caption=formatted_cap,
                formatted_title=req.title.strip() if req.title else None,
                aspect_ratio=aspect,
                issues=issues,
            )
        )

    return PublishPlan(all_ready=all(p.ready for p in posts), posts=posts)
