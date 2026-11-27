"""Core internal engine for ai-rigging: UniRig/MediaPipe specs, humanoid topology,
3D bone/symmetry validator, cross-format retargeting, pose normalization, VRM/Rive presets,
and Blender Python (bpy) armature script generation.
"""

import math
from typing import Dict, List, Optional, Tuple
from .models import (
    BlenderRigScriptRequest,
    BlenderRigScriptResult,
    BoneSegment,
    Joint3D,
    PoseType,
    RetargetRequest,
    RetargetResult,
    RiggingModelSpec,
    RigPreset,
    SkeletonFormat,
    SkeletonNormalizeRequest,
    SkeletonNormalizeResult,
    SkeletonValidationRequest,
    SkeletonValidationResult,
)

_RIGGING_MODELS: Dict[str, RiggingModelSpec] = {
    "unirig": RiggingModelSpec(
        id="unirig",
        name="UniRig",
        joint_count=22,
        supports_3d_mesh_skinning=True,
        min_vram_gb=8.0,
        supported_formats=["vrm", "glb", "fbx", "canonical"],
        supports_facial_blendshapes=False,
        supports_hand_tracking=True,
        description="Unified neural auto-rigging and LBS skinning weight prediction for 3D character meshes.",
    ),
    "mediapipe": RiggingModelSpec(
        id="mediapipe",
        name="MediaPipe",
        joint_count=33,
        supports_3d_mesh_skinning=False,
        min_vram_gb=0.0,
        supported_formats=["mediapipe", "canonical", "rive"],
        supports_facial_blendshapes=True,
        supports_hand_tracking=True,
        description="Real-time CPU/WebGPU 33-landmark pose, face mesh, and hand tracking for live puppeteering.",
    ),
}

# Standard humanoid parent map (child -> expected parent)
HUMANOID_TOPOLOGY: Dict[str, Optional[str]] = {
    "hips": None,
    "spine": "hips",
    "chest": "spine",
    "neck": "chest",
    "head": "neck",
    "left_shoulder": "chest",
    "left_elbow": "left_shoulder",
    "left_wrist": "left_elbow",
    "right_shoulder": "chest",
    "right_elbow": "right_shoulder",
    "right_wrist": "right_elbow",
    "left_hip": "hips",
    "left_knee": "left_hip",
    "left_ankle": "left_knee",
    "right_hip": "hips",
    "right_knee": "right_hip",
    "right_ankle": "right_knee",
}

_SYMMETRY_PAIRS: List[Tuple[str, str]] = [
    ("left_shoulder->left_elbow", "right_shoulder->right_elbow"),
    ("left_elbow->left_wrist", "right_elbow->right_wrist"),
    ("left_hip->left_knee", "right_hip->right_knee"),
    ("left_knee->left_ankle", "right_knee->right_ankle"),
]

