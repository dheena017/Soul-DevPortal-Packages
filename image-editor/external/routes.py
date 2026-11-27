"""FastAPI public router for @workspace/image-editor."""

from fastapi import APIRouter
from internal.engine import plan_image_transforms
from internal.models import TransformPipeline, TransformPlan

router = APIRouter(prefix="/api/image-editor", tags=["image-editor"])


@router.post("/plan-transforms", response_model=TransformPlan)
async def plan_transforms_endpoint(pipeline: TransformPipeline) -> TransformPlan:
    """Validate and plan an image transform pipeline."""
    return plan_image_transforms(pipeline)
