"""Core internal engine for stock-media: curated asset catalog, multi-facet search, and attribution formatter."""

from html import escape
from typing import Dict, List, Optional
from .models import (
    AttributionBundle,
    LicenseType,
    MediaType,
    Orientation,
    StockAsset,
    StockSearchRequest,
    StockSearchResponse,
)

_CATALOG: Dict[str, StockAsset] = {
    "pexels-101": StockAsset(
        id="pexels-101",
        title="Minimalist Tech Workspace Desk",
        provider="Pexels",
        media_type=MediaType.IMAGE,
        width=3840,
        height=2160,
        license_type=LicenseType.CC0,
        attribution_text="Photo by Studio Nord on Pexels",
        tags=["workspace", "desk", "laptop", "minimal", "tech"],
        url="https://images.example.com/pexels-101.jpg",
    ),
    "unsplash-202": StockAsset(
        id="unsplash-202",
        title="Vertical Neon City Street Rain",
        provider="Unsplash",
        media_type=MediaType.IMAGE,
        width=2160,
        height=3840,
        license_type=LicenseType.ROYALTY_FREE,
        attribution_text="Photo by K. Tanaka on Unsplash",
        tags=["city", "neon", "rain", "vertical", "cyberpunk"],
        url="https://images.example.com/unsplash-202.jpg",
    ),
    "mixkit-303": StockAsset(
        id="mixkit-303",
        title="Drone Flyover Misty Pine Forest",
        provider="Mixkit",
        media_type=MediaType.VIDEO,
        width=1920,
        height=1080,
        duration_sec=14.5,
        license_type=LicenseType.ROYALTY_FREE,
        attribution_text="Video by Mixkit Aerials",
        tags=["drone", "forest", "nature", "mist", "aerial"],
        url="https://videos.example.com/mixkit-303.mp4",
    ),
    "freesound-404": StockAsset(
        id="freesound-404",
        title="Warm Lo-Fi Ambient Synth Pad",
        provider="Freesound",
        media_type=MediaType.AUDIO,
        width=0,
        height=0,
        duration_sec=48.0,
        license_type=LicenseType.ATTRIBUTION_REQUIRED,
        attribution_text="Audio 'Warm Lo-Fi Ambient Synth Pad' by AudioCraft (CC-BY 4.0)",
        tags=["lofi", "ambient", "synth", "background", "music"],
        url="https://audio.example.com/freesound-404.wav",
    ),
    "svgsilh-505": StockAsset(
        id="svgsilh-505",
        title="Geometric Isometric Grid Badge",
        provider="OpenVectors",
        media_type=MediaType.VECTOR,
        width=1024,
        height=1024,
        license_type=LicenseType.CC0,
        attribution_text="Vector by OpenVectors",
        tags=["geometric", "badge", "icon", "square", "vector"],
        url="https://vectors.example.com/svgsilh-505.svg",
    ),
}


def _matches_orientation(asset: StockAsset, orientation: Optional[Orientation]) -> bool:
    if orientation is None:
        return True
    if asset.width == 0 or asset.height == 0:
        return False
    if orientation == Orientation.LANDSCAPE:
        return asset.width > asset.height
    if orientation == Orientation.PORTRAIT:
        return asset.height > asset.width
    return asset.width == asset.height


def get_stock_asset(asset_id: str) -> StockAsset:
    """Fetch a stock asset by ID."""
    if asset_id not in _CATALOG:
        raise ValueError(f"Unknown stock asset '{asset_id}'.")
    return _CATALOG[asset_id]


def search_stock_media(req: StockSearchRequest) -> StockSearchResponse:
    """Search and filter stock media assets by keyword, type, license, resolution, and orientation."""
    q = req.query.strip().lower()
    terms = [t for t in q.split() if t]

    results: List[StockAsset] = []
    for asset in _CATALOG.values():
        if req.media_type is not None and asset.media_type != req.media_type:
            continue
        if req.license_types is not None and asset.license_type not in req.license_types:
            continue
        if asset.width < req.min_width or asset.height < req.min_height:
            continue
        if not _matches_orientation(asset, req.orientation):
            continue
        if terms:
            haystack = f"{asset.title.lower()} {' '.join(asset.tags).lower()} {asset.provider.lower()}"
            if not all(term in haystack for term in terms):
                continue
        results.append(asset)

    sliced = results[: req.limit]
    return StockSearchResponse(total=len(results), items=sliced)


def build_attribution_bundle(asset_ids: List[str]) -> AttributionBundle:
    """Generate Markdown and HTML attribution credits for a list of stock asset IDs."""
    assets = [get_stock_asset(aid) for aid in asset_ids]
    md_lines = [f"- [{a.title}]({a.url}) — {a.attribution_text} (`{a.license_type.value}`)" for a in assets]
    html_items = [
        f'<li><a href="{escape(a.url)}">{escape(a.title)}</a> — {escape(a.attribution_text)} ({escape(a.license_type.value)})</li>'
        for a in assets
    ]
    return AttributionBundle(
        asset_ids=asset_ids,
        markdown_credits="\n".join(md_lines),
        html_credits="<ul>\n" + "\n".join(html_items) + "\n</ul>",
    )
