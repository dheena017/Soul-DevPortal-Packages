"""FastAPI public router for @workspace/scriptwriter."""

from typing import List
from fastapi import APIRouter
from internal.engine import extract_shot_list, parse_fountain
from internal.models import ParseScriptRequest, ParsedScreenplay, ShotItem

router = APIRouter(prefix="/api/scriptwriter", tags=["scriptwriter"])


@router.post("/parse", response_model=ParsedScreenplay)
async def parse_screenplay_endpoint(req: ParseScriptRequest) -> ParsedScreenplay:
    """Parse a Fountain screenplay into structured scene, dialogue, and action elements."""
    return parse_fountain(req.fountain_text, title=req.title)


@router.post("/shot-list", response_model=List[ShotItem])
async def shot_list_endpoint(req: ParseScriptRequest) -> List[ShotItem]:
    """Parse a Fountain screenplay and extract a production shot list."""
    parsed = parse_fountain(req.fountain_text, title=req.title)
    return extract_shot_list(parsed)
