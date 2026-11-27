"""Pydantic schemas for ai-3d."""

from enum import Enum
from typing import List, Optional
from pydantic import BaseModel, Field


class MeshTargetPlatform(str, Enum):
    WEB = "web"
    MOBILE = "mobile"
    DESKTOP = "desktop"


class MeshFormat(str, Enum):
    GLB = "glb"
    OBJ = "obj"
    FBX = "fbx"
    USDZ = "usdz"


class Job3DStatus(str, Enum):
    QUEUED = "queued"
    GENERATING = "generating"
    REMESHING = "remeshing"
    COMPLETED = "completed"
    FAILED = "failed"


class Model3DSpec(BaseModel):
    id: str
    name: str
    is_local: bool
    supports_pbr_textures: bool
    supports_text_to_3d: bool = True
    supports_image_to_3d: bool = True
    default_polycount: int
    min_vram_gb: float = 0.0
    best_for: str = ""


class MeshStatsRequest(BaseModel):
    vertices: int = Field(gt=0)
    faces: int = Field(gt=0)
    has_uvs: bool = True
    has_normals: bool = True
    texture_resolution: int = Field(default=1024, ge=256, le=8192)
    format: MeshFormat = MeshFormat.GLB
    target_platform: MeshTargetPlatform = MeshTargetPlatform.WEB


class MeshBudgetReport(BaseModel):
    within_budget: bool
    target_platform: MeshTargetPlatform
    max_recommended_faces: int
    face_count: int
    estimated_file_mb: float
    estimated_vram_texture_mb: float
    recommended_decimation_ratio: float
    warnings: List[str] = Field(default_factory=list)


class Generation3DRequest(BaseModel):
    model_id: str = "triposr"
    prompt: Optional[str] = None
    image_url: Optional[str] = None
    target_polycount: int = Field(default=30000, ge=500, le=500000)
    output_format: MeshFormat = MeshFormat.GLB


class Generation3DPlan(BaseModel):
    valid: bool
    model_id: str
    is_local: bool
    estimated_vram_gb: float
    estimated_time_sec: float
    output_format: MeshFormat
    enhanced_prompt: Optional[str] = None
    warnings: List[str] = Field(default_factory=list)


class Recommend3DRequest(BaseModel):
    has_prompt: bool = True
    has_image: bool = False
    needs_pbr: bool = True
    prefer_local: bool = False
    max_vram_gb: float = Field(default=0.0, ge=0.0)


class Recommend3DResult(BaseModel):
    recommended_model_id: str
    reason: str
    fallback_model_id: str


class LODLevelSpec(BaseModel):
    level: str
    target_faces: int
    texture_resolution: int
    draco_compression: bool = True


class LODPipelinePlan(BaseModel):
    source_faces: int
    target_platform: MeshTargetPlatform
    normalize_origin: bool = True
    y_up_axis: bool = True
    levels: List[LODLevelSpec]


class Job3DRecord(BaseModel):
    job_id: str
    model_id: str
    status: Job3DStatus
    prompt: Optional[str] = None
    image_url: Optional[str] = None
    output_format: MeshFormat = MeshFormat.GLB
    mesh_url: Optional[str] = None
    face_count: Optional[int] = None
    created_at: str
