"""FastAPI public router for @workspace/screen-recorder."""

from fastapi import APIRouter
from internal.engine import build_webm_to_mp4_remux, recommend_mediarecorder_profile
from internal.models import (
    CaptureConstraints,
    MediaRecorderProfile,
    RemuxCommandSpec,
    RemuxRequest,
)

router = APIRouter(prefix="/api/screen-recorder", tags=["screen-recorder"])


@router.post("/profile", response_model=MediaRecorderProfile)
async def profile_endpoint(constraints: CaptureConstraints) -> MediaRecorderProfile:
    """Recommend MediaRecorder mimeType and bitrate settings."""
    return recommend_mediarecorder_profile(constraints)


@router.post("/build-remux", response_model=RemuxCommandSpec)
async def build_remux_endpoint(req: RemuxRequest) -> RemuxCommandSpec:
    """Build FFmpeg command to remux WebM capture into MP4."""
    return build_webm_to_mp4_remux(req)
