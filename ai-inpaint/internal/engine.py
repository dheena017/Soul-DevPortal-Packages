"""Core internal engine for ai-inpaint: SAM 2 / ProPainter / cloud registry, mask geometry, SVG masks, and temporal chunking."""

from typing import Dict, List, Optional, Tuple
from .models import (
    FrameChunk,
    InpaintHealthStatus,
    InpaintJobPlan,
    InpaintJobRequest,
    InpaintModelRecommendation,
    InpaintModelRecommendationRequest,
    InpaintModelSpec,
    InpaintTarget,
    KonvaStrokeRequest,
    MaskBBox,
    MaskPoint,
    MaskRegion,
    MaskShape,
    MaskSvgRequest,
    MaskSvgResult,
)

_INPAINT_MODELS: Dict[str, InpaintModelSpec] = {
    "sam-2": InpaintModelSpec(
        id="sam-2",
        name="SAM 2",
        target=InpaintTarget.LOCAL,
        role="segmentation-mask",
        supports_temporal_propagation=True,
        default_temporal_window=48,
        min_vram_gb=8.0,
    ),
    "propainter": InpaintModelSpec(
        id="propainter",
        name="ProPainter",
        target=InpaintTarget.LOCAL,
        role="video-inpainting",
        supports_temporal_propagation=True,
        default_temporal_window=32,
        min_vram_gb=12.0,
    ),
    "kling-4.0": InpaintModelSpec(
        id="kling-4.0",
        name="Kling 4.0",
        target=InpaintTarget.CLOUD,
        role="video-inpainting",
        supports_temporal_propagation=True,
        default_temporal_window=120,
        min_vram_gb=0.0,
    ),
    "minimax-h3": InpaintModelSpec(
        id="minimax-h3",
        name="MiniMax H3",
        target=InpaintTarget.CLOUD,
        role="video-inpainting",
        supports_temporal_propagation=True,
        default_temporal_window=120,
        min_vram_gb=0.0,
    ),
}


def list_inpaint_models(target: Optional[InpaintTarget] = None) -> List[InpaintModelSpec]:
    """List registered segmentation and inpainting models."""
    models = list(_INPAINT_MODELS.values())
    if target is not None:
        models = [m for m in models if m.target == target]
    return models


def recommend_inpaint_model(req: InpaintModelRecommendationRequest) -> InpaintModelRecommendation:
    """Recommend the best segmentation or video inpainting model for the given VRAM and resolution."""
    candidates = list_inpaint_models(target=req.prefer_target)
    if not candidates:
        candidates = list_inpaint_models()

    is_hd_plus = (req.frame_width * req.frame_height) > (1280 * 720)
    scored: List[Tuple[int, InpaintModelSpec, List[str]]] = []
    for spec in candidates:
        score = 0
        reasons: List[str] = []
        needed_vram = spec.min_vram_gb * (1.35 if (spec.target == InpaintTarget.LOCAL and is_hd_plus) else 1.0)

        if spec.role == req.role:
            score += 35
            reasons.append(f"Matches requested role '{req.role}'.")
        else:
            score -= 15

        if needed_vram <= req.available_vram_gb:
            score += 40
            reasons.append(f"Fits {req.available_vram_gb:.1f} GB VRAM (needs ~{needed_vram:.1f} GB).")
        else:
            score -= 50
            reasons.append(f"Exceeds {req.available_vram_gb:.1f} GB VRAM (needs ~{needed_vram:.1f} GB).")

        if req.prefer_target is None and spec.target == InpaintTarget.LOCAL and needed_vram <= req.available_vram_gb:
            score += 5

        scored.append((score, spec, reasons))

    scored.sort(key=lambda item: item[0], reverse=True)
    _, best_spec, best_reasons = scored[0]
    return InpaintModelRecommendation(
        recommended=best_spec,
        alternatives=[item[1] for item in scored[1:]],
        reasons=best_reasons,
    )


def polygon_area(points: List[MaskPoint]) -> float:
    """Compute polygon area using the shoelace formula."""
    if len(points) < 3:
        return 0.0
    area = 0.0
    n = len(points)
    for i in range(n):
        j = (i + 1) % n
        area += points[i].x * points[j].y - points[j].x * points[i].y
    return abs(area) / 2.0


def compute_region_area(region: MaskRegion) -> float:
    """Compute masked pixel area for a bbox or polygon region."""
    if region.shape == MaskShape.BBOX:
        if region.bbox is None:
            raise ValueError(f"Region '{region.id}' has shape='bbox' but no bbox provided.")
        return float(region.bbox.width * region.bbox.height)
    if len(region.points) < 3:
        raise ValueError(f"Region '{region.id}' has shape='polygon' but fewer than 3 points.")
    return polygon_area(region.points)


