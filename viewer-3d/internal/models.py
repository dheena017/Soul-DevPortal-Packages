"""Pydantic schemas for viewer-3d."""

from enum import Enum
from typing import List
from pydantic import BaseModel, Field


class MeshFormat(str, Enum):
    GLB = "glb"
    GLTF = "gltf"
    OBJ = "obj"
    USDZ = "usdz"
    FBX = "fbx"
    STL = "stl"
    PLY = "ply"


class FormatCapability(BaseModel):
    format: MeshFormat
    supports_pbr_materials: bool
    supports_animation: bool
    supports_draco: bool
    web_native: bool
    ar_quicklook_compatible: bool


class ConversionRequest(BaseModel):
    source_format: MeshFormat
    target_format: MeshFormat
    draco_compress: bool = True
    embed_textures: bool = True


class ConversionPlan(BaseModel):
    source_format: MeshFormat
    target_format: MeshFormat
    pipeline_steps: List[str]
    lossy_warnings: List[str] = Field(default_factory=list)
    recommended_backend: str


class MeshStats(BaseModel):
    triangle_count: int = Field(..., ge=1)
    vertex_count: int = Field(..., ge=3)
    texture_memory_mb: float = Field(default=0.0, ge=0.0)


class LODLevel(BaseModel):
    level: int
    ratio: float
    target_triangles: int
    target_vertices: int
    min_screen_coverage: float
    estimated_glb_mb: float


class LODPlanResult(BaseModel):
    source_triangles: int
    levels: List[LODLevel]
