"""Core internal engine for watermark-qr: watermark FFmpeg overlay builder and QR payload/matrix estimator."""

from typing import Dict
from .models import (
    QRErrorCorrection,
    QRPayloadType,
    QRSpecRequest,
    QRSpecResult,
    WatermarkPlacement,
    WatermarkPosition,
    WatermarkRequest,
)

# Approximate byte capacities for QR versions 1..10 at EC level M (scaled for L/Q/H)
_EC_MULTIPLIER: Dict[QRErrorCorrection, float] = {
    QRErrorCorrection.L: 1.22,
    QRErrorCorrection.M: 1.00,
    QRErrorCorrection.Q: 0.72,
    QRErrorCorrection.H: 0.55,
}
_BASE_M_CAPACITY = [14, 26, 42, 62, 84, 106, 122, 152, 180, 213, 251, 287, 331, 362, 412]


def compute_watermark_placement(req: WatermarkRequest) -> WatermarkPlacement:
    """Compute scaled watermark dimensions, coordinates, and FFmpeg overlay filter."""
    target_w = max(2, int(round(req.canvas_width * (req.scale_pct / 100.0))))
    aspect = req.overlay_height / req.overlay_width
    target_h = max(2, int(round(target_w * aspect)))

    m = req.margin_px
    if req.position == WatermarkPosition.TOP_LEFT:
        x, y = m, m
    elif req.position == WatermarkPosition.TOP_RIGHT:
        x, y = max(0, req.canvas_width - target_w - m), m
    elif req.position == WatermarkPosition.BOTTOM_LEFT:
        x, y = m, max(0, req.canvas_height - target_h - m)
    elif req.position == WatermarkPosition.BOTTOM_RIGHT:
        x, y = max(0, req.canvas_width - target_w - m), max(0, req.canvas_height - target_h - m)
    else:  # CENTER or TILE anchor
        x = max(0, (req.canvas_width - target_w) // 2)
        y = max(0, (req.canvas_height - target_h) // 2)

    if req.position == WatermarkPosition.TILE:
        overlay_expr = (
            f"[1:v]scale={target_w}:{target_h},format=rgba,"
            f"colorchannelmixer=aa={req.opacity:.2f}[wm];"
            f"[0:v][wm]overlay=x='mod(n*0,{req.canvas_width})+{m}':y={m}"
        )
    else:
        overlay_expr = (
            f"[1:v]scale={target_w}:{target_h},format=rgba,"
            f"colorchannelmixer=aa={req.opacity:.2f}[wm];"
            f"[0:v][wm]overlay={x}:{y}"
        )

    return WatermarkPlacement(
        x=x,
        y=y,
        scaled_width=target_w,
        scaled_height=target_h,
        opacity=req.opacity,
        position=req.position,
        ffmpeg_overlay_filter=overlay_expr,
    )


def format_qr_payload(req: QRSpecRequest) -> str:
    """Format structured QR payload strings for URL, Wi-Fi, vCard, or plain text."""
    if req.payload_type == QRPayloadType.WIFI:
        if not req.wifi_ssid:
            raise ValueError("wifi_ssid is required for payload_type='wifi'")
        pwd = req.wifi_password or ""
        return f"WIFI:T:{req.wifi_auth};S:{req.wifi_ssid};P:{pwd};;"
    if req.payload_type == QRPayloadType.VCARD:
        if not req.vcard_name:
            raise ValueError("vcard_name is required for payload_type='vcard'")
        lines = ["BEGIN:VCARD", "VERSION:3.0", f"FN:{req.vcard_name}"]
        if req.vcard_org:
            lines.append(f"ORG:{req.vcard_org}")
        if req.vcard_email:
            lines.append(f"EMAIL:{req.vcard_email}")
        lines.append("END:VCARD")
        return "\n".join(lines)
    if not req.content.strip():
        raise ValueError("content must be non-empty for url/text QR payloads")
    return req.content.strip()


def compute_qr_spec(req: QRSpecRequest) -> QRSpecResult:
    """Format QR payload and estimate QR version, matrix size, and output pixel dimensions."""
    payload = format_qr_payload(req)
    byte_len = len(payload.encode("utf-8"))
    mult = _EC_MULTIPLIER[req.error_correction]

    version = 15
    for idx, base_cap in enumerate(_BASE_M_CAPACITY, start=1):
        if byte_len <= int(base_cap * mult):
            version = idx
            break

    matrix_modules = 21 + (version - 1) * 4
    total_modules = matrix_modules + 2 * req.quiet_zone_modules
    image_size_px = total_modules * req.module_px

    return QRSpecResult(
        encoded_payload=payload,
        error_correction=req.error_correction,
        estimated_version=version,
        matrix_modules=matrix_modules,
        image_size_px=image_size_px,
        byte_length=byte_len,
    )
