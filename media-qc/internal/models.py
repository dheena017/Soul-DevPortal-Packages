"""Pydantic schemas for media-qc."""

from typing import List, Literal, Optional
from pydantic import BaseModel, Field

MediaKind = Literal["video", "audio", "image"]
QCSeverity = Literal["error", "warning"]


class MediaProbeInput(BaseModel):
    asset_id: str
    media_type: MediaKind
    width: Optional[int] = None
    height: Optional[int] = None
    fps: Optional[float] = None
    bitrate_kbps: Optional[int] = None
    duration_sec: Optional[float] = None
    peak_lufs: Optional[float] = None
    true_peak_db: Optional[float] = None
    codec: Optional[str] = None


class QCProfile(BaseModel):
    min_width: int = 1280
    min_height: int = 720
    min_fps: float = 24.0
    max_true_peak_db: float = -1.0
    target_lufs: float = -14.0
    lufs_tolerance: float = 2.0
    allowed_codecs: List[str] = Field(
        default_factory=lambda: ["h264", "hevc", "vp9", "av1", "aac", "flac", "png", "webp"]
    )


class QCFinding(BaseModel):
    check: str
    severity: QCSeverity
    message: str


class MediaQCReport(BaseModel):
    asset_id: str
    passed: bool
    score: float
    findings: List[QCFinding] = Field(default_factory=list)


class MediaQCHealthStatus(BaseModel):
    package: str = "media-qc"
    domain: str = "13. Evaluation, Telemetry & Data"
    status: Literal["ok"] = "ok"
    standard: str = "EBU-R128 / ITU-R BS.1770"
