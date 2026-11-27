"""FastAPI public router for @workspace/social-publish."""

from typing import List
from fastapi import APIRouter
from internal.engine import list_platform_specs, plan_social_publish
from internal.models import PlatformSpec, PublishPlan, PublishPostRequest

router = APIRouter(prefix="/api/social-publish", tags=["social-publish"])


@router.get("/platforms", response_model=List[PlatformSpec])
async def platforms_endpoint() -> List[PlatformSpec]:
    """List supported social platforms and their media/caption constraints."""
    return list_platform_specs()


@router.post("/plan", response_model=PublishPlan)
async def plan_endpoint(req: PublishPostRequest) -> PublishPlan:
    """Validate and format a multi-platform social publish plan."""
    return plan_social_publish(req)
