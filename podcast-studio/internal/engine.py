"""Core LUFS two-pass FFmpeg loudnorm builder and chapter exporter for podcast-studio."""

import json
from typing import Dict, List

from .models import (
    ChapterExportResult,
    ChapterFormat,
    ChapterMarker,
    LoudnessPreset,
    LoudnormTwoPassPlan,
    MasteringRequest,
)

PRESET_TARGETS: Dict[LoudnessPreset, Dict[str, float]] = {
    LoudnessPreset.PODCAST_STANDARD: {"lufs": -16.0, "tp": -1.0, "lra": 11.0},
    LoudnessPreset.STREAMING_LOUD: {"lufs": -14.0, "tp": -1.0, "lra": 9.0},
    LoudnessPreset.BROADCAST_EBU_R128: {"lufs": -23.0, "tp": -1.0, "lra": 7.0},
}


def list_loudness_presets() -> Dict[str, Dict[str, float]]:
    return {k.value: v for k, v in PRESET_TARGETS.items()}


def build_loudnorm_two_pass(req: MasteringRequest) -> LoudnormTwoPassPlan:
    """Build FFmpeg two-pass loudnorm commands for podcast LUFS & true-peak mastering."""
    preset_vals = PRESET_TARGETS[req.preset]
    lufs = req.target_lufs if req.target_lufs is not None else preset_vals["lufs"]
    tp = req.target_tp_db
    lra = req.target_lra

    pass1_filter = f"loudnorm=I={lufs:.1f}:TP={tp:.1f}:LRA={lra:.1f}:print_format=json"
    pass1_cmd = [
        "ffmpeg",
        "-hide_banner",
        "-i",
        req.input_path,
        "-af",
        pass1_filter,
        "-f",
        "null",
        "-",
    ]

    if req.measured is not None:
        m = req.measured
        pass2_filter = (
            f"loudnorm=I={lufs:.1f}:TP={tp:.1f}:LRA={lra:.1f}:"
            f"measured_I={m.input_i:.2f}:measured_TP={m.input_tp:.2f}:"
            f"measured_LRA={m.input_lra:.2f}:measured_thresh={m.input_thresh:.2f}:"
            f"offset={m.target_offset:.2f}:linear=true:print_format=summary"
        )
        linear_mode = True
    else:
        pass2_filter = f"loudnorm=I={lufs:.1f}:TP={tp:.1f}:LRA={lra:.1f}:linear=false"
        linear_mode = False

    pass2_cmd = [
        "ffmpeg",
        "-y",
        "-i",
        req.input_path,
        "-af",
        pass2_filter,
        "-ar",
        str(req.sample_rate_hz),
        req.output_path,
    ]

    return LoudnormTwoPassPlan(
        target_lufs=lufs,
        target_tp_db=tp,
        target_lra=lra,
        pass1_filter=pass1_filter,
        pass1_cmd=pass1_cmd,
        pass2_filter=pass2_filter,
        pass2_cmd=pass2_cmd,
        linear_mode=linear_mode,
    )


def _fmt_vtt_ts(sec: float) -> str:
    hrs = int(sec // 3600)
    mins = int((sec % 3600) // 60)
    rem = sec % 60
    return f"{hrs:02d}:{mins:02d}:{rem:06.3f}"


def export_chapters(chapters: List[ChapterMarker], fmt: ChapterFormat) -> ChapterExportResult:
    """Export ordered chapter markers to Podlove JSON, FFMETADATA1, or WebVTT."""
    ordered = sorted(chapters, key=lambda c: c.start_sec)

    if fmt == ChapterFormat.PODLOVE_JSON:
        payload = [
            {
                "start": _fmt_vtt_ts(ch.start_sec),
                "title": ch.title,
                **({"href": ch.url} if ch.url else {}),
            }
            for ch in ordered
        ]
        content = json.dumps({"version": "1.2", "chapters": payload}, indent=2)
    elif fmt == ChapterFormat.FFMETADATA:
        lines = [";FFMETADATA1"]
        for i, ch in enumerate(ordered):
            start_ms = int(round(ch.start_sec * 1000))
            if ch.end_sec is not None:
                end_ms = int(round(ch.end_sec * 1000))
            elif i + 1 < len(ordered):
                end_ms = int(round(ordered[i + 1].start_sec * 1000))
            else:
                end_ms = start_ms + 1000
            lines.extend([
                "[CHAPTER]",
                "TIMEBASE=1/1000",
                f"START={start_ms}",
                f"END={end_ms}",
                f"title={ch.title}",
            ])
        content = "\n".join(lines) + "\n"
    else:
        lines = ["WEBVTT", ""]
        for i, ch in enumerate(ordered):
            end_sec = ch.end_sec if ch.end_sec is not None else (ordered[i + 1].start_sec if i + 1 < len(ordered) else ch.start_sec + 1.0)
            lines.append(f"{_fmt_vtt_ts(ch.start_sec)} --> {_fmt_vtt_ts(end_sec)}")
            lines.append(ch.title)
            lines.append("")
        content = "\n".join(lines)

    return ChapterExportResult(format=fmt, chapter_count=len(ordered), content=content)
