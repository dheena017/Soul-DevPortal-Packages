"""Public facade for workspace-watermark-qr."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import compute_qr_spec, compute_watermark_placement, format_qr_payload  # noqa: E402
from internal.models import (  # noqa: E402
    QRErrorCorrection,
    QRPayloadType,
    QRSpecRequest,
    QRSpecResult,
    WatermarkPlacement,
    WatermarkPosition,
    WatermarkRequest,
)
from external.routes import router  # noqa: E402

__all__ = [
    "QRErrorCorrection",
    "QRPayloadType",
    "QRSpecRequest",
    "QRSpecResult",
    "WatermarkPlacement",
    "WatermarkPosition",
    "WatermarkRequest",
    "compute_qr_spec",
    "compute_watermark_placement",
    "format_qr_payload",
    "router",
]
