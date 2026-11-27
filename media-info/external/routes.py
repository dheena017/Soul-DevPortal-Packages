"""FastAPI public router for @workspace/media-info."""

from fastapi import APIRouter
from pydantic import BaseModel

from internal.engine import compute_aspect_ratio, parse_ffprobe_json
from internal.models import FFprobePayload, MediaInfoReport

router = APIRouter(prefix="/api/media-info", tags=["media-info"])


class AspectRatioBody(BaseModel):
    width: int
    height: int


@router.post("/parse/ffprobe", response_model=MediaInfoReport)
async def parse_ffprobe(payload: FFprobePayload) -> MediaInfoReport:
    """Parse ffprobe JSON streams and format metadata."""
    return parse_ffprobe_json(payload)


@router.post("/aspect-ratio")
async def get_aspect_ratio(body: AspectRatioBody) -> dict[str, str]:
    """Compute simplified integer aspect ratio for width x height."""
    return {"aspect_ratio": compute_aspect_ratio(body.width, body.height)}
