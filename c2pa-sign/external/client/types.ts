export type { PackageMeta } from '../../internal/core';

export interface C2PAAssertion {
  label: string;
  data: Record<string, unknown>;
}

export interface C2PAClaimRequest {
  title: string;
  format?: string;
  claim_generator?: string;
  asset_sha256?: string;
  payload_utf8?: string;
  actions?: string[];
  author?: string;
  signing_secret?: string;
}

export interface C2PAManifest {
  claim_id: string;
  title: string;
  format: string;
  claim_generator: string;
  asset_sha256: string;
  assertions: C2PAAssertion[];
  manifest_sha256: string;
  signature_hmac_sha256: string;
  signed_at: string;
}

export interface VerifyDigestResult {
  valid: boolean;
  asset_digest_match: boolean;
  manifest_digest_match: boolean;
  signature_match: boolean;
  reason: string | null;
}
