"""Public facade for workspace-version-history."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import VersionHistoryStore, bump_semver, diff_snapshots  # noqa: E402
from internal.models import (  # noqa: E402
    CreateSnapshotRequest,
    DiffKind,
    ProjectSnapshot,
    SemVerBumpRequest,
    SemVerPart,
    SemVerResult,
    SnapshotDiffItem,
    SnapshotDiffReport,
    SnapshotDiffRequest,
)
from external.routes import router  # noqa: E402

__all__ = [
    "CreateSnapshotRequest",
    "DiffKind",
    "ProjectSnapshot",
    "SemVerBumpRequest",
    "SemVerPart",
    "SemVerResult",
    "SnapshotDiffItem",
    "SnapshotDiffReport",
    "SnapshotDiffRequest",
    "VersionHistoryStore",
    "bump_semver",
    "diff_snapshots",
    "router",
]
