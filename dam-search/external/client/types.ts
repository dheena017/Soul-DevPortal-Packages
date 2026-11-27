export type { PackageMeta } from '../../internal/core';

export type MediaType = 'image' | 'video' | 'audio' | 'model_3d' | 'document';

export interface MediaAssetRecord {
  asset_id: string;
  title: string;
  media_type: MediaType;
  tags?: string[];
  embedding: number[];
  width?: number | null;
  height?: number | null;
  duration_sec?: number | null;
}

export interface HybridSearchRequest {
  query_embedding: number[];
  required_tags?: string[];
  media_type?: MediaType | null;
  top_k?: number;
  tag_boost?: number;
}

export interface ScoredAssetResult {
  asset_id: string;
  title: string;
  media_type: MediaType;
  tags: string[];
  cosine_similarity: number;
  tag_overlap_count: number;
  hybrid_score: number;
}

export interface SQLiteIndexStats {
  total_assets: number;
  journal_mode: string;
}
