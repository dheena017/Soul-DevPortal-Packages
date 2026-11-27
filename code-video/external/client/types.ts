export type { PackageMeta } from '../../internal/core';

export type DiffOp = 'keep' | 'insert' | 'delete';

export interface CodeLineDiff {
  op: DiffOp;
  line_number_before: number | null;
  line_number_after: number | null;
  content: string;
}

export interface CodeDiffResult {
  language: string;
  added_lines: number;
  removed_lines: number;
  unchanged_lines: number;
  lines: CodeLineDiff[];
}

export interface CodeSlideSpec {
  title: string;
  code: string;
  language?: string;
  hold_sec?: number;
}

export interface TypingStep {
  slide_index: number;
  title: string;
  start_sec: number;
  end_sec: number;
  typed_chars: number;
  highlighted_lines: number[];
  diff_from_prev: CodeLineDiff[];
}

export interface CodeTimeline {
  total_duration_sec: number;
  steps: TypingStep[];
}
