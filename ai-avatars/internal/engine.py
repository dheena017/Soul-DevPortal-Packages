"""Core internal engine for ai-avatars: lip-sync model registry, viseme cueing, VRM tracks, and render planning."""

import re
from typing import Dict, List, Optional, Tuple
from .models import (
    AvatarEngineTarget,
    AvatarHealthStatus,
    AvatarModelRecommendation,
    AvatarModelRecommendationRequest,
    AvatarRenderPlan,
    AvatarRenderPlanRequest,
    EmotionTag,
    LipSyncModelSpec,
    VisemeCue,
    VrmExpressionTrack,
    VrmKeyframe,
    VrmTrackRequest,
)

_AVATAR_MODELS: Dict[str, LipSyncModelSpec] = {
    "musetalk": LipSyncModelSpec(
        id="musetalk",
        name="MuseTalk",
        target=AvatarEngineTarget.LOCAL,
        min_face_px=256,
        supports_full_head_pose=False,
        min_vram_gb=8.0,
        max_duration_sec=300.0,
    ),
    "latentsync": LipSyncModelSpec(
        id="latentsync",
        name="LatentSync",
        target=AvatarEngineTarget.LOCAL,
        min_face_px=256,
        supports_full_head_pose=False,
        min_vram_gb=12.0,
        max_duration_sec=180.0,
    ),
    "sadtalker": LipSyncModelSpec(
        id="sadtalker",
        name="SadTalker",
        target=AvatarEngineTarget.LOCAL,
        min_face_px=256,
        supports_full_head_pose=True,
        min_vram_gb=6.0,
        max_duration_sec=120.0,
    ),
    "wav2lip": LipSyncModelSpec(
        id="wav2lip",
        name="Wav2Lip",
        target=AvatarEngineTarget.LOCAL,
        min_face_px=96,
        supports_full_head_pose=False,
        min_vram_gb=4.0,
        max_duration_sec=600.0,
    ),
    "heygen-api": LipSyncModelSpec(
        id="heygen-api",
        name="HeyGen API",
        target=AvatarEngineTarget.CLOUD,
        min_face_px=512,
        supports_full_head_pose=True,
        min_vram_gb=0.0,
        max_duration_sec=1800.0,
    ),
    "synthesia": LipSyncModelSpec(
        id="synthesia",
        name="Synthesia",
        target=AvatarEngineTarget.CLOUD,
        min_face_px=512,
        supports_full_head_pose=True,
        min_vram_gb=0.0,
        max_duration_sec=1800.0,
    ),
}

# Two-character phoneme clusters checked before single-character fallback.
_DIGRAPH_VISEME_MAP: Dict[str, Tuple[str, float, float]] = {
    "th": ("TH", 0.25, 0.70),
    "sh": ("CH", 0.30, 0.65),
    "ch": ("CH", 0.30, 0.65),
    "ph": ("FV", 0.15, 0.60),
    "oo": ("OO", 0.50, 0.30),
    "ee": ("EE", 0.45, 0.85),
}

# Preston Blair inspired viseme mapping: char -> (viseme_label, mouth_open, jaw_width)
_CHAR_VISEME_MAP: Dict[str, Tuple[str, float, float]] = {
    "a": ("AA", 0.85, 0.70),
    "e": ("EE", 0.45, 0.85),
    "i": ("IH", 0.35, 0.80),
    "o": ("OH", 0.70, 0.40),
    "u": ("OO", 0.45, 0.30),
    "m": ("MBP", 0.0, 0.55),
    "b": ("MBP", 0.0, 0.55),
    "p": ("MBP", 0.0, 0.55),
    "f": ("FV", 0.15, 0.60),
    "v": ("FV", 0.15, 0.60),
    "l": ("L", 0.40, 0.60),
    "r": ("R", 0.35, 0.50),
    "s": ("SZ", 0.20, 0.75),
    "z": ("SZ", 0.20, 0.75),
}

# Map internal viseme labels to @pixiv/three-vrm VRMExpressionPresetName keys.
_VISEME_TO_VRM: Dict[str, str] = {
    "AA": "aa",
    "EE": "ee",
    "IH": "ih",
    "OH": "oh",
    "OO": "ou",
    "L": "aa",
    "R": "ou",
    "TH": "ih",
    "CH": "ih",
    "SZ": "ih",
    "FV": "ee",
}

_EMOTION_HEAD_AMPLITUDE: Dict[EmotionTag, float] = {
    EmotionTag.NEUTRAL: 0.35,
    EmotionTag.HAPPY: 0.65,
    EmotionTag.SERIOUS: 0.20,
    EmotionTag.EXCITED: 0.85,
    EmotionTag.EMPATHETIC: 0.45,
}