# Bidirectional joint-name mappings relative to the 17-joint canonical topology
_TO_CANONICAL: Dict[SkeletonFormat, Dict[str, str]] = {
    "canonical": {k: k for k in HUMANOID_TOPOLOGY},
    "vrm": {
        "hips": "hips",
        "spine": "spine",
        "chest": "chest",
        "neck": "neck",
        "head": "head",
        "leftUpperArm": "left_shoulder",
        "leftLowerArm": "left_elbow",
        "leftHand": "left_wrist",
        "rightUpperArm": "right_shoulder",
        "rightLowerArm": "right_elbow",
        "rightHand": "right_wrist",
        "leftUpperLeg": "left_hip",
        "leftLowerLeg": "left_knee",
        "leftFoot": "left_ankle",
        "rightUpperLeg": "right_hip",
        "rightLowerLeg": "right_knee",
        "rightFoot": "right_ankle",
    },
    "mixamo": {
        "mixamorig:Hips": "hips",
        "mixamorig:Spine": "spine",
        "mixamorig:Spine2": "chest",
        "mixamorig:Neck": "neck",
        "mixamorig:Head": "head",
        "mixamorig:LeftArm": "left_shoulder",
        "mixamorig:LeftForeArm": "left_elbow",
        "mixamorig:LeftHand": "left_wrist",
        "mixamorig:RightArm": "right_shoulder",
        "mixamorig:RightForeArm": "right_elbow",
        "mixamorig:RightHand": "right_wrist",
        "mixamorig:LeftUpLeg": "left_hip",
        "mixamorig:LeftLeg": "left_knee",
        "mixamorig:LeftFoot": "left_ankle",
        "mixamorig:RightUpLeg": "right_hip",
        "mixamorig:RightLeg": "right_knee",
        "mixamorig:RightFoot": "right_ankle",
    },
    "mediapipe": {
        "nose": "head",
        "left_shoulder": "left_shoulder",
        "left_elbow": "left_elbow",
        "left_wrist": "left_wrist",
        "right_shoulder": "right_shoulder",
        "right_elbow": "right_elbow",
        "right_wrist": "right_wrist",
        "left_hip": "left_hip",
        "left_knee": "left_knee",
        "left_ankle": "left_ankle",
        "right_hip": "right_hip",
        "right_knee": "right_knee",
        "right_ankle": "right_ankle",
    },
}

_FROM_CANONICAL: Dict[SkeletonFormat, Dict[str, str]] = {
    fmt: {canon: ext for ext, canon in mapping.items()}
    for fmt, mapping in _TO_CANONICAL.items()
}

_RIG_PRESETS: List[RigPreset] = [
    RigPreset(
        id="vrm1-expressions",
        runtime="vrm",
        name="VRM 1.0 Standard Expressions",
        description="Core VRM 1.0 facial blendshape & lip-sync expression channels for @pixiv/three-vrm.",
        items=["happy", "angry", "sad", "relaxed", "surprised", "aa", "ih", "ou", "ee", "oh", "blink", "blinkLeft", "blinkRight", "lookUp", "lookDown", "lookLeft", "lookRight"],
    ),
    RigPreset(
        id="rive-2d-ik",
        runtime="rive",
        name="Rive 2D Character IK & State Machine",
        description="Standard 2D bone constraints and state machine inputs for @rive-app/react-canvas.",
        items=["root_ctrl", "hips_target", "head_look_at", "arm_ik_left", "arm_ik_right", "leg_ik_left", "leg_ik_right", "is_talking", "emotion_state"],
    ),
]


def list_rigging_models() -> List[RiggingModelSpec]:
    """Return registered auto-rigging and pose estimation models."""
    return list(_RIGGING_MODELS.values())


def get_humanoid_topology() -> Dict[str, Optional[str]]:
    """Return the canonical 17-joint humanoid bone parent map."""
    return dict(HUMANOID_TOPOLOGY)


def get_skeleton_mappings() -> Dict[str, Dict[str, str]]:
    """Return supported external-to-canonical joint name mapping tables."""
    return {fmt: dict(mapping) for fmt, mapping in _TO_CANONICAL.items()}


def list_rig_presets() -> List[RigPreset]:
    """Return built-in VRM 1.0 expression and Rive 2D IK rig presets."""
    return list(_RIG_PRESETS)


def _compute_bone(parent: Joint3D, child: Joint3D) -> BoneSegment:
    dx = child.x - parent.x
    dy = child.y - parent.y
    dz = child.z - parent.z
    length = math.sqrt(dx * dx + dy * dy + dz * dz)
    if length > 1e-9:
        direction = [round(dx / length, 4), round(dy / length, 4), round(dz / length, 4)]
    else:
        direction = [0.0, 0.0, 0.0]
    return BoneSegment(
        name=f"{parent.name}->{child.name}",
        parent_joint=parent.name,
        child_joint=child.name,
        length=round(length, 4),
        rest_direction=direction,
    )


