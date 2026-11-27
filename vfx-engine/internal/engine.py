"""Core internal engine for vfx-engine."""

import math
from typing import List, Tuple
from .models import (
    ChromakeyConfig,
    MaskPolygon,
    MaskValidationResult,
    RGBColor,
    StabilizationPlan,
    TrackPoint,
    VFXFilterResult,
)


def rgb_to_yuv(color: RGBColor) -> Tuple[float, float, float]:
    """Convert 8-bit RGB to normalized BT.709 YUV."""
    r = color.r / 255.0
    g = color.g / 255.0
    b = color.b / 255.0
    y = 0.2126 * r + 0.7152 * g + 0.0722 * b
    u = -0.1146 * r - 0.3854 * g + 0.5000 * b
    v = 0.5000 * r - 0.4542 * g - 0.0458 * b
    return (round(y, 6), round(u, 6), round(v, 6))


def build_chromakey_spec(cfg: ChromakeyConfig) -> VFXFilterResult:
    """Build FFmpeg chromakey + despill filter string and WebGL GLSL uniforms."""
    hex_color = f"0x{cfg.key_color.r:02X}{cfg.key_color.g:02X}{cfg.key_color.b:02X}"
    yuv = rgb_to_yuv(cfg.key_color)
    despill_type = "green" if cfg.key_color.g >= cfg.key_color.b else "blue"
    ffmpeg_filter = (
        f"chromakey={hex_color}:{cfg.similarity:.3f}:{cfg.smoothness:.3f}"
        f",despill=type={despill_type}:mix={cfg.spill_reduction:.3f}"
    )
    uniforms = {
        "u_keyColor": [round(cfg.key_color.r / 255.0, 4), round(cfg.key_color.g / 255.0, 4), round(cfg.key_color.b / 255.0, 4)],
        "u_similarity": cfg.similarity,
        "u_smoothness": cfg.smoothness,
        "u_spill": cfg.spill_reduction,
    }
    return VFXFilterResult(
        hex_color=hex_color,
        yuv_chroma=yuv,
        ffmpeg_filter=ffmpeg_filter,
        glsl_uniforms=uniforms,
    )


def validate_mask_polygon(mask: MaskPolygon) -> MaskValidationResult:
    """Validate normalized [0, 1] polygon bounds and compute shoelace area."""
    errors: List[str] = []
    for idx, (x, y) in enumerate(mask.points):
        if not (0.0 <= x <= 1.0 and 0.0 <= y <= 1.0):
            errors.append(f"Vertex {idx} ({x}, {y}) is outside normalized [0, 1] range")

    n = len(mask.points)
    area = 0.0
    for i in range(n):
        x1, y1 = mask.points[i]
        x2, y2 = mask.points[(i + 1) % n]
        area += x1 * y2 - x2 * y1
    area = round(abs(area) * 0.5, 6)
    if area <= 1e-7:
        errors.append("Polygon has zero area (collinear vertices)")

    return MaskValidationResult(valid=len(errors) == 0, area_normalized=area, errors=errors)


def _mean_step_jitter(pts: List[TrackPoint]) -> float:
    if len(pts) < 2:
        return 0.0
    diffs = [math.hypot(pts[i + 1].x - pts[i].x, pts[i + 1].y - pts[i].y) for i in range(len(pts) - 1)]
    return round(sum(diffs) / len(diffs), 6)


def smooth_track_points(points: List[TrackPoint], window: int = 5) -> StabilizationPlan:
    """Apply confidence-weighted moving average smoothing to 2D tracking points."""
    ordered = sorted(points, key=lambda p: p.frame)
    half = window // 2
    smoothed: List[TrackPoint] = []
    max_disp = 0.0

    for i, pt in enumerate(ordered):
        lo = max(0, i - half)
        hi = min(len(ordered), i + half + 1)
        slice_pts = ordered[lo:hi]
        weights = [max(0.01, p.confidence) for p in slice_pts]
        w_sum = sum(weights)
        sx = sum(p.x * w for p, w in zip(slice_pts, weights)) / w_sum
        sy = sum(p.y * w for p, w in zip(slice_pts, weights)) / w_sum
        max_disp = max(max_disp, abs(pt.x - sx), abs(pt.y - sy))
        smoothed.append(TrackPoint(frame=pt.frame, x=round(sx, 6), y=round(sy, 6), confidence=pt.confidence))

    raw_jitter = _mean_step_jitter(ordered)
    smoothed_jitter = _mean_step_jitter(smoothed)
    crop_pct = round(min(25.0, max_disp * 2.0), 3)
    return StabilizationPlan(
        point_count=len(smoothed),
        raw_jitter=raw_jitter,
        smoothed_jitter=smoothed_jitter,
        recommended_crop_pct=crop_pct,
        smoothed_points=smoothed,
    )
