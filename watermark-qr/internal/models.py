"""Pydantic schemas for watermark-qr."""

from enum import Enum
from typing import Optional
from pydantic import BaseModel, Field


class WatermarkPosition(str, Enum):
    TOP_LEFT = "top-left"
    TOP_RIGHT = "top-right"
    BOTTOM_LEFT = "bottom-left"
    BOTTOM_RIGHT = "bottom-right"
    CENTER = "center"
    TILE = "tile"


class QRPayloadType(str, Enum):
    URL = "url"
    WIFI = "wifi"
    VCARD = "vcard"
    TEXT = "text"


class QRErrorCorrection(str, Enum):
    L = "L"
    M = "M"
    Q = "Q"
    H = "H"


class WatermarkRequest(BaseModel):
    canvas_width: int = Field(gt=0)
    canvas_height: int = Field(gt=0)
    overlay_width: int = Field(gt=0)
    overlay_height: int = Field(gt=0)
    position: WatermarkPosition = WatermarkPosition.BOTTOM_RIGHT
    margin_px: int = Field(default=24, ge=0)
    opacity: float = Field(default=0.75, ge=0.05, le=1.0)
    scale_pct: float = Field(default=15.0, gt=1.0, le=100.0)


class WatermarkPlacement(BaseModel):
    x: int
    y: int
    scaled_width: int
    scaled_height: int
    opacity: float
    position: WatermarkPosition
    ffmpeg_overlay_filter: str


class QRSpecRequest(BaseModel):
    payload_type: QRPayloadType = QRPayloadType.URL
    content: str = ""
    wifi_ssid: Optional[str] = None
    wifi_password: Optional[str] = None
    wifi_auth: str = "WPA"
    vcard_name: Optional[str] = None
    vcard_org: Optional[str] = None
    vcard_email: Optional[str] = None
    error_correction: QRErrorCorrection = QRErrorCorrection.M
    module_px: int = Field(default=8, ge=1, le=64)
    quiet_zone_modules: int = Field(default=4, ge=0, le=16)


class QRSpecResult(BaseModel):
    encoded_payload: str
    error_correction: QRErrorCorrection
    estimated_version: int
    matrix_modules: int
    image_size_px: int
    byte_length: int
