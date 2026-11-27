"""Isolated internal unit tests for ai-rigging."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import (
    generate_blender_rig_script,
    get_humanoid_topology,
    get_skeleton_mappings,
    list_rig_presets,
    list_rigging_models,
    normalize_skeleton,
    retarget_skeleton,
    validate_skeleton,
)
from internal.models import (
    BlenderRigScriptRequest,
    Joint3D,
    RetargetRequest,
    SkeletonNormalizeRequest,
    SkeletonValidationRequest,
)


def _sample_humanoid() -> list[Joint3D]:
    coords = {
        "hips": (0.0, 1.0, 0.0),
        "spine": (0.0, 1.2, 0.0),
        "chest": (0.0, 1.45, 0.0),
        "neck": (0.0, 1.6, 0.0),
        "head": (0.0, 1.75, 0.0),
        "left_shoulder": (-0.2, 1.45, 0.0),
        "left_elbow": (-0.45, 1.45, 0.0),
        "left_wrist": (-0.65, 1.45, 0.0),
        "right_shoulder": (0.2, 1.45, 0.0),
        "right_elbow": (0.45, 1.45, 0.0),
        "right_wrist": (0.65, 1.45, 0.0),
        "left_hip": (-0.12, 0.98, 0.0),
        "left_knee": (-0.12, 0.52, 0.0),
        "left_ankle": (-0.12, 0.05, 0.0),
        "right_hip": (0.12, 0.98, 0.0),
        "right_knee": (0.12, 0.52, 0.0),
        "right_ankle": (0.12, 0.05, 0.0),
    }
    topo = get_humanoid_topology()
    return [Joint3D(name=k, x=v[0], y=v[1], z=v[2], parent=topo[k]) for k, v in coords.items()]


def test_rigging_models_and_validation() -> None:
    models = list_rigging_models()
    assert len(models) == 2
    assert any("vrm" in m.supported_formats for m in models)

    res = validate_skeleton(SkeletonValidationRequest(joints=_sample_humanoid()))
    assert res.valid is True
    assert res.bone_count == 16
    assert res.symmetry_score == 1.0
    assert res.missing_required_joints == []


def test_retarget_mediapipe_to_vrm() -> None:
    mp_joints = [
        Joint3D(name="nose", x=0.0, y=1.7, z=0.05),
        Joint3D(name="left_shoulder", x=-0.2, y=1.45, z=0.0),
        Joint3D(name="right_shoulder", x=0.2, y=1.45, z=0.0),
        Joint3D(name="left_hip", x=-0.12, y=0.98, z=0.0),
        Joint3D(name="right_hip", x=0.12, y=0.98, z=0.0),
        Joint3D(name="left_wrist", x=-0.6, y=1.2, z=0.0),
        Joint3D(name="extra_landmark", x=0.0, y=0.0, z=0.0),
    ]
    res = retarget_skeleton(
        RetargetRequest(joints=mp_joints, source_format="mediapipe", target_format="vrm")
    )
    names = {j.name for j in res.joints}
    assert "hips" in names
    assert "spine" in names
    assert "chest" in names
    assert "neck" in names
    assert "head" in names
    assert "leftHand" in names
    assert res.unmapped_joints == ["extra_landmark"]
    assert "mixamo" in get_skeleton_mappings()


def test_normalize_and_blender_script() -> None:
    joints = [
        Joint3D(name=j.name, x=j.x + 2.0, y=j.y + 5.0, z=j.z - 1.0, parent=j.parent)
        for j in _sample_humanoid()
    ]
    norm = normalize_skeleton(SkeletonNormalizeRequest(joints=joints, target_height_m=1.8))
    assert abs(norm.normalized_height_m - 1.8) < 1e-2
    assert norm.detected_pose == "t_pose"
    hips = next(j for j in norm.joints if j.name == "hips")
    assert hips.x == 0.0 and hips.z == 0.0

    presets = list_rig_presets()
    assert {p.runtime for p in presets} == {"vrm", "rive"}

    script_res = generate_blender_rig_script(
        BlenderRigScriptRequest(joints=norm.joints, armature_name="HeroRig", mesh_name="HeroMesh")
    )
    assert script_res.bone_count == 17
    assert "ARMATURE_NAME = 'HeroRig'" in script_res.script
    assert "bpy.data.armatures.new(ARMATURE_NAME)" in script_res.script
    assert "ARMATURE_AUTO" in script_res.script


if __name__ == "__main__":
    test_rigging_models_and_validation()
    test_retarget_mediapipe_to_vrm()
    test_normalize_and_blender_script()
    print("OK internal: ai-rigging")
