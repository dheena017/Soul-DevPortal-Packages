"""Isolated internal unit tests for stock-media."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import build_attribution_bundle, search_stock_media
from internal.models import MediaType, Orientation, StockSearchRequest


def test_search_and_attribution() -> None:
    res = search_stock_media(StockSearchRequest(query="drone", media_type=MediaType.VIDEO))
    assert res.total == 1
    assert res.items[0].id == "mixkit-303"

    portrait = search_stock_media(StockSearchRequest(orientation=Orientation.PORTRAIT))
    assert portrait.total == 1
    assert portrait.items[0].id == "unsplash-202"

    bundle = build_attribution_bundle(["freesound-404"])
    assert "CC-BY 4.0" in bundle.markdown_credits
    assert "<ul>" in bundle.html_credits


if __name__ == "__main__":
    test_search_and_attribution()
    print("OK internal: stock-media")