def validate_skeleton(req: SkeletonValidationRequest) -> SkeletonValidationResult:
    """Validate 3D skeleton hierarchy, bone lengths, confidence, and bilateral symmetry."""
    joint_map: Dict[str, Joint3D] = {j.name: j for j in req.joints}
    warnings: List[str] = []

    missing_required = [name for name in HUMANOID_TOPOLOGY if name not in joint_map]
    hierarchy_ok = True
    bones: List[BoneSegment] = []
    bone_lengths: Dict[str, float] = {}

    for j in req.joints:
        if j.confidence < req.min_confidence:
            warnings.append(f"Joint '{j.name}' confidence {j.confidence:.2f} below threshold {req.min_confidence:.2f}.")
        parent_name = j.parent if j.parent is not None else HUMANOID_TOPOLOGY.get(j.name)
        if parent_name is not None:
            if parent_name == j.name:
                hierarchy_ok = False
                warnings.append(f"Joint '{j.name}' cannot be its own parent.")
                continue
            if parent_name not in joint_map:
                hierarchy_ok = False
                warnings.append(f"Joint '{j.name}' references missing parent '{parent_name}'.")
            else:
                bone = _compute_bone(joint_map[parent_name], j)
                bones.append(bone)
                bone_lengths[bone.name] = bone.length
                if bone.length <= 1e-5:
                    warnings.append(f"Zero-length bone detected: {bone.name}.")

    # Bilateral symmetry check across L/R limb pairs
    pair_scores: List[float] = []
    for left_b, right_b in _SYMMETRY_PAIRS:
        if left_b in bone_lengths and right_b in bone_lengths:
            l_len = bone_lengths[left_b]
            r_len = bone_lengths[right_b]
            denom = max(l_len, r_len, 1e-6)
            diff_ratio = abs(l_len - r_len) / denom
            pair_scores.append(max(0.0, 1.0 - diff_ratio))
            if diff_ratio > req.symmetry_tolerance:
                warnings.append(
                    f"Asymmetric limb pair {left_b} ({l_len:.3f}) vs {right_b} ({r_len:.3f})."
                )

    symmetry_score = round(sum(pair_scores) / len(pair_scores), 4) if pair_scores else 1.0
    valid = len(missing_required) == 0 and hierarchy_ok and all("Zero-length" not in w for w in warnings)

    return SkeletonValidationResult(
        valid=valid,
        joint_count=len(req.joints),
        bone_count=len(bones),
        bones=bones,
        missing_required_joints=missing_required,
        symmetry_score=symmetry_score,
        humanoid_hierarchy_ok=hierarchy_ok,
        warnings=warnings,
    )


