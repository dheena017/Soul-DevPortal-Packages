"""Core internal engine for video-editor."""

import re
import shlex
from typing import Dict, List, Tuple
from .models import (
    ClipItem,
    EDLValidationResult,
    FFmpegCommandSpec,
    TimelineEDL,
)

_TC_HMS_MS = re.compile(r"^(\d{1,3}):([0-5]\d):([0-5]\d)(?:\.(\d{1,6}))?$")
_TC_HMS_FF = re.compile(r"^(\d{1,3}):([0-5]\d):([0-5]\d):(\d{1,3})$")


def parse_timecode(tc: str, fps: float = 30.0) -> float:
    """Parse HH:MM:SS.mmm, HH:MM:SS:FF, or numeric seconds into float seconds."""
    raw = tc.strip()
    if fps <= 0:
        raise ValueError("fps must be > 0")

    m_ff = _TC_HMS_FF.match(raw)
    if m_ff:
        h, m, s, frames = (int(g) for g in m_ff.groups())
        if frames >= fps:
            raise ValueError(f"Frame component {frames} >= fps {fps}")
        return round(h * 3600 + m * 60 + s + (frames / fps), 6)

    m_ms = _TC_HMS_MS.match(raw)
    if m_ms:
        h, m, s = int(m_ms.group(1)), int(m_ms.group(2)), int(m_ms.group(3))
        frac = float(f"0.{m_ms.group(4)}") if m_ms.group(4) else 0.0
        return round(h * 3600 + m * 60 + s + frac, 6)

    try:
        val = float(raw)
    except ValueError as exc:
        raise ValueError(f"Invalid timecode format: '{tc}'") from exc
    if val < 0:
        raise ValueError("Timecode cannot be negative")
    return round(val, 6)


def format_timecode(seconds: float) -> str:
    """Format non-negative seconds as HH:MM:SS.mmm."""
    if seconds < 0:
        raise ValueError("Seconds cannot be negative")
    total_ms = int(round(seconds * 1000))
    ms = total_ms % 1000
    total_s = total_ms // 1000
    s = total_s % 60
    total_m = total_s // 60
    m = total_m % 60
    h = total_m // 60
    return f"{h:02d}:{m:02d}:{s:02d}.{ms:03d}"


def validate_edl(edl: TimelineEDL) -> EDLValidationResult:
    """Validate track references, clip IDs, and detect same-track overlaps."""
    errors: List[str] = []
    warnings: List[str] = []
    track_map = {t.id: t for t in edl.tracks}
    if len(track_map) != len(edl.tracks):
        errors.append("Duplicate track IDs in EDL")

    seen_clips: set[str] = set()
    by_track: Dict[str, List[Tuple[float, float, str]]] = {}
    max_end = 0.0

    for clip in edl.clips:
        if clip.id in seen_clips:
            errors.append(f"Duplicate clip id '{clip.id}'")
        seen_clips.add(clip.id)

        if clip.track_id not in track_map:
            errors.append(f"Clip '{clip.id}' references unknown track '{clip.track_id}'")
            continue

        start = clip.timeline_start_sec
        end = round(start + clip.timeline_duration_sec, 6)
        max_end = max(max_end, end)
        by_track.setdefault(clip.track_id, []).append((start, end, clip.id))

    for track_id, intervals in by_track.items():
        intervals.sort(key=lambda item: item[0])
        for i in range(len(intervals) - 1):
            _, cur_end, cur_id = intervals[i]
            next_start, _, next_id = intervals[i + 1]
            if next_start < cur_end - 1e-6:
                errors.append(
                    f"Overlap on track '{track_id}' between '{cur_id}' (ends {cur_end}s) and '{next_id}' (starts {next_start}s)"
                )
            elif next_start > cur_end + 1e-3:
                warnings.append(
                    f"Gap of {round(next_start - cur_end, 3)}s on track '{track_id}' between '{cur_id}' and '{next_id}'"
                )

    return EDLValidationResult(
        valid=len(errors) == 0,
        errors=errors,
        warnings=warnings,
        total_duration_sec=round(max_end, 6),
    )


def build_ffmpeg_trim_concat(edl: TimelineEDL, output_path: str = "output.mp4") -> FFmpegCommandSpec:
    """Build an FFmpeg filter_complex trim + concat command from a validated EDL."""
    val = validate_edl(edl)
    if not val.valid:
        raise ValueError("; ".join(val.errors))
    if not edl.clips:
        raise ValueError("Cannot build FFmpeg command for an empty clip list")

    track_kind = {t.id: t.kind for t in edl.tracks}
    video_clips: List[ClipItem] = sorted(
        [c for c in edl.clips if track_kind[c.track_id] == "video"],
        key=lambda c: c.timeline_start_sec,
    )
    audio_clips: List[ClipItem] = sorted(
        [c for c in edl.clips if track_kind[c.track_id] == "audio"],
        key=lambda c: c.timeline_start_sec,
    )
    if not video_clips:
        raise ValueError("EDL must contain at least one video clip")

    inputs: List[str] = []
    source_to_idx: Dict[str, int] = {}
    for clip in video_clips + audio_clips:
        if clip.source not in source_to_idx:
            source_to_idx[clip.source] = len(inputs)
            inputs.append(clip.source)

    filters: List[str] = []
    v_labels: List[str] = []
    for i, clip in enumerate(video_clips):
        in_idx = source_to_idx[clip.source]
        pts_expr = f"(PTS-STARTPTS)/{clip.speed}" if clip.speed != 1.0 else "PTS-STARTPTS"
        filters.append(
            f"[{in_idx}:v]trim=start={clip.in_sec}:end={clip.out_sec},setpts={pts_expr}[v{i}]"
        )
        v_labels.append(f"[v{i}]")

    filters.append(f"{''.join(v_labels)}concat=n={len(v_labels)}:v=1:a=0[vout]")

    a_labels: List[str] = []
    for i, clip in enumerate(audio_clips):
        in_idx = source_to_idx[clip.source]
        vol_filter = f",volume={clip.volume}" if clip.volume != 1.0 else ""
        filters.append(
            f"[{in_idx}:a]atrim=start={clip.in_sec}:end={clip.out_sec},asetpts=PTS-STARTPTS{vol_filter}[a{i}]"
        )
        a_labels.append(f"[a{i}]")

    if a_labels:
        filters.append(f"{''.join(a_labels)}concat=n={len(a_labels)}:v=0:a=1[aout]")

    filter_complex = "; ".join(filters)
    args: List[str] = ["ffmpeg", "-y"]
    for src in inputs:
        args.extend(["-i", src])
    args.extend(["-filter_complex", filter_complex, "-map", "[vout]"])
    if a_labels:
        args.extend(["-map", "[aout]"])
    args.append(output_path)

    return FFmpegCommandSpec(
        inputs=inputs,
        filter_complex=filter_complex,
        args=args,
        command_str=" ".join(shlex.quote(a) for a in args),
    )
