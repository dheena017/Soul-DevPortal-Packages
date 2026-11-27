"""Core internal engine for image-upscaler."""

import math
from typing import Dict, List
from .models import TileGridPlan, UpscaleModel, UpscaleModelInfo, UpscaleRequest

UPSCALE_MODELS: Dict[UpscaleModel, UpscaleModelInfo] = {
    "realesrgan-x4plus": UpscaleModelInfo(id="realesrgan-x4plus", native_scale=4, domain="photo", base_vram_mb=950),
    "realesrgan-x4plus-anime": UpscaleModelInfo(id="realesrgan-x4plus-anime", native_scale=4, domain="anime", base_vram_mb=750),
    "swinir-4x": UpscaleModelInfo(id="swinir-4x", native_scale=4, domain="general", base_vram_mb=1400),
    "lanczos": UpscaleModelInfo(id="lanczos", native_scale=1, domain="cpu_resampling", base_vram_mb=32),
}


def plan_tiled_upscale(req: UpscaleRequest) -> TileGridPlan:
    """Compute tiled super-resolution grid, VRAM budget, and postprocess steps."""
    info = UPSCALE_MODELS[req.model]
    out_w = req.source_width * req.scale
    out_h = req.source_height * req.scale

    tiles_x = math.ceil(req.source_width / req.tile_size)
    tiles_y = math.ceil(req.source_height / req.tile_size)
    total_tiles = tiles_x * tiles_y
    effective_tile_px = req.tile_size + 2 * req.tile_pad

    tile_vram_mb = int(round((effective_tile_px * effective_tile_px * 3 * 4) / (1024 * 1024) * 18))
    est_vram = info.base_vram_mb + tile_vram_mb + (350 if req.face_restore else 0)

    steps: List[str] = []
    if req.denoise_strength > 0:
        steps.append(f"denoise(strength={req.denoise_strength:.2f})")
    steps.append(f"tile_upscale(model={req.model}, scale={req.scale}x, grid={tiles_x}x{tiles_y}, pad={req.tile_pad})")
    if req.face_restore:
        steps.append("gfpgan_face_restore()")

    warnings: List[str] = []
    if out_w > 16384 or out_h > 16384:
        warnings.append(f"Output {out_w}x{out_h} exceeds 16K; PNG/WebP encoding may be slow")
    if req.tile_size < 256 and req.model != "lanczos":
        warnings.append("Small tile_size (<256px) may introduce tile seam artifacts")

    return TileGridPlan(
        model=req.model,
        scale=req.scale,
        output_width=out_w,
        output_height=out_h,
        tiles_x=tiles_x,
        tiles_y=tiles_y,
        total_tiles=total_tiles,
        effective_tile_px=effective_tile_px,
        estimated_vram_mb=est_vram,
        pipeline_steps=steps,
        warnings=warnings,
    )
