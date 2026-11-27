"""Public facade for workspace-live-stream."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import build_abr_hls_ladder, mint_livekit_grant_claims  # noqa: E402
from internal.models import (  # noqa: E402
    ABRVariant,
    HLSLadderPlan,
    HLSLadderRequest,
    LiveKitGrantClaims,
    RoomGrantRequest,
    RoomRole,
)
from external.routes import router  # noqa: E402

__all__ = [
    "ABRVariant",
    "HLSLadderPlan",
    "HLSLadderRequest",
    "LiveKitGrantClaims",
    "RoomGrantRequest",
    "RoomRole",
    "build_abr_hls_ladder",
    "mint_livekit_grant_claims",
    "router",
]
