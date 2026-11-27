"""Public facade for workspace-branch-video."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import advance_playback, find_paths_to_endings, validate_branch_graph  # noqa: E402
from internal.models import (  # noqa: E402
    AdvanceRequest,
    BranchGraph,
    BranchValidationReport,
    ChoiceOption,
    PlaybackState,
    VideoNode,
)
from external.routes import router  # noqa: E402

__all__ = [
    "AdvanceRequest",
    "BranchGraph",
    "BranchValidationReport",
    "ChoiceOption",
    "PlaybackState",
    "VideoNode",
    "advance_playback",
    "find_paths_to_endings",
    "router",
    "validate_branch_graph",
]
