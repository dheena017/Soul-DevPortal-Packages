"""Pydantic schemas for ai-rigging."""

from typing import Dict, List, Literal, Optional
from pydantic import BaseModel, Field

SkeletonFormat = Literal["canonical", "mediapipe", "vrm", "mixamo"]
PoseType = Literal["t_pose", "a_pose", "custom"]


class RiggingModelSpec(BaseModel):
    id: str
    name: str
    joint_count: int
    supports_3d_mesh_skinning: bool
    min_vram_gb: float = 0.0
    supported_formats: List[str] = Field(default_factory=list)
    supports_facial_blendshapes: bool = False
    supports_hand_tracking: bool = False
    description: str = ""


class Joint3D(BaseModel):
    name: str = Field(min_length=1)
    x: float
    y: float
    z: float = 0.0
    parent: Optional[str] = None
    confidence: float = Field(default=1.0, ge=0.0, le=1.0)


class BoneSegment(BaseModel):
    name: str
    parent_joint: str
    child_joint: str
    length: float
    rest_direction: List[float]


class SkeletonValidationRequest(BaseModel):
    joints: List[Joint3D] = Field(min_length=1)
    symmetry_tolerance: float = Field(default=0.15, ge=0.01, le=1.0)
    min_confidence: float = Field(default=0.5, ge=0.0, le=1.0)


class SkeletonValidationResult(BaseModel):
    valid: bool
    joint_count: int
    bone_count: int
    bones: List[BoneSegment]
    missing_required_joints: List[str]
    symmetry_score: float
    humanoid_hierarchy_ok: bool
    warnings: List[str] = Field(default_factory=list)


class RetargetRequest(BaseModel):
    joints: List[Joint3D] = Field(min_length=1)
    source_format: SkeletonFormat = "mediapipe"
    target_format: SkeletonFormat = "vrm"


class RetargetResult(BaseModel):
    source_format: SkeletonFormat
    target_format: SkeletonFormat
    mapped_count: int
    unmapped_joints: List[str] = Field(default_factory=list)
    joints: List[Joint3D]


class SkeletonNormalizeRequest(BaseModel):
    joints: List[Joint3D] = Field(min_length=1)
    target_height_m: float = Field(default=1.7, gt=0.2, le=5.0)
    center_hips_xz: bool = True
    ground_lowest_y: bool = True


class SkeletonNormalizeResult(BaseModel):
    scale_factor: float
    original_height_m: float
    normalized_height_m: float
    detected_pose: PoseType
    joints: List[Joint3D]


class RigPreset(BaseModel):
    id: str
    runtime: Literal["vrm", "rive"]
    name: str
    description: str
    items: List[str]


class BlenderRigScriptRequest(BaseModel):
    joints: List[Joint3D] = Field(min_length=1)
    armature_name: str = Field(default="SoulCharacterRig", min_length=1)
    mesh_name: Optional[str] = None
    auto_weight_paint: bool = True
    coordinate_scale: float = Field(default=1.0, gt=0.01, le=100.0)


class BlenderRigScriptResult(BaseModel):
    armature_name: str
    bone_count: int
    script: str
