"""Core internal engine for motion-2d."""

from typing import Any, Dict, List
from .models import (
    AnimatedProperty,
    CubicBezier,
    EasingType,
    LottieSummary,
    MotionLayer,
    PropValue,
    SampledFrame,
)

_PRESET_BEZIERS: Dict[str, CubicBezier] = {
    "ease_in": CubicBezier(p1x=0.42, p1y=0.0, p2x=1.0, p2y=1.0),
    "ease_out": CubicBezier(p1x=0.0, p1y=0.0, p2x=0.58, p2y=1.0),
    "ease_in_out": CubicBezier(p1x=0.42, p1y=0.0, p2x=0.58, p2y=1.0),
}


def _cubic_sample(u: float, p1: float, p2: float) -> float:
    inv = 1.0 - u
    return 3.0 * inv * inv * u * p1 + 3.0 * inv * u * u * p2 + u * u * u


def evaluate_bezier(t: float, p1x: float, p1y: float, p2x: float, p2y: float) -> float:
    """Evaluate a CSS-style cubic-bezier(p1x, p1y, p2x, p2y) curve at normalized time t in [0, 1]."""
    if t <= 0.0:
        return 0.0
    if t >= 1.0:
        return 1.0
    lo, hi = 0.0, 1.0
    u = t
    for _ in range(24):
        u = 0.5 * (lo + hi)
        x = _cubic_sample(u, p1x, p2x)
        if abs(x - t) < 1e-6:
            break
        if x < t:
            lo = u
        else:
            hi = u
    return round(_cubic_sample(u, p1y, p2y), 6)


def _apply_easing(t: float, easing: EasingType, bezier: CubicBezier | None) -> float:
    if easing == "linear":
        return t
    if easing == "cubic_bezier":
        b = bezier or CubicBezier()
        return evaluate_bezier(t, b.p1x, b.p1y, b.p2x, b.p2y)
    preset = _PRESET_BEZIERS[easing]
    return evaluate_bezier(t, preset.p1x, preset.p1y, preset.p2x, preset.p2y)


def _lerp_value(a: PropValue, b: PropValue, alpha: float) -> PropValue:
    if isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            raise ValueError(f"Keyframe vector length mismatch: {len(a)} vs {len(b)}")
        return [round(x + (y - x) * alpha, 6) for x, y in zip(a, b)]
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return round(float(a) + (float(b) - float(a)) * alpha, 6)
    raise ValueError("Cannot interpolate between scalar and vector keyframe values")


def interpolate_property(prop: AnimatedProperty, time_sec: float) -> PropValue:
    """Interpolate an animated scalar or vector property at time_sec."""
    kfs = sorted(prop.keyframes, key=lambda k: k.time_sec)
    if time_sec <= kfs[0].time_sec:
        return kfs[0].value
    if time_sec >= kfs[-1].time_sec:
        return kfs[-1].value

    for i in range(len(kfs) - 1):
        k0, k1 = kfs[i], kfs[i + 1]
        if k0.time_sec <= time_sec <= k1.time_sec:
            span = k1.time_sec - k0.time_sec
            if span <= 0:
                return k1.value
            raw_t = (time_sec - k0.time_sec) / span
            eased_t = _apply_easing(raw_t, k0.easing, k0.bezier)
            return _lerp_value(k0.value, k1.value, eased_t)
    return kfs[-1].value


def sample_timeline(layer: MotionLayer, fps: int = 30) -> List[SampledFrame]:
    """Sample all animated properties of a MotionLayer across frames."""
    total_frames = max(1, int(round(layer.duration_sec * fps)))
    frames: List[SampledFrame] = []
    for f in range(total_frames + 1):
        t = round(min(layer.duration_sec, f / fps), 6)
        vals = {prop.name: interpolate_property(prop, t) for prop in layer.properties}
        frames.append(SampledFrame(frame=f, time_sec=t, values=vals))
    return frames


def validate_lottie_payload(data: Dict[str, Any]) -> LottieSummary:
    """Validate a Lottie JSON structure and extract composition metadata."""
    errors: List[str] = []
    warnings: List[str] = []
    required = ["v", "fr", "ip", "op", "w", "h", "layers"]
    for key in required:
        if key not in data:
            errors.append(f"Missing required Lottie field '{key}'")

    if errors:
        return LottieSummary(valid=False, errors=errors, warnings=warnings)

    fr = float(data.get("fr", 0))
    ip = float(data.get("ip", 0))
    op = float(data.get("op", 0))
    w = int(data.get("w", 0))
    h = int(data.get("h", 0))
    layers = data.get("layers", [])

    if fr <= 0:
        errors.append("Lottie frame rate 'fr' must be > 0")
    if op <= ip:
        errors.append(f"Lottie out-point 'op' ({op}) must be > in-point 'ip' ({ip})")
    if w <= 0 or h <= 0:
        errors.append("Lottie dimensions 'w' and 'h' must be positive")
    if not isinstance(layers, list):
        errors.append("Lottie 'layers' must be a list")
        layers = []
    elif len(layers) == 0:
        warnings.append("Lottie composition has 0 layers")

    duration = round((op - ip) / fr, 6) if fr > 0 and op > ip else 0.0
    return LottieSummary(
        valid=len(errors) == 0,
        version=str(data.get("v", "")),
        width=w,
        height=h,
        fps=fr,
        duration_sec=duration,
        layer_count=len(layers),
        errors=errors,
        warnings=warnings,
    )
