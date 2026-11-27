"""Public facade for workspace-dam-search."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import DEFAULT_INDEX, DamSQLiteIndex, cosine_similarity  # noqa: E402
from internal.models import (  # noqa: E402
    HybridSearchRequest,
    MediaAssetRecord,
    MediaType,
    SQLiteIndexStats,
    ScoredAssetResult,
)
from external.routes import router  # noqa: E402

__all__ = [
    "DEFAULT_INDEX",
    "DamSQLiteIndex",
    "HybridSearchRequest",
    "MediaAssetRecord",
    "MediaType",
    "SQLiteIndexStats",
    "ScoredAssetResult",
    "cosine_similarity",
    "router",
]
