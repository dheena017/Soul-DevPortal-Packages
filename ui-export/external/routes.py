"""FastAPI public router for @workspace/ui-export."""

from fastapi import APIRouter
from internal.engine import generate_ui_code, get_health
from internal.models import ExportedArtifact, ExportHealthStatus, ExportRequest

router = APIRouter(prefix="/api/ui-export", tags=["ui-export"])


@router.get("/health", response_model=ExportHealthStatus)
async def health_check() -> ExportHealthStatus:
    """Report ui-export service status."""
    return get_health()


@router.post("/generate", response_model=ExportedArtifact)
async def generate_endpoint(req: ExportRequest) -> ExportedArtifact:
    """Generate React TSX, HTML/CSS, or Vue SFC code from a UINode tree."""
    return generate_ui_code(req)
