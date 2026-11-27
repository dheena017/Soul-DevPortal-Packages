"""Pydantic schemas for render-3d."""

from enum import Enum
from typing import Dict, List
from pydantic import BaseModel, Field


class RenderEngine(str, Enum):
    CYCLES = "CYCLES"
    BLENDER_EEVEE_NEXT = "BLENDER_EEVEE_NEXT"
    BLENDER_WORKBENCH = "BLENDER_WORKBENCH"


class DenoiseBackend(str, Enum):
    OPENIMAGEDENOISE = "OPENIMAGEDENOISE"
    OPTIX = "OPTIX"
    NONE = "NONE"


class ColorTransform(str, Enum):
    AGX = "AgX"
    FILMIC = "Filmic"
    STANDARD = "Standard"


class RenderPresetRequest(BaseModel):
    blend_file: str
    output_pattern: str = "//renders/frame_####"
    engine: RenderEngine = RenderEngine.CYCLES
    width: int = Field(default=1920, ge=64, le=7680)
    height: int = Field(default=1080, ge=64, le=4320)
    samples: int = Field(default=128, ge=1, le=4096)
    denoiser: DenoiseBackend = DenoiseBackend.OPENIMAGEDENOISE
    color_transform: ColorTransform = ColorTransform.AGX
    max_bounces: int = Field(default=8, ge=1, le=32)
    frame_start: int = Field(default=1, ge=0)
    frame_end: int = Field(default=1, ge=0)
    use_gpu: bool = True


class RenderJobSpec(BaseModel):
    engine: RenderEngine
    cli_args: List[str]
    bpy_overrides: Dict[str, object]
    total_frames: int
    estimated_seconds_per_frame: float
    estimated_total_seconds: float
