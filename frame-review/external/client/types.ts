export type { PackageMeta } from '../../internal/core';

export type CommentStatus = 'open' | 'resolved';

export interface TimecodeResult {
  frame_index: number;
  timecode: string;
  fps: number;
  drop_frame: boolean;
  seconds: number;
}

export interface FrameCommentCreate {
  asset_id: string;
  frame_index: number;
  fps?: number;
  author: string;
  body: string;
}

export interface FrameCommentUpdate {
  body?: string | null;
  status?: CommentStatus | null;
}

export interface DeleteCommentResult {
  deleted: boolean;
  id: string;
}

export interface FrameComment {
  id: string;
  asset_id: string;
  frame_index: number;
  timecode: string;
  author: string;
  body: string;
  status: CommentStatus;
  created_at: string;
  updated_at: string;
}
