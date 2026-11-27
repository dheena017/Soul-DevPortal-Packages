"""Core internal engine for bg-remover."""

from typing import List, Optional, Tuple
from .models import MaskMetrics, MattingConfig, MattingPlan

_MODEL_BASE_MB = {
    "u2net": 176.0,
    "isnet-general-use": 178.0,
    "rmbg-1.4": 182.0,
    "modnet": 26.0,
}


def plan_background_removal(cfg: MattingConfig, width: int, height: int) -> MattingPlan:
    """Validate alpha matting thresholds and plan local/WASM segmentation."""
    errors: List[str] = []
    warnings: List[str] = []
    ops: List[str] = [f"inference({cfg.model}, input=1024x1024)"]

    if cfg.foreground_threshold <= cfg.background_threshold:
        errors.append(
            f"foreground_threshold ({cfg.foreground_threshold}) must be > background_threshold ({cfg.background_threshold})"
        )

    if cfg.alpha_matting:
        ops.append(f"trimap(fg>={cfg.foreground_threshold}, bg<={cfg.background_threshold})")
        if cfg.erode_px > 0:
            ops.append(f"erode({cfg.erode_px}px)")
        ops.append("closed_form_matting()")
    if cfg.feather_px > 0:
        ops.append(f"feather_alpha({cfg.feather_px}px)")

    mp = (width * height) / 1_000_000.0
    if mp > 16.0:
        warnings.append(f"Image is {mp:.1f}MP; consider downscaling before matting in WASM")

    mem_mb = round(_MODEL_BASE_MB[cfg.model] + mp * 24.0, 2)
    return MattingPlan(
        valid=len(errors) == 0,
        model=cfg.model,
        input_size=(1024, 1024) if cfg.model != "modnet" else (512, 512),
        expected_memory_mb=mem_mb,
        postprocess_ops=ops,
        warnings=warnings,
        errors=errors,
    )


def analyze_alpha_mask(mask_rows: List[List[int]], threshold: int = 128) -> MaskMetrics:
    """Compute foreground coverage ratio and tight bounding box (x, y, w, h) from a 2D alpha mask."""
    height = len(mask_rows)
    width = len(mask_rows[0]) if height > 0 else 0
    if width == 0:
        raise ValueError("Alpha mask cannot have empty rows")

    fg_count = 0
    min_x, min_y = width, height
    max_x, max_y = -1, -1

    for y, row in enumerate(mask_rows):
        if len(row) != width:
            raise ValueError(f"Row {y} width {len(row)} does not match expected width {width}")
        for x, val in enumerate(row):
            if val >= threshold:
                fg_count += 1
                min_x = min(min_x, x)
                min_y = min(min_y, y)
                max_x = max(max_x, x)
                max_y = max(max_y, y)

    total = width * height
    bbox: Optional[Tuple[int, int, int, int]] = None
    if fg_count > 0:
        bbox = (min_x, min_y, max_x - min_x + 1, max_y - min_y + 1)

    return MaskMetrics(
        width=width,
        height=height,
        total_pixels=total,
        foreground_pixels=fg_count,
        foreground_ratio=round(fg_count / total, 6),
        bounding_box=bbox,
    )
