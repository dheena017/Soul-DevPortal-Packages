"""Isolated internal unit tests for live-stream."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import build_abr_hls_ladder, mint_livekit_grant_claims
from internal.models import HLSLadderRequest, RoomGrantRequest, RoomRole


def test_livekit_grant_and_hls() -> None:
    host = mint_livekit_grant_claims(
        RoomGrantRequest(room_name="stage-1", participant_identity="alice", role=RoomRole.HOST),
        now_ts=1000,
    )
    assert host.exp == 4600
    assert host.video["canPublish"] is True
    assert host.video["roomAdmin"] is True

    viewer = mint_livekit_grant_claims(
        RoomGrantRequest(room_name="stage-1", participant_identity="bob", role=RoomRole.VIEWER),
        now_ts=1000,
    )
    assert viewer.video["canPublish"] is False

    ladder = build_abr_hls_ladder(HLSLadderRequest(include_1080p=True, include_720p=True, include_480p=False))
    assert len(ladder.variants) == 2
    assert "#EXT-X-STREAM-INF:BANDWIDTH=4692000,RESOLUTION=1920x1080" in ladder.master_playlist_preview
    assert "-var_stream_map" in ladder.ffmpeg_cmd


if __name__ == "__main__":
    test_livekit_grant_and_hls()
    print("OK internal: live-stream")
