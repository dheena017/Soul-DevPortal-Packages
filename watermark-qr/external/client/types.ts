export type { PackageMeta } from '../../internal/core';

export type WatermarkPosition =
  | 'top-left'
  | 'top-right'
  | 'bottom-left'
  | 'bottom-right'
  | 'center'
  | 'tile';

export type QRPayloadType = 'url' | 'wifi' | 'vcard' | 'text';
export type QRErrorCorrection = 'L' | 'M' | 'Q' | 'H';

export interface WatermarkRequest {
  canvas_width: number;
  canvas_height: number;
  overlay_width: number;
  overlay_height: number;
  position?: WatermarkPosition;
  margin_px?: number;
  opacity?: number;
  scale_pct?: number;
}

export interface WatermarkPlacement {
  x: number;
  y: number;
  scaled_width: number;
  scaled_height: number;
  opacity: number;
  position: WatermarkPosition;
  ffmpeg_overlay_filter: string;
}

export interface QRSpecRequest {
  payload_type?: QRPayloadType;
  content?: string;
  wifi_ssid?: string | null;
  wifi_password?: string | null;
  wifi_auth?: string;
  vcard_name?: string | null;
  vcard_org?: string | null;
  vcard_email?: string | null;
  error_correction?: QRErrorCorrection;
  module_px?: number;
  quiet_zone_modules?: number;
}

export interface QRSpecResult {
  encoded_payload: string;
  error_correction: QRErrorCorrection;
  estimated_version: number;
  matrix_modules: number;
  image_size_px: number;
  byte_length: number;
}
