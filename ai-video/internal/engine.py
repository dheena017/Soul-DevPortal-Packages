"""Core internal engine for ai-video: model registry, resolution snapping, recommendation, and validation."""

from typing import Dict, List, Optional, Tuple
from .models import (
    DeploymentTarget,
    SnapResolutionRequest,
    SnapResolutionResult,
    VideoGenRequest,
    VideoHealthStatus,
    VideoModelRecommendation,
    VideoModelRecommendationRequest,
    VideoModelSpec,
    VideoValidationResult,
)

_MODEL_REGISTRY: Dict[str, VideoModelSpec] = {
    "ltx-2.5": VideoModelSpec(
        id="ltx-2.5",
        name="LTX-2.5",
        target=DeploymentTarget.LOCAL,
        max_width=1280,
        max_height=768,
        dimension_step=32,
        min_vram_gb=12.0,
        recommended_vram_gb=16.0,
        max_duration_sec=10.0,
        supported_fps=[24, 25, 30],
        supports_i2v=True,
        cost_per_sec_usd=0.0,
    ),
    "wan-2.2": VideoModelSpec(
        id="wan-2.2",
        name="Wan 2.2",
        target=DeploymentTarget.LOCAL,
        max_width=1280,
        max_height=720,
        dimension_step=16,
        min_vram_gb=16.0,
        recommended_vram_gb=24.0,
        max_duration_sec=8.0,
        supported_fps=[16, 24],
        supports_i2v=True,
        cost_per_sec_usd=0.0,
    ),
    "hunyuanvideo-1.5": VideoModelSpec(
        id="hunyuanvideo-1.5",
        name="HunyuanVideo 1.5",
        target=DeploymentTarget.LOCAL,
        max_width=1280,
        max_height=720,
        dimension_step=16,
        min_vram_gb=24.0,
        recommended_vram_gb=48.0,
        max_duration_sec=10.0,
        supported_fps=[24],
        supports_i2v=True,
        cost_per_sec_usd=0.0,
    ),
    "cogvideox-1.5": VideoModelSpec(
        id="cogvideox-1.5",
        name="CogVideoX-1.5",
        target=DeploymentTarget.LOCAL,
        max_width=1360,
        max_height=768,
        dimension_step=16,
        min_vram_gb=16.0,
        recommended_vram_gb=24.0,
        max_duration_sec=10.0,
        supported_fps=[8, 16, 24],
        supports_i2v=True,
        cost_per_sec_usd=0.0,
    ),
    "veo-3.1": VideoModelSpec(
        id="veo-3.1",
        name="Veo 3.1",
        target=DeploymentTarget.CLOUD,
        max_width=1920,
        max_height=1080,
        dimension_step=8,
        min_vram_gb=0.0,
        recommended_vram_gb=0.0,
        max_duration_sec=16.0,
        supported_fps=[24, 30],
        supports_i2v=True,
        cost_per_sec_usd=0.35,
    ),
    "seedance-2.5": VideoModelSpec(
        id="seedance-2.5",
        name="Seedance 2.5",
        target=DeploymentTarget.CLOUD,
        max_width=1920,
        max_height=1080,
        dimension_step=8,
        min_vram_gb=0.0,
        recommended_vram_gb=0.0,
        max_duration_sec=12.0,
        supported_fps=[24, 30],
        supports_i2v=True,
        cost_per_sec_usd=0.20,
    ),
    "wan-3.0": VideoModelSpec(
        id="wan-3.0",
        name="Wan 3.0",
        target=DeploymentTarget.CLOUD,
        max_width=1920,
        max_height=1080,
        dimension_step=16,
        min_vram_gb=0.0,
        recommended_vram_gb=0.0,
        max_duration_sec=15.0,
        supported_fps=[24, 30],
        supports_i2v=True,
        cost_per_sec_usd=0.18,
    ),
    "kling-4.0": VideoModelSpec(
        id="kling-4.0",
        name="Kling 4.0",
        target=DeploymentTarget.CLOUD,
        max_width=1920,
        max_height=1080,
        dimension_step=8,
        min_vram_gb=0.0,
        recommended_vram_gb=0.0,
        max_duration_sec=15.0,
        supported_fps=[24, 30, 60],
        supports_i2v=True,
        cost_per_sec_usd=0.28,
    ),
    "runway-gen-4.5": VideoModelSpec(
        id="runway-gen-4.5",
        name="Runway Gen-4.5",
        target=DeploymentTarget.CLOUD,
        max_width=1920,
        max_height=1080,
        dimension_step=8,
        min_vram_gb=0.0,
        recommended_vram_gb=0.0,
        max_duration_sec=16.0,
        supported_fps=[24, 30],
        supports_i2v=True,
        cost_per_sec_usd=0.40,
    ),
}


