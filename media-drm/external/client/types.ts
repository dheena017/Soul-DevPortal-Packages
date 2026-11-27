export type { PackageMeta } from '../../internal/core';

export interface LicensePolicy {
  asset_id: string;
  tenant_id?: string;
  ttl_seconds?: number;
  allow_offline?: boolean;
  hdcp_required?: boolean;
  min_hdcp_level?: number;
}

export interface SignedLicense {
  license_id: string;
  asset_id: string;
  user_id: string;
  device_id: string;
  issued_at: number;
  expires_at: number;
  key_id: string;
  signature: string;
  policy: LicensePolicy;
}

export interface LicenseVerifyResult {
  valid: boolean;
  reason: string;
  remaining_seconds: number;
}

export interface LicenseIssueRequest {
  user_id: string;
  device_id: string;
  hdcp_level?: number;
  policy: LicensePolicy;
}

export interface WatermarkPayload {
  user_id: string;
  session_id: string;
  timestamp: number;
}

export interface WatermarkResponse {
  encoded_tag: string;
  payload: WatermarkPayload;
}

export interface DrmHealthStatus {
  package: string;
  domain: string;
  status: 'ok';
  cipher_suite: string;
}
