export type { PackageMeta } from '../../internal/core';

export interface DatasetRecord {
  id: string;
  text: string;
  label?: string | null;
  metadata?: Record<string, unknown>;
}

export interface DatasetSplitConfig {
  train_ratio: number;
  val_ratio: number;
  test_ratio: number;
  seed?: number;
  deduplicate?: boolean;
  drop_empty?: boolean;
}

export interface DatasetStats {
  total_records: number;
  unique_records: number;
  duplicate_count: number;
  empty_count: number;
  avg_char_length: number;
  label_distribution: Record<string, number>;
}

export interface SplitResult {
  train: DatasetRecord[];
  val: DatasetRecord[];
  test: DatasetRecord[];
  stats: DatasetStats;
}

export interface SplitRequest {
  records: DatasetRecord[];
  config?: DatasetSplitConfig;
}

export interface DatasetHealthStatus {
  package: string;
  domain: string;
  status: 'ok';
}
