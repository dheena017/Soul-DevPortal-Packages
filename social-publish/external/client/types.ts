export type { PackageMeta } from '../../internal/core';

export type SocialPlatform =
  | 'youtube_shorts'
  | 'tiktok'
  | 'instagram_reels'
  | 'x_twitter'
  | 'linkedin';

export interface PlatformSpec {
  platform: SocialPlatform;
  max_duration_sec: number;
  max_caption_chars: number;
  max_hashtags: number;
  recommended_aspect: string;
  requires_title: boolean;
}

export interface PublishAssetSpec {
  width: number;
  height: number;
  duration_sec: number;
  size_mb?: number;
}

export interface PublishPostRequest {
  title?: string;
  caption: string;
  hashtags?: string[];
  asset: PublishAssetSpec;
  platforms: SocialPlatform[];
}

export interface PlatformValidationIssue {
  severity: 'error' | 'warning';
  code: string;
  message: string;
}

export interface FormattedPost {
  platform: SocialPlatform;
  ready: boolean;
  formatted_caption: string;
  formatted_title: string | null;
  aspect_ratio: string;
  issues: PlatformValidationIssue[];
}

export interface PublishPlan {
  all_ready: boolean;
  posts: FormattedPost[];
}
