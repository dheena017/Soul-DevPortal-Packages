"""Core internal engine for auto-reframe: aspect-ratio crop-box calculator and FFmpeg crop filter builder."""

from collections import defaultdict
from typing import Dict, List, Tuple
from .models import (
    CropKeyframe,
    ReframePlan,
    ReframeRequest,
    SubjectBBox,
    TargetAspectRatio,
)

_ASPECT_VALUES: Dict[TargetAspectRatio, Tuple[int, int]] = {
    TargetAspectRatio.VERTICAL_9_16: (9, 16),
    TargetAspectRatio.SQUARE_1_1: (1, 1),
    TargetAspectRatio.PORTRAIT_4_5: (4, 5),
    TargetAspectRatio.CLASSIC_4_3: (4, 3),
    TargetAspectRatio.LANDSCAPE_16_9: (16, 9),
}


def _make_even(n: int) -> int:
    return max(2, n - (n % 2))


def compute_crop_dimensions(source_w: int, source_h: int, target_aspect: TargetAspectRatio) -> Tuple[int, int]:
    """Compute largest even-dimension crop box fitting inside source_w x source_h at target_aspect."""
    ar_w, ar_h = _ASPECT_VALUES[target_aspect]
    target_ratio = ar_w / ar_h
    source_ratio = source_w / source_h

    if source_ratio > target_ratio:
        crop_h = _make_even(source_h)
        crop_w = _make_even(int(round(crop_h * target_ratio)))
    else:
        crop_w = _make_even(source_w)
        crop_h = _make_even(int(round(crop_w / target_ratio)))

    return min(crop_w, _make_even(source_w)), min(crop_h, _make_even(source_h))


def _clamp(val: int, lo: int, hi: int) -> int:
    return max(lo, min(hi, val))


def compute_reframe_plan(req: ReframeRequest) -> ReframePlan:
    """Calculate smoothed subject-centered crop keyframes and FFmpeg crop filter."""
    crop_w, crop_h = compute_crop_dimensions(req.source_width, req.source_height, req.target_aspect)
    max_x = max(0, req.source_width - crop_w)
    max_y = max(0, req.source_height - crop_h)

    if not req.subjects:
        cx = max_x // 2
        cy = max_y // 2
        kf = CropKeyframe(frame_index=0, crop_x=cx, crop_y=cy, crop_w=crop_w, crop_h=crop_h)
        return ReframePlan(
            source_width=req.source_width,
            source_height=req.source_height,
            target_aspect=req.target_aspect,
            crop_w=crop_w,
            crop_h=crop_h,
            average_crop_x=cx,
            average_crop_y=cy,
            keyframes=[kf],
            ffmpeg_crop_filter=f"crop={crop_w}:{crop_h}:{cx}:{cy}",
        )

    # Group subjects by frame_index and compute confidence-weighted center
    by_frame: Dict[int, List[SubjectBBox]] = defaultdict(list)
    for s in req.subjects:
        by_frame[s.frame_index].append(s)

    raw_frames: List[Tuple[int, int, int]] = []
    for fidx in sorted(by_frame.keys()):
        boxes = by_frame[fidx]
        total_w = sum(max(0.01, b.confidence) for b in boxes)
        center_x = sum((b.x + b.width / 2.0) * max(0.01, b.confidence) for b in boxes) / total_w
        center_y = sum((b.y + b.height / 2.0) * max(0.01, b.confidence) for b in boxes) / total_w
        cx = _clamp(int(round(center_x - crop_w / 2.0)), 0, max_x)
        cy = _clamp(int(round(center_y - crop_h / 2.0)), 0, max_y)
        raw_frames.append((fidx, cx, cy))

    # Moving average smoothing
    half_win = req.smoothing_window // 2
    keyframes: List[CropKeyframe] = []
    for i, (fidx, _, _) in enumerate(raw_frames):
        lo = max(0, i - half_win)
        hi = min(len(raw_frames), i + half_win + 1)
        slice_kf = raw_frames[lo:hi]
        sx = int(round(sum(k[1] for k in slice_kf) / len(slice_kf)))
        sy = int(round(sum(k[2] for k in slice_kf) / len(slice_kf)))
        keyframes.append(
            CropKeyframe(
                frame_index=fidx,
                crop_x=_clamp(sx, 0, max_x),
                crop_y=_clamp(sy, 0, max_y),
                crop_w=crop_w,
                crop_h=crop_h,
            )
        )

    avg_x = int(round(sum(k.crop_x for k in keyframes) / len(keyframes)))
    avg_y = int(round(sum(k.crop_y for k in keyframes) / len(keyframes)))
    ffmpeg_filter = f"crop={crop_w}:{crop_h}:{avg_x}:{avg_y}"

    return ReframePlan(
        source_width=req.source_width,
        source_height=req.source_height,
        target_aspect=req.target_aspect,
        crop_w=crop_w,
        crop_h=crop_h,
        average_crop_x=avg_x,
        average_crop_y=avg_y,
        keyframes=keyframes,
        ffmpeg_crop_filter=ffmpeg_filter,
    )