def stroke_to_mask_region(req: KonvaStrokeRequest) -> MaskRegion:
    """Convert a react-konva flat [x1, y1, x2, y2, ...] brush stroke into a MaskRegion."""
    if len(req.flat_points) % 2 != 0:
        raise ValueError("flat_points must contain an even number of coordinates [x1, y1, ...].")

    pad = req.stroke_width // 2
    pts: List[MaskPoint] = []
    for i in range(0, len(req.flat_points), 2):
        x = max(0, min(req.frame_width, round(req.flat_points[i])))
        y = max(0, min(req.frame_height, round(req.flat_points[i + 1])))
        pts.append(MaskPoint(x=x, y=y))

    min_x = max(0, min(p.x for p in pts) - pad)
    min_y = max(0, min(p.y for p in pts) - pad)
    max_x = min(req.frame_width, max(p.x for p in pts) + pad)
    max_y = min(req.frame_height, max(p.y for p in pts) + pad)
    width = max(1, max_x - min_x)
    height = max(1, max_y - min_y)

    feather = max(0, min(64, req.stroke_width // 4))
    if req.as_bbox or len(pts) < 3:
        return MaskRegion(
            id=req.region_id,
            shape=MaskShape.BBOX,
            bbox=MaskBBox(x=min_x, y=min_y, width=width, height=height),
            feather_px=feather,
        )

    return MaskRegion(
        id=req.region_id,
        shape=MaskShape.POLYGON,
        points=pts,
        feather_px=feather,
    )


def render_mask_svg(req: MaskSvgRequest) -> MaskSvgResult:
    """Render MaskRegion list into a black/white alpha-mask SVG."""
    shapes: List[str] = []
    for region in req.regions:
        if region.shape == MaskShape.BBOX and region.bbox is not None:
            b = region.bbox
            shapes.append(
                f'<rect x="{b.x}" y="{b.y}" width="{b.width}" height="{b.height}" fill="#ffffff" />'
            )
        elif region.points:
            pts_attr = " ".join(f"{p.x},{p.y}" for p in region.points)
            shapes.append(f'<polygon points="{pts_attr}" fill="#ffffff" />')

    body = "".join(shapes)
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{req.frame_width}" height="{req.frame_height}" '
        f'viewBox="0 0 {req.frame_width} {req.frame_height}">'
        f'<rect width="100%" height="100%" fill="#000000" />{body}</svg>'
    )
    return MaskSvgResult(
        svg=svg,
        width=req.frame_width,
        height=req.frame_height,
        region_count=len(req.regions),
    )


def build_temporal_chunks(total_frames: int, window: int, overlap: int) -> List[FrameChunk]:
    """Split total_frames into overlapping temporal windows for memory-bounded video inpainting."""
    if overlap >= window:
        raise ValueError("temporal_overlap must be smaller than temporal_window.")
    chunks: List[FrameChunk] = []
    stride = window - overlap
    start = 0
    idx = 0
    while start < total_frames:
        end = min(total_frames - 1, start + window - 1)
        chunks.append(FrameChunk(chunk_index=idx, start_frame=start, end_frame=end))
        if end == total_frames - 1:
            break
        start += stride
        idx += 1
    return chunks


def plan_inpaint_job(req: InpaintJobRequest) -> InpaintJobPlan:
    """Validate mask regions, compute coverage %, temporal chunks, and optional FFmpeg delogo fallback."""
    key = req.model_id.strip().lower()
    if key not in _INPAINT_MODELS:
        raise ValueError(f"Unknown inpaint model '{req.model_id}'.")
    spec = _INPAINT_MODELS[key]

    warnings: List[str] = []
    total_area = 0.0
    delogo_filters: List[str] = []

    for region in req.regions:
        area = compute_region_area(region)
        total_area += area
        if region.shape == MaskShape.BBOX and region.bbox is not None:
            if region.bbox.x + region.bbox.width > req.frame_width or region.bbox.y + region.bbox.height > req.frame_height:
                warnings.append(f"Region '{region.id}' bbox extends outside {req.frame_width}x{req.frame_height} frame.")
            delogo_filters.append(
                f"delogo=x={region.bbox.x}:y={region.bbox.y}:w={region.bbox.width}:h={region.bbox.height}"
            )
        else:
            for pt in region.points:
                if pt.x > req.frame_width or pt.y > req.frame_height:
                    warnings.append(f"Region '{region.id}' polygon point ({pt.x},{pt.y}) exceeds frame bounds.")
                    break

    frame_pixels = float(req.frame_width * req.frame_height)
    coverage_pct = round(min(100.0, (total_area / frame_pixels) * 100.0), 2)
    if coverage_pct > 40.0:
        warnings.append(f"High mask coverage ({coverage_pct}%) may cause temporal hallucination artifacts.")

    window = req.temporal_window or spec.default_temporal_window
    chunks = build_temporal_chunks(req.total_frames, window, min(req.temporal_overlap, window - 1))
    est_vram = spec.min_vram_gb if spec.target == InpaintTarget.LOCAL else 0.0
    if spec.target == InpaintTarget.LOCAL and (req.frame_width * req.frame_height) > (1280 * 720):
        est_vram = round(est_vram * 1.35, 2)

    return InpaintJobPlan(
        valid=len([w for w in warnings if "exceeds" in w or "outside" in w]) == 0,
        model_id=spec.id,
        total_masked_area_px=round(total_area, 2),
        mask_coverage_pct=coverage_pct,
        chunk_ranges=chunks,
        estimated_vram_gb=est_vram,
        ffmpeg_delogo_fallback=",".join(delogo_filters) if delogo_filters else None,
        warnings=warnings,
    )


def get_health() -> InpaintHealthStatus:
    """Return service health metadata for ai-inpaint."""
    return InpaintHealthStatus(registered_models=len(_INPAINT_MODELS))
