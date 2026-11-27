"""Public facade for workspace-social-publish."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    PLATFORM_SPECS,
    format_caption,
    list_platform_specs,
    plan_social_publish,
)
from internal.models import (  # noqa: E402
    FormattedPost,
    PlatformSpec,
    PlatformValidationIssue,
    PublishAssetSpec,
    PublishPlan,
    PublishPostRequest,
    SocialPlatform,
)
from external.routes import router  # noqa: E402

__all__ = [
    "PLATFORM_SPECS",
    "FormattedPost",
    "PlatformSpec",
    "PlatformValidationIssue",
    "PublishAssetSpec",
    "PublishPlan",
    "PublishPostRequest",
    "SocialPlatform",
    "format_caption",
    "list_platform_specs",
    "plan_social_publish",
    "router",
]
