export type { PackageMeta } from '../../internal/core';

export type MediaKind = 'video' | 'audio' | 'image';
export type QCSeverity = 'error' | 'warning';

export interface MediaProbeInput {
  asset_id: string;
  media_type: MediaKind;
  width?: number | null;
  height?: number | null;
  fps?: number | null;
  bitrate_kbps?: number | null;
  duration_sec?: number | null;
  peak_lufs?: number | null;
  true_peak_db?: number | null;
  codec?: string | null;
}

export interface QCFinding {
  check: string;
  severity: QCSeverity;
  message: string;
}

export interface MediaQCReport {
  asset_id: string;
  passed: boolean;
  score: number;
  findings: QCFinding[];
}

export interface MediaQCHealthStatus {
  package: string;
  domain: string;
  status: 'ok';
  standard: string;
}
