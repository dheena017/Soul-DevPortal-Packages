"""FastAPI public router for @workspace/color-luts."""

from fastapi import APIRouter
from internal.engine import build_color_grade_filter, parse_cube_lut
from internal.models import ColorFilterResult, ColorGradeConfig, CubeLUTMetadata, CubeParseRequest

router = APIRouter(prefix="/api/color-luts", tags=["color-luts"])


@router.post("/parse-cube", response_model=CubeLUTMetadata)
async def parse_cube_endpoint(req: CubeParseRequest) -> CubeLUTMetadata:
    """Parse and validate a .cube 3D LUT file."""
    return parse_cube_lut(req.content)


@router.post("/build-grade", response_model=ColorFilterResult)
async def build_grade_endpoint(cfg: ColorGradeConfig) -> ColorFilterResult:
    """Build FFmpeg eq/lut3d/tonemap filter chain and Three.js uniforms."""
    return build_color_grade_filter(cfg)
