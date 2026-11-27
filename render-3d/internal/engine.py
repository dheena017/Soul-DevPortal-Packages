"""Core Cycles/EEVEE render preset builder and frame-time estimator for render-3d."""

from typing import Dict

from .models import ColorTransform, DenoiseBackend, RenderEngine, RenderJobSpec, RenderPresetRequest

RENDER_PRESETS: Dict[str, Dict[str, object]] = {
    "eevee_preview": {
        "engine": RenderEngine.BLENDER_EEVEE_NEXT,
        "width": 1280,
        "height": 720,
        "samples": 32,
        "denoiser": DenoiseBackend.NONE,
        "color_transform": ColorTransform.AGX,
    },
    "cycles_lookdev": {
        "engine": RenderEngine.CYCLES,
        "width": 1920,
        "height": 1080,
        "samples": 128,
        "denoiser": DenoiseBackend.OPENIMAGEDENOISE,
        "color_transform": ColorTransform.AGX,
    },
    "cycles_final_4k": {
        "engine": RenderEngine.CYCLES,
        "width": 3840,
        "height": 2160,
        "samples": 512,
        "denoiser": DenoiseBackend.OPTIX,
        "color_transform": ColorTransform.AGX,
    },
}


def list_render_presets() -> Dict[str, Dict[str, object]]:
    return RENDER_PRESETS


def estimate_seconds_per_frame(req: RenderPresetRequest) -> float:
    """Estimate per-frame render time from pixel count, sample budget, and engine."""
    megapixels = (req.width * req.height) / 1_000_000.0
    if req.engine == RenderEngine.BLENDER_WORKBENCH:
        base = 0.25 * megapixels
    elif req.engine == RenderEngine.BLENDER_EEVEE_NEXT:
        base = 0.6 * megapixels * (req.samples / 32.0)
    else:
        gpu_factor = 0.35 if req.use_gpu else 1.8
        bounce_factor = 0.6 + (req.max_bounces / 16.0)
        base = 2.2 * megapixels * (req.samples / 64.0) * gpu_factor * bounce_factor
    return round(max(0.1, base), 2)


def build_render_job(req: RenderPresetRequest) -> RenderJobSpec:
    """Build headless Blender CLI arguments and bpy scene overrides."""
    if req.frame_end < req.frame_start:
        raise ValueError("frame_end must be >= frame_start")
    total_frames = (req.frame_end - req.frame_start) + 1
    sec_per_frame = estimate_seconds_per_frame(req)

    cli_args = [
        "blender",
        "-b",
        req.blend_file,
        "-E",
        req.engine.value,
        "-o",
        req.output_pattern,
        "-F",
        "PNG",
        "-s",
        str(req.frame_start),
        "-e",
        str(req.frame_end),
        "-a" if total_frames > 1 else "-f",
        *([] if total_frames > 1 else [str(req.frame_start)]),
    ]

    bpy_overrides: Dict[str, object] = {
        "render.resolution_x": req.width,
        "render.resolution_y": req.height,
        "render.resolution_percentage": 100,
        "view_settings.view_transform": req.color_transform.value,
        "cycles.samples": req.samples,
        "cycles.use_adaptive_sampling": True,
        "cycles.max_bounces": req.max_bounces,
        "cycles.use_denoising": req.denoiser != DenoiseBackend.NONE,
        "cycles.denoiser": req.denoiser.value,
        "cycles.device": "GPU" if req.use_gpu else "CPU",
    }

    return RenderJobSpec(
        engine=req.engine,
        cli_args=cli_args,
        bpy_overrides=bpy_overrides,
        total_frames=total_frames,
        estimated_seconds_per_frame=sec_per_frame,
        estimated_total_seconds=round(sec_per_frame * total_frames, 2),
    )
