import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  BenchmarkRecord,
  EvalCompareResponse,
  EvalRuleRequest,
  EvalRuleResult,
  EvalRunSample,
  RegressionCheckRequest,
  RegressionCheckResult,
} from './types';

export type {
  BenchmarkRecord,
  EvalAggregateReport,
  EvalCompareResponse,
  EvalRuleRequest,
  EvalRuleResult,
  EvalRunSample,
  PackageMeta,
  RegressionCheckRequest,
  RegressionCheckResult,
} from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function computePassRate(passed: number, total: number): number {
  if (total <= 0) return 0;
  return Number((passed / total).toFixed(4));
}

export function formatLatencyMs(ms: number): string {
  return ms >= 1000 ? `${(ms / 1000).toFixed(2)}s` : `${Math.round(ms)}ms`;
}

export async function compareModels(
  samples: EvalRunSample[],
  baseUrl = ''
): Promise<EvalCompareResponse> {
  const res = await fetch(`${baseUrl}/api/ai-evals/compare`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(samples),
  });
  if (!res.ok) throw new Error(`Failed to compare models: ${res.status}`);
  return res.json() as Promise<EvalCompareResponse>;
}

export async function evaluateOutput(
  req: EvalRuleRequest,
  baseUrl = ''
): Promise<EvalRuleResult> {
  const res = await fetch(`${baseUrl}/api/ai-evals/evaluate`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`Failed to evaluate output: ${res.status}`);
  return res.json() as Promise<EvalRuleResult>;
}

export async function checkRegression(
  req: RegressionCheckRequest,
  baseUrl = ''
): Promise<RegressionCheckResult> {
  const res = await fetch(`${baseUrl}/api/ai-evals/regression`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`Failed to check regression: ${res.status}`);
  return res.json() as Promise<RegressionCheckResult>;
}

export async function listBenchmarks(baseUrl = ''): Promise<BenchmarkRecord[]> {
  const res = await fetch(`${baseUrl}/api/ai-evals/benchmarks`);
  if (!res.ok) throw new Error(`Failed to list benchmarks: ${res.status}`);
  return res.json() as Promise<BenchmarkRecord[]>;
}
