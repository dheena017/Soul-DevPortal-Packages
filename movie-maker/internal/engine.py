"""Core internal engine for movie-maker."""

from typing import Dict, List
from .models import (
    RenderPlan,
    Resolution,
    SceneOffset,
    Storyboard,
    StoryboardValidation,
)

RESOLUTION_PRESETS: Dict[str, Resolution] = {
    "1080p": Resolution(width=1920, height=1080),
    "4k": Resolution(width=3840, height=2160),
    "720p": Resolution(width=1280, height=720),
    "shorts_9_16": Resolution(width=1080, height=1920),
    "square_1_1": Resolution(width=1080, height=1080),
}


def validate_storyboard(board: Storyboard) -> StoryboardValidation:
    """Validate scene IDs, layer bounds, and transition overlaps in a storyboard."""
    errors: List[str] = []
    warnings: List[str] = []
    seen_ids: set[str] = set()

    for idx, scene in enumerate(board.scenes):
        if scene.id in seen_ids:
            errors.append(f"Duplicate scene id '{scene.id}'")
        seen_ids.add(scene.id)

        if not scene.layers:
            warnings.append(f"Scene '{scene.id}' has no layers (will render blank)")

        layer_ids: set[str] = set()
        for layer in scene.layers:
            if layer.id in layer_ids:
                errors.append(f"Duplicate layer id '{layer.id}' in scene '{scene.id}'")
            layer_ids.add(layer.id)
            if layer.start_sec >= scene.duration_sec:
                errors.append(
                    f"Layer '{layer.id}' in scene '{scene.id}' starts at {layer.start_sec}s >= scene duration {scene.duration_sec}s"
                )
            if layer.end_sec is not None and layer.end_sec > scene.duration_sec:
                warnings.append(
                    f"Layer '{layer.id}' in scene '{scene.id}' end_sec ({layer.end_sec}s) exceeds scene duration ({scene.duration_sec}s) and will be clamped"
                )

        if idx < len(board.scenes) - 1:
            next_scene = board.scenes[idx + 1]
            t_dur = scene.transition_out.duration_sec
            if scene.transition_out.kind != "cut" and t_dur <= 0:
                warnings.append(f"Scene '{scene.id}' has transition '{scene.transition_out.kind}' with 0s duration")
            if t_dur > min(scene.duration_sec, next_scene.duration_sec):
                errors.append(
                    f"Transition from '{scene.id}' to '{next_scene.id}' ({t_dur}s) exceeds shorter adjacent scene"
                )
        elif scene.transition_out.duration_sec > 0 and scene.transition_out.kind != "cut":
            warnings.append(f"Last scene '{scene.id}' has transition_out '{scene.transition_out.kind}' which will be ignored")

    return StoryboardValidation(
        valid=len(errors) == 0,
        errors=errors,
        warnings=warnings,
        scene_count=len(board.scenes),
    )


def compile_render_plan(board: Storyboard) -> RenderPlan:
    """Compute frame-accurate scene offsets and generate an FFmpeg filtergraph plan."""
    validation = validate_storyboard(board)
    if not validation.valid:
        raise ValueError("; ".join(validation.errors))

    offsets: List[SceneOffset] = []
    cursor_sec = 0.0
    filter_lines: List[str] = []

    for idx, scene in enumerate(board.scenes):
        start_sec = round(cursor_sec, 6)
        end_sec = round(start_sec + scene.duration_sec, 6)
        start_frame = int(round(start_sec * board.fps))
        end_frame = int(round(end_sec * board.fps))
        offsets.append(
            SceneOffset(
                scene_id=scene.id,
                start_sec=start_sec,
                end_sec=end_sec,
                start_frame=start_frame,
                end_frame=end_frame,
            )
        )

        # Overlap next scene when using crossfade or wipe
        overlap = 0.0
        if idx < len(board.scenes) - 1 and scene.transition_out.kind in ("crossfade", "wipe_left"):
            overlap = scene.transition_out.duration_sec
        cursor_sec = end_sec - overlap

    total_duration_sec = round(offsets[-1].end_sec, 6)
    total_frames = int(round(total_duration_sec * board.fps))

    # Build a deterministic FFmpeg xfade/concat filter script
    if len(offsets) == 1:
        filter_lines.append(f"[0:v]scale={board.resolution.width}:{board.resolution.height},fps={board.fps}[vout]")
    else:
        for i in range(len(offsets)):
            filter_lines.append(
                f"[{i}:v]scale={board.resolution.width}:{board.resolution.height},fps={board.fps},setpts=PTS-STARTPTS[v{i}];"
            )
        prev_label = "v0"
        for i in range(len(offsets) - 1):
            trans = board.scenes[i].transition_out
            out_label = "vout" if i == len(offsets) - 2 else f"vx{i}"
            if trans.kind == "crossfade" and trans.duration_sec > 0:
                offset_val = round(offsets[i + 1].start_sec, 3)
                filter_lines.append(
                    f"[{prev_label}][v{i+1}]xfade=transition=fade:duration={trans.duration_sec}:offset={offset_val}[{out_label}];"
                )
            elif trans.kind == "wipe_left" and trans.duration_sec > 0:
                offset_val = round(offsets[i + 1].start_sec, 3)
                filter_lines.append(
                    f"[{prev_label}][v{i+1}]xfade=transition=wipeleft:duration={trans.duration_sec}:offset={offset_val}[{out_label}];"
                )
            else:
                filter_lines.append(
                    f"[{prev_label}][v{i+1}]concat=n=2:v=1:a=0[{out_label}];"
                )
            prev_label = out_label

    return RenderPlan(
        title=board.title,
        fps=board.fps,
        resolution=board.resolution,
        total_duration_sec=total_duration_sec,
        total_frames=total_frames,
        scene_offsets=offsets,
        ffmpeg_filter_script="\n".join(filter_lines),
        warnings=validation.warnings,
    )
