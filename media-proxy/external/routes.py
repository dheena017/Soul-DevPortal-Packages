"""FastAPI public router for @workspace/media-proxy."""

from fastapi import APIRouter
from internal.engine import build_ffmpeg_args, plan_proxy_transcode
from internal.models import (
    FFmpegCommandRequest,
    FFmpegCommandSpec,
    ProxyPlanRequest,
    ProxyProfilePlan,
)

router = APIRouter(prefix="/api/media-proxy", tags=["media-proxy"])


@router.post("/plan", response_model=ProxyProfilePlan)
async def plan_endpoint(req: ProxyPlanRequest) -> ProxyProfilePlan:
    """Compute a proxy transcode profile and estimated file size."""
    return plan_proxy_transcode(req.source, req.preset)


@router.post("/ffmpeg-args", response_model=FFmpegCommandSpec)
async def ffmpeg_args_endpoint(req: FFmpegCommandRequest) -> FFmpegCommandSpec:
    """Generate deterministic FFmpeg CLI arguments for a proxy transcode."""
    return build_ffmpeg_args(req.source, req.preset, req.input_path, req.output_path)
