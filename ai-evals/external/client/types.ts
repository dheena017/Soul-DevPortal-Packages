export type { PackageMeta } from '../../internal/core';

export interface EvalRunSample {
  sample_id: string;
  model_id: string;
  latency_ms: number;
  input_tokens?: number;
  output_tokens?: number;
  cost_usd?: number;
  rubric_scores?: Record<string, number>;
  passed?: boolean;
}

export interface EvalAggregateReport {
  model_id: string;
  sample_count: number;
  pass_rate: number;
  latency_p50_ms: number;
  latency_p95_ms: number;
  total_tokens: number;
  total_cost_usd: number;
  mean_rubric_scores: Record<string, number>;
}

export interface EvalCompareResponse {
  reports: EvalAggregateReport[];
  winner_model_id?: string | null;
}

export interface EvalRuleRequest {
  output_text: string;
  expected_substring?: string;
  require_valid_json?: boolean;
  required_json_keys?: string[];
  regex_pattern?: string;
  min_chars?: number;
}

export interface EvalRuleResult {
  passed: boolean;
  score: number;
  checks: Record<string, boolean>;
  errors: string[];
}

export interface RegressionCheckRequest {
  baseline: EvalAggregateReport;
  candidate: EvalAggregateReport;
  max_pass_rate_drop?: number;
  max_p95_latency_increase_pct?: number;
}

export interface RegressionCheckResult {
  passed: boolean;
  pass_rate_delta: number;
  p95_latency_delta_pct: number;
  reasons: string[];
}

export interface BenchmarkRecord {
  benchmark_id: string;
  suite_name: string;
  winner_model_id?: string | null;
  reports: EvalAggregateReport[];
  created_at: string;
}