def retarget_skeleton(req: RetargetRequest) -> RetargetResult:
    """Retarget joint names and parent hierarchy between canonical, MediaPipe, VRM, and Mixamo formats."""
    to_canon = _TO_CANONICAL[req.source_format]
    from_canon = _FROM_CANONICAL[req.target_format]

    canonical_joints: Dict[str, Joint3D] = {}
    unmapped: List[str] = []

    for j in req.joints:
        canon_name = to_canon.get(j.name)
        if canon_name is None:
            unmapped.append(j.name)
            continue
        canonical_joints[canon_name] = Joint3D(
            name=canon_name,
            x=j.x,
            y=j.y,
            z=j.z,
            parent=HUMANOID_TOPOLOGY.get(canon_name),
            confidence=j.confidence,
        )

    # Synthesize missing torso anchors (hips/spine/chest/neck) when coming from MediaPipe landmarks
    if "hips" not in canonical_joints and "left_hip" in canonical_joints and "right_hip" in canonical_joints:
        lh, rh = canonical_joints["left_hip"], canonical_joints["right_hip"]
        canonical_joints["hips"] = Joint3D(
            name="hips",
            x=round((lh.x + rh.x) / 2.0, 4),
            y=round((lh.y + rh.y) / 2.0, 4),
            z=round((lh.z + rh.z) / 2.0, 4),
            parent=None,
            confidence=round(min(lh.confidence, rh.confidence), 4),
        )
    if "chest" not in canonical_joints and "left_shoulder" in canonical_joints and "right_shoulder" in canonical_joints:
        ls, rs = canonical_joints["left_shoulder"], canonical_joints["right_shoulder"]
        canonical_joints["chest"] = Joint3D(
            name="chest",
            x=round((ls.x + rs.x) / 2.0, 4),
            y=round((ls.y + rs.y) / 2.0, 4),
            z=round((ls.z + rs.z) / 2.0, 4),
            parent="spine",
            confidence=round(min(ls.confidence, rs.confidence), 4),
        )
    if "spine" not in canonical_joints and "hips" in canonical_joints and "chest" in canonical_joints:
        h, c = canonical_joints["hips"], canonical_joints["chest"]
        canonical_joints["spine"] = Joint3D(
            name="spine",
            x=round((h.x + c.x) / 2.0, 4),
            y=round((h.y + c.y) / 2.0, 4),
            z=round((h.z + c.z) / 2.0, 4),
            parent="hips",
            confidence=round(min(h.confidence, c.confidence), 4),
        )
    if "neck" not in canonical_joints and "chest" in canonical_joints and "head" in canonical_joints:
        c, hd = canonical_joints["chest"], canonical_joints["head"]
        canonical_joints["neck"] = Joint3D(
            name="neck",
            x=round((c.x + hd.x) / 2.0, 4),
            y=round((c.y + hd.y) / 2.0, 4),
            z=round((c.z + hd.z) / 2.0, 4),
            parent="chest",
            confidence=round(min(c.confidence, hd.confidence), 4),
        )

    retargeted: List[Joint3D] = []
    for canon_name, j in canonical_joints.items():
        target_name = from_canon.get(canon_name, canon_name)
        canon_parent = HUMANOID_TOPOLOGY.get(canon_name)
        target_parent = from_canon.get(canon_parent, canon_parent) if canon_parent else None
        retargeted.append(
            Joint3D(
                name=target_name,
                x=j.x,
                y=j.y,
                z=j.z,
                parent=target_parent,
                confidence=j.confidence,
            )
        )

    return RetargetResult(
        source_format=req.source_format,
        target_format=req.target_format,
        mapped_count=len(retargeted),
        unmapped_joints=unmapped,
        joints=retargeted,
    )


def _detect_pose(joint_map: Dict[str, Joint3D]) -> PoseType:
    """Classify rest pose as t_pose, a_pose, or custom from shoulder-to-wrist vectors."""
    l_sh = joint_map.get("left_shoulder")
    l_wr = joint_map.get("left_wrist")
    r_sh = joint_map.get("right_shoulder")
    r_wr = joint_map.get("right_wrist")
    if not (l_sh and l_wr and r_sh and r_wr):
        return "custom"

    def _arm_angle_deg(sh: Joint3D, wr: Joint3D) -> float:
        dx = abs(wr.x - sh.x)
        dy = wr.y - sh.y
        return math.degrees(math.atan2(dy, max(dx, 1e-6)))

    avg_deg = (_arm_angle_deg(l_sh, l_wr) + _arm_angle_deg(r_sh, r_wr)) / 2.0
    if -15.0 <= avg_deg <= 15.0:
        return "t_pose"
    if -55.0 <= avg_deg < -15.0:
        return "a_pose"
    return "custom"


