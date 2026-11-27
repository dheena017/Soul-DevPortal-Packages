"""Core LiveKit room grant builder and ABR HLS ladder planner for live-stream."""

import time
from typing import List

from .models import (
    ABRVariant,
    HLSLadderPlan,
    HLSLadderRequest,
    LiveKitGrantClaims,
    RoomGrantRequest,
    RoomRole,
)


def mint_livekit_grant_claims(req: RoomGrantRequest, now_ts: int | None = None) -> LiveKitGrantClaims:
    """Build LiveKit JWT video grant claims for host, cohost, or viewer roles."""
    ts = int(now_ts if now_ts is not None else time.time())
    can_publish = req.role in (RoomRole.HOST, RoomRole.COHOST)
    return LiveKitGrantClaims(
        sub=req.participant_identity,
        exp=ts + req.ttl_seconds,
        video={
            "room": req.room_name,
            "roomJoin": True,
            "roomAdmin": req.role == RoomRole.HOST,
            "canPublish": can_publish,
            "canSubscribe": True,
            "canPublishData": can_publish,
        },
    )


def build_abr_hls_ladder(req: HLSLadderRequest) -> HLSLadderPlan:
    """Generate multi-variant ABR HLS FFmpeg command and master playlist preview."""
    variants: List[ABRVariant] = []
    if req.include_1080p:
        variants.append(ABRVariant(name="1080p", width=1920, height=1080, video_bitrate_kbps=4500, audio_bitrate_kbps=192))
    if req.include_720p:
        variants.append(ABRVariant(name="720p", width=1280, height=720, video_bitrate_kbps=2500, audio_bitrate_kbps=128))
    if req.include_480p:
        variants.append(ABRVariant(name="480p", width=854, height=480, video_bitrate_kbps=1100, audio_bitrate_kbps=96))
    if not variants:
        variants.append(ABRVariant(name="720p", width=1280, height=720, video_bitrate_kbps=2500, audio_bitrate_kbps=128))

    playlist_lines = ["#EXTM3U", "#EXT-X-VERSION:3"]
    ffmpeg_cmd = ["ffmpeg", "-y", "-i", req.input_source]
    var_stream_map: List[str] = []

    for idx, v in enumerate(variants):
        bw = (v.video_bitrate_kbps + v.audio_bitrate_kbps) * 1000
        playlist_lines.append(f"#EXT-X-STREAM-INF:BANDWIDTH={bw},RESOLUTION={v.width}x{v.height}")
        playlist_lines.append(f"v{idx}/prog_index.m3u8")
        ffmpeg_cmd.extend([
            "-map", "0:v:0", "-map", "0:a:0",
            f"-c:v:{idx}", "libx264", f"-b:v:{idx}", f"{v.video_bitrate_kbps}k",
            f"-s:v:{idx}", f"{v.width}x{v.height}",
            f"-c:a:{idx}", "aac", f"-b:a:{idx}", f"{v.audio_bitrate_kbps}k",
        ])
        var_stream_map.append(f"v:{idx},a:{idx}")

    ffmpeg_cmd.extend([
        "-f", "hls",
        "-hls_time", str(req.segment_duration_sec),
        "-hls_playlist_type", "event",
        "-master_pl_name", "master.m3u8",
        "-var_stream_map", " ".join(var_stream_map),
        f"{req.output_dir}/v%v/prog_index.m3u8",
    ])

    return HLSLadderPlan(
        variants=variants,
        master_playlist_preview="\n".join(playlist_lines) + "\n",
        ffmpeg_cmd=ffmpeg_cmd,
    )