_EMOTION_VRM_PRESET: Dict[EmotionTag, Tuple[Optional[str], float]] = {
    EmotionTag.NEUTRAL: (None, 0.0),
    EmotionTag.HAPPY: ("happy", 0.6),
    EmotionTag.SERIOUS: ("angry", 0.2),
    EmotionTag.EXCITED: ("happy", 0.85),
    EmotionTag.EMPATHETIC: ("relaxed", 0.55),
}


def list_avatar_models(target: Optional[AvatarEngineTarget] = None) -> List[LipSyncModelSpec]:
    """Return registered lip-sync/avatar models."""
    models = list(_AVATAR_MODELS.values())
    if target is not None:
        models = [m for m in models if m.target == target]
    return models


def get_avatar_model(model_id: str) -> LipSyncModelSpec:
    """Get a specific avatar model spec by ID."""
    key = model_id.strip().lower()
    if key not in _AVATAR_MODELS:
        raise ValueError(f"Unknown avatar model '{model_id}'.")
    return _AVATAR_MODELS[key]


def recommend_avatar_model(req: AvatarModelRecommendationRequest) -> AvatarModelRecommendation:
    """Select the best-fit lip-sync model for the given hardware and video constraints."""
    min_dim = min(req.source_image_width, req.source_image_height)
    candidates = list_avatar_models(target=req.prefer_target)
    if not candidates:
        candidates = list_avatar_models()

    scored: List[Tuple[int, LipSyncModelSpec, List[str]]] = []
    for spec in candidates:
        score = 0
        reasons: List[str] = []

        if spec.min_vram_gb <= req.available_vram_gb:
            score += 40
            reasons.append(f"Fits {req.available_vram_gb:.1f} GB VRAM budget (needs {spec.min_vram_gb:.1f} GB).")
        else:
            score -= 50
            reasons.append(f"Exceeds VRAM budget (needs {spec.min_vram_gb:.1f} GB).")

        if min_dim >= spec.min_face_px:
            score += 25
        else:
            score -= 40
            reasons.append(f"Image min dimension {min_dim}px is below {spec.min_face_px}px.")

        if req.duration_sec <= spec.max_duration_sec:
            score += 20
        else:
            score -= 40
            reasons.append(f"Duration {req.duration_sec:.1f}s exceeds {spec.max_duration_sec:.0f}s max.")

        if req.requires_full_head_pose:
            if spec.supports_full_head_pose:
                score += 25
                reasons.append("Supports full 3D head pose.")
            else:
                score -= 20
                reasons.append("Lip-only model; limited head pose.")

        if req.prefer_target is None and spec.target == AvatarEngineTarget.LOCAL and spec.min_vram_gb <= req.available_vram_gb:
            score += 5

        scored.append((score, spec, reasons))

    scored.sort(key=lambda item: item[0], reverse=True)
    best_score, best_spec, best_reasons = scored[0]
    if best_score < 0:
        best_reasons.append("No model satisfied all constraints; returning closest match.")

    return AvatarModelRecommendation(
        recommended=best_spec,
        alternatives=[item[1] for item in scored[1:4]],
        reasons=best_reasons,
    )


