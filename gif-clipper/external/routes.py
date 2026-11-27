"""FastAPI public router for @workspace/gif-clipper."""

from typing import Dict
from fastapi import APIRouter
from internal.engine import GIF_PRESETS, build_palette_gif_command
from internal.models import GifCommandSpec, GifExportConfig, GifPreset

router = APIRouter(prefix="/api/gif-clipper", tags=["gif-clipper"])


@router.get("/presets", response_model=Dict[str, GifPreset])
async def get_gif_presets() -> Dict[str, GifPreset]:
    """Return built-in GIF & sticker export presets."""
    return GIF_PRESETS


@router.post("/build-command", response_model=GifCommandSpec)
async def build_gif_command_endpoint(cfg: GifExportConfig) -> GifCommandSpec:
    """Build a palettegen/paletteuse FFmpeg command for GIF export."""
    return build_palette_gif_command(cfg)