def list_models(target: Optional[DeploymentTarget] = None) -> List[VideoModelSpec]:
    """List all registered video generation models, optionally filtered by target."""
    models = list(_MODEL_REGISTRY.values())
    if target is not None:
        models = [m for m in models if m.target == target]
    return models


def get_model(model_id: str) -> VideoModelSpec:
    """Retrieve a video model specification by ID or raise ValueError."""
    key = model_id.strip().lower()
    if key not in _MODEL_REGISTRY:
        raise ValueError(f"Unknown video model '{model_id}'. Available: {', '.join(_MODEL_REGISTRY)}")
    return _MODEL_REGISTRY[key]


def estimate_vram_gb(spec: VideoModelSpec, width: int, height: int, duration_sec: float) -> float:
    """Estimate required VRAM in GB for a local model based on pixel area and duration."""
    if spec.target == DeploymentTarget.CLOUD:
        return 0.0
    base_pixels = 1280 * 720
    req_pixels = width * height
    pixel_factor = max(0.6, req_pixels / base_pixels)
    duration_factor = 1.0 + max(0.0, (duration_sec - 5.0) * 0.06)
    return round(spec.min_vram_gb * pixel_factor * duration_factor, 2)


def snap_resolution(req: SnapResolutionRequest) -> SnapResolutionResult:
    """Snap target width/height to the model's max bounds and dimension_step multiple."""
    spec = get_model(req.model_id)
    step = spec.dimension_step
    is_portrait = req.target_height > req.target_width
    bound_w = spec.max_height if is_portrait else spec.max_width
    bound_h = spec.max_width if is_portrait else spec.max_height

    clamped_w = min(req.target_width, bound_w)
    clamped_h = min(req.target_height, bound_h)
    snapped_w = max(step, (clamped_w // step) * step)
    snapped_h = max(step, (clamped_h // step) * step)

    return SnapResolutionResult(
        model_id=spec.id,
        width=snapped_w,
        height=snapped_h,
        dimension_step=step,
        changed=(snapped_w != req.target_width or snapped_h != req.target_height),
    )


def recommend_video_model(req: VideoModelRecommendationRequest) -> VideoModelRecommendation:
    """Recommend the best local or cloud video model given VRAM, cost, resolution, and duration."""
    candidates = list_models(target=req.prefer_target)
    if not candidates:
        candidates = list_models()

    scored: List[Tuple[int, VideoModelSpec, float, float, List[str]]] = []
    for spec in candidates:
        score = 0
        reasons: List[str] = []
        est_vram = estimate_vram_gb(spec, req.width, req.height, req.duration_sec)
        est_cost = round(spec.cost_per_sec_usd * req.duration_sec, 4)

        if spec.target == DeploymentTarget.LOCAL:
            if req.available_vram_gb >= est_vram:
                score += 40
                reasons.append(f"Fits {req.available_vram_gb:.1f} GB VRAM (~{est_vram:.1f} GB needed).")
            else:
                score -= 55
                reasons.append(f"Exceeds {req.available_vram_gb:.1f} GB VRAM (~{est_vram:.1f} GB needed).")
        else:
            if req.max_cost_usd is None or est_cost <= req.max_cost_usd:
                score += 30
                reasons.append(f"Estimated cloud cost ${est_cost:.2f}.")
            else:
                score -= 45
                reasons.append(f"Cost ${est_cost:.2f} exceeds ${req.max_cost_usd:.2f} budget.")

        if req.duration_sec <= spec.max_duration_sec:
            score += 20
        else:
            score -= 40
            reasons.append(f"Duration {req.duration_sec}s exceeds {spec.max_duration_sec}s max.")

        if max(req.width, req.height) <= max(spec.max_width, spec.max_height) and min(req.width, req.height) <= min(spec.max_width, spec.max_height):
            score += 15
        else:
            score -= 30
            reasons.append(f"Resolution exceeds {spec.max_width}x{spec.max_height} max.")

        if req.fps in spec.supported_fps:
            score += 10
        else:
            score -= 10

        if req.requires_i2v and not spec.supports_i2v:
            score -= 50

        if req.prefer_target is None and spec.target == DeploymentTarget.LOCAL and req.available_vram_gb >= est_vram:
            score += 10

        scored.append((score, spec, est_vram, est_cost, reasons))

    scored.sort(key=lambda item: item[0], reverse=True)
    _, best_spec, best_vram, best_cost, best_reasons = scored[0]
    return VideoModelRecommendation(
        recommended=best_spec,
        alternatives=[item[1] for item in scored[1:4]],
        estimated_vram_gb=best_vram,
        estimated_cost_usd=best_cost,
        reasons=best_reasons,
    )


def validate_generation_request(req: VideoGenRequest) -> VideoValidationResult:
    """Validate a video generation request against model constraints and estimate cost/VRAM."""
    spec = get_model(req.model_id)
    errors: List[str] = []
    warnings: List[str] = []

    max_long = max(spec.max_width, spec.max_height)
    max_short = min(spec.max_width, spec.max_height)
    req_long = max(req.width, req.height)
    req_short = min(req.width, req.height)

    if req_long > max_long or req_short > max_short:
        errors.append(
            f"Resolution {req.width}x{req.height} exceeds max {spec.max_width}x{spec.max_height} for {spec.name}."
        )
    if req.width % spec.dimension_step != 0 or req.height % spec.dimension_step != 0:
        errors.append(
            f"Width and height must be divisible by {spec.dimension_step} for {spec.name}."
        )
    if req.duration_sec > spec.max_duration_sec:
        errors.append(
            f"Duration {req.duration_sec}s exceeds max {spec.max_duration_sec}s for {spec.name}."
        )
    if req.fps not in spec.supported_fps:
        errors.append(
            f"FPS {req.fps} is not supported by {spec.name}. Supported: {spec.supported_fps}."
        )
    if req.image_url and not spec.supports_i2v:
        errors.append(f"{spec.name} does not support image-to-video (image_url).")

    est_vram = estimate_vram_gb(spec, req.width, req.height, req.duration_sec)
    if spec.target == DeploymentTarget.LOCAL and req.available_vram_gb is not None:
        if req.available_vram_gb < est_vram:
            errors.append(
                f"Insufficient VRAM: {req.available_vram_gb} GB available, ~{est_vram} GB required."
            )
        elif req.available_vram_gb < spec.recommended_vram_gb:
            warnings.append(
                f"Available VRAM ({req.available_vram_gb} GB) is below recommended ({spec.recommended_vram_gb} GB); CPU offload may be needed."
            )

    est_cost = round(spec.cost_per_sec_usd * req.duration_sec, 4)
    frames = max(1, round(req.duration_sec * req.fps))

    return VideoValidationResult(
        valid=len(errors) == 0,
        model_id=spec.id,
        target=spec.target,
        errors=errors,
        warnings=warnings,
        estimated_vram_gb=est_vram,
        estimated_cost_usd=est_cost,
        normalized_frames=frames,
    )


def get_health() -> VideoHealthStatus:
    """Return service health metadata for ai-video."""
    return VideoHealthStatus(registered_models=len(_MODEL_REGISTRY))
