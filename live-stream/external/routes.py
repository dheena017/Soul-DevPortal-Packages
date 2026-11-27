"""FastAPI public router for @workspace/live-stream."""

from fastapi import APIRouter

from internal.engine import build_abr_hls_ladder, mint_livekit_grant_claims
from internal.models import (
    HLSLadderPlan,
    HLSLadderRequest,
    LiveKitGrantClaims,
    RoomGrantRequest,
)

router = APIRouter(prefix="/api/live-stream", tags=["live-stream"])


@router.post("/room/grant", response_model=LiveKitGrantClaims)
async def create_room_grant(req: RoomGrantRequest) -> LiveKitGrantClaims:
    """Mint LiveKit WebRTC room join/publish claims for a participant."""
    return mint_livekit_grant_claims(req)


@router.post("/hls/ladder", response_model=HLSLadderPlan)
async def create_hls_ladder(req: HLSLadderRequest) -> HLSLadderPlan:
    """Build an ABR HLS transcode ladder and master.m3u8 preview."""
    return build_abr_hls_ladder(req)
