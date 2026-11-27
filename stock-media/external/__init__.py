"""Public facade for workspace-stock-media."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import build_attribution_bundle, get_stock_asset, search_stock_media  # noqa: E402
from internal.models import (  # noqa: E402
    AttributionBundle,
    LicenseType,
    MediaType,
    Orientation,
    StockAsset,
    StockSearchRequest,
    StockSearchResponse,
)
from external.routes import router  # noqa: E402

__all__ = [
    "AttributionBundle",
    "LicenseType",
    "MediaType",
    "Orientation",
    "StockAsset",
    "StockSearchRequest",
    "StockSearchResponse",
    "build_attribution_bundle",
    "get_stock_asset",
    "router",
    "search_stock_media",
]