def generate_viseme_cues(script_text: str, total_duration_ms: int) -> List[VisemeCue]:
    """Generate timed viseme cues from script text across total_duration_ms."""
    chunks = re.findall(r"[A-Za-z0-9']+|[,.!?;:]", script_text.lower())
    if not chunks:
        return [VisemeCue(viseme="REST", start_ms=0, end_ms=total_duration_ms, mouth_open=0.0, jaw_width=0.5)]

    tokens: List[Tuple[str, float, float]] = []
    for chunk in chunks:
        if chunk in {",", ";", ":"}:
            tokens.append(("REST", 0.0, 0.50))
            tokens.append(("REST", 0.0, 0.50))
            continue
        if chunk in {".", "!", "?"}:
            tokens.extend([("REST", 0.0, 0.50)] * 3)
            continue

        i = 0
        while i < len(chunk):
            digraph = chunk[i : i + 2]
            if digraph in _DIGRAPH_VISEME_MAP:
                tokens.append(_DIGRAPH_VISEME_MAP[digraph])
                i += 2
                continue
            ch = chunk[i]
            if ch in _CHAR_VISEME_MAP:
                tokens.append(_CHAR_VISEME_MAP[ch])
            i += 1
        tokens.append(("REST", 0.05, 0.50))

    if not tokens:
        return [VisemeCue(viseme="REST", start_ms=0, end_ms=total_duration_ms, mouth_open=0.0, jaw_width=0.5)]

    step_ms = max(20, total_duration_ms // len(tokens))
    cues: List[VisemeCue] = []
    cursor = 0
    for idx, (vis, open_amt, width_amt) in enumerate(tokens):
        end_ms = total_duration_ms if idx == len(tokens) - 1 else min(total_duration_ms, cursor + step_ms)
        if end_ms > cursor:
            cues.append(
                VisemeCue(
                    viseme=vis,
                    start_ms=cursor,
                    end_ms=end_ms,
                    mouth_open=open_amt,
                    jaw_width=width_amt,
                )
            )
        cursor = end_ms
        if cursor >= total_duration_ms:
            break
    return cues


def generate_vrm_expression_track(req: VrmTrackRequest) -> VrmExpressionTrack:
    """Convert script text and emotion into @pixiv/three-vrm expression keyframes."""
    cues = generate_viseme_cues(req.script_text, req.duration_ms)
    frame_ms = max(16, round(1000 / req.fps))
    blink_interval_ms = 3500
    emotion_key, emotion_weight = _EMOTION_VRM_PRESET[req.emotion]

    keyframes: List[VrmKeyframe] = []
    cue_idx = 0
    t = 0
    while t <= req.duration_ms:
        while cue_idx < len(cues) - 1 and t >= cues[cue_idx].end_ms:
            cue_idx += 1
        active_cue = cues[cue_idx] if cues else None

        expressions: Dict[str, float] = {"aa": 0.0, "ee": 0.0, "ih": 0.0, "oh": 0.0, "ou": 0.0, "blink": 0.0}
        if active_cue and active_cue.viseme in _VISEME_TO_VRM:
            vrm_key = _VISEME_TO_VRM[active_cue.viseme]
            expressions[vrm_key] = round(active_cue.mouth_open, 2)

        if t > 0 and (t % blink_interval_ms) < frame_ms * 2:
            expressions["blink"] = 1.0

        if emotion_key is not None:
            expressions[emotion_key] = emotion_weight

        keyframes.append(VrmKeyframe(time_ms=t, expressions=expressions))
        t += frame_ms

    return VrmExpressionTrack(
        fps=req.fps,
        duration_ms=req.duration_ms,
        emotion=req.emotion,
        keyframes=keyframes,
    )


def plan_avatar_render(req: AvatarRenderPlanRequest) -> AvatarRenderPlan:
    """Build a complete lip-sync & head-pose render plan for an avatar script."""
    spec = get_avatar_model(req.model_id)
    warnings: List[str] = []

    word_count = max(1, len(re.findall(r"\S+", req.script_text)))
    duration_ms = req.audio_duration_ms or int(round((word_count / req.voice_wpm) * 60_000))
    duration_ms = max(500, duration_ms)

    if duration_ms / 1000.0 > spec.max_duration_sec:
        warnings.append(
            f"Duration {duration_ms / 1000.0:.1f}s exceeds recommended max {spec.max_duration_sec}s for {spec.name}."
        )

    min_dim = min(req.source_image_width, req.source_image_height)
    if min_dim < spec.min_face_px:
        warnings.append(
            f"Source resolution ({req.source_image_width}x{req.source_image_height}) is below {spec.name} minimum {spec.min_face_px}px."
        )

    total_frames = max(1, round((duration_ms / 1000.0) * req.fps))
    viseme_cues = generate_viseme_cues(req.script_text, duration_ms)

    # Schedule natural eye blinks roughly every 3.5 seconds
    blink_interval_frames = max(15, round(3.5 * req.fps))
    blink_frames = list(range(blink_interval_frames, total_frames, blink_interval_frames))

    head_amp = _EMOTION_HEAD_AMPLITUDE[req.emotion]
    if not spec.supports_full_head_pose and head_amp > 0.5:
        warnings.append(f"{spec.name} focuses on lip region; high head-pose amplitude may be clamped.")

    return AvatarRenderPlan(
        valid=min_dim >= spec.min_face_px and (duration_ms / 1000.0) <= spec.max_duration_sec,
        model_id=spec.id,
        total_frames=total_frames,
        duration_ms=duration_ms,
        viseme_cues=viseme_cues,
        head_pose_amplitude=head_amp,
        blink_frames=blink_frames,
        estimated_vram_gb=spec.min_vram_gb,
        warnings=warnings,
    )


def get_health() -> AvatarHealthStatus:
    """Return service health metadata for ai-avatars."""
    return AvatarHealthStatus(registered_models=len(_AVATAR_MODELS))