def normalize_skeleton(req: SkeletonNormalizeRequest) -> SkeletonNormalizeResult:
    """Center X/Z on hips, ground lowest Y to 0, and uniformly scale skeleton to target_height_m."""
    ys = [j.y for j in req.joints]
    min_y = min(ys)
    max_y = max(ys)
    original_height = max(max_y - min_y, 1e-4)
    scale = req.target_height_m / original_height

    joint_map = {j.name: j for j in req.joints}
    hips = joint_map.get("hips")
    offset_x = hips.x if (req.center_hips_xz and hips) else 0.0
    offset_z = hips.z if (req.center_hips_xz and hips) else 0.0
    offset_y = min_y if req.ground_lowest_y else 0.0

    normalized: List[Joint3D] = []
    for j in req.joints:
        normalized.append(
            Joint3D(
                name=j.name,
                x=round((j.x - offset_x) * scale, 4),
                y=round((j.y - offset_y) * scale, 4),
                z=round((j.z - offset_z) * scale, 4),
                parent=j.parent,
                confidence=j.confidence,
            )
        )

    norm_map = {j.name: j for j in normalized}
    norm_ys = [j.y for j in normalized]
    return SkeletonNormalizeResult(
        scale_factor=round(scale, 4),
        original_height_m=round(original_height, 4),
        normalized_height_m=round(max(norm_ys) - min(norm_ys), 4),
        detected_pose=_detect_pose(norm_map),
        joints=normalized,
    )


def generate_blender_rig_script(req: BlenderRigScriptRequest) -> BlenderRigScriptResult:
    """Generate a runnable Blender Python (bpy) script to build an Armature from 3D joints."""
    joint_map = {j.name: j for j in req.joints}
    children_map: Dict[str, List[Joint3D]] = {}
    for j in req.joints:
        parent_name = j.parent if j.parent is not None else HUMANOID_TOPOLOGY.get(j.name)
        if parent_name and parent_name in joint_map:
            children_map.setdefault(parent_name, []).append(j)

    s = req.coordinate_scale
    lines: List[str] = [
        "import bpy",
        "from mathutils import Vector",
        "",
        f"ARMATURE_NAME = {req.armature_name!r}",
        "arm_data = bpy.data.armatures.new(ARMATURE_NAME)",
        "arm_obj = bpy.data.objects.new(ARMATURE_NAME, arm_data)",
        "bpy.context.collection.objects.link(arm_obj)",
        "bpy.context.view_layer.objects.active = arm_obj",
        "bpy.ops.object.mode_set(mode='EDIT')",
        "",
        "bones = {}",
    ]

    for j in req.joints:
        hx, hy, hz = round(j.x * s, 4), round(-j.z * s, 4), round(j.y * s, 4)
        children = children_map.get(j.name, [])
        if children:
            tx = round(sum(c.x for c in children) / len(children) * s, 4)
            ty = round(sum(-c.z for c in children) / len(children) * s, 4)
            tz = round(sum(c.y for c in children) / len(children) * s, 4)
        else:
            tx, ty, tz = hx, hy, round(hz + 0.12 * s, 4)
        if abs(tx - hx) < 1e-4 and abs(ty - hy) < 1e-4 and abs(tz - hz) < 1e-4:
            tz = round(hz + 0.12 * s, 4)
        lines.append(f"b = arm_data.edit_bones.new({j.name!r})")
        lines.append(f"b.head = Vector(({hx}, {hy}, {hz}))")
        lines.append(f"b.tail = Vector(({tx}, {ty}, {tz}))")
        lines.append(f"bones[{j.name!r}] = b")

    lines.append("")
    for j in req.joints:
        parent_name = j.parent if j.parent is not None else HUMANOID_TOPOLOGY.get(j.name)
        if parent_name and parent_name in joint_map and parent_name != j.name:
            lines.append(f"bones[{j.name!r}].parent = bones[{parent_name!r}]")

    lines.append("bpy.ops.object.mode_set(mode='OBJECT')")
    if req.mesh_name:
        lines.extend([
            "",
            f"mesh_obj = bpy.data.objects.get({req.mesh_name!r})",
            "if mesh_obj is not None:",
            "    bpy.ops.object.select_all(action='DESELECT')",
            "    mesh_obj.select_set(True)",
            "    arm_obj.select_set(True)",
            "    bpy.context.view_layer.objects.active = arm_obj",
            f"    bpy.ops.object.parent_set(type={'ARMATURE_AUTO' if req.auto_weight_paint else 'ARMATURE_NAME'!r})",
        ])

    return BlenderRigScriptResult(
        armature_name=req.armature_name,
        bone_count=len(req.joints),
        script="\n".join(lines),
    )
