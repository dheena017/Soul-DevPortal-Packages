"""Core latency p50/p95, token cost, rubric aggregator, deterministic evaluators, regression gate, and SQLite WAL benchmark store for ai-evals."""

from __future__ import annotations

import json
import re
import sqlite3
import uuid
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List

from .models import (
    BenchmarkRecord,
    EvalAggregateReport,
    EvalCompareResponse,
    EvalRuleRequest,
    EvalRuleResult,
    EvalRunSample,
    EvalsHealthStatus,
    RegressionCheckRequest,
    RegressionCheckResult,
)


def percentile(values: List[float], p: float) -> float:
    """Compute linear-interpolated percentile p in [0, 100]."""
    if not values:
        return 0.0
    sorted_vals = sorted(values)
    if len(sorted_vals) == 1:
        return round(sorted_vals[0], 4)
    rank = (p / 100.0) * (len(sorted_vals) - 1)
    lo = int(rank)
    hi = min(lo + 1, len(sorted_vals) - 1)
    frac = rank - lo
    val = sorted_vals[lo] + frac * (sorted_vals[hi] - sorted_vals[lo])
    return round(val, 4)


def aggregate_model_runs(model_id: str, samples: List[EvalRunSample]) -> EvalAggregateReport:
    """Aggregate latency percentiles, pass rate, cost, and rubric scores for one model."""
    if not samples:
        return EvalAggregateReport(
            model_id=model_id,
            sample_count=0,
            pass_rate=0.0,
            latency_p50_ms=0.0,
            latency_p95_ms=0.0,
            total_tokens=0,
            total_cost_usd=0.0,
        )

    latencies = [s.latency_ms for s in samples]
    passed_count = sum(1 for s in samples if s.passed)
    total_tokens = sum(s.input_tokens + s.output_tokens for s in samples)
    total_cost = round(sum(s.cost_usd for s in samples), 6)

    rubric_sums: Dict[str, float] = defaultdict(float)
    rubric_counts: Dict[str, int] = defaultdict(int)
    for s in samples:
        for k, v in s.rubric_scores.items():
            rubric_sums[k] += v
            rubric_counts[k] += 1

    mean_rubric = {
        k: round(rubric_sums[k] / rubric_counts[k], 4) for k in sorted(rubric_sums)
    }

    return EvalAggregateReport(
        model_id=model_id,
        sample_count=len(samples),
        pass_rate=round(passed_count / len(samples), 4),
        latency_p50_ms=percentile(latencies, 50.0),
        latency_p95_ms=percentile(latencies, 95.0),
        total_tokens=total_tokens,
        total_cost_usd=total_cost,
        mean_rubric_scores=mean_rubric,
    )


def compare_models(samples: List[EvalRunSample]) -> EvalCompareResponse:
    """Group evaluation samples by model_id, aggregate metrics, and select top model."""
    grouped: Dict[str, List[EvalRunSample]] = defaultdict(list)
    for s in samples:
        grouped[s.model_id].append(s)

    reports = [aggregate_model_runs(mid, grouped[mid]) for mid in sorted(grouped)]
    winner = None
    if reports:
        winner = max(
            reports,
            key=lambda r: (
                r.pass_rate,
                sum(r.mean_rubric_scores.values()) / max(len(r.mean_rubric_scores), 1),
                -r.latency_p95_ms,
            ),
        ).model_id
    return EvalCompareResponse(reports=reports, winner_model_id=winner)


def evaluate_output(req: EvalRuleRequest) -> EvalRuleResult:
    """Run deterministic assertions (JSON validity, keys, regex, substring, min_chars) on an LLM output."""
    checks: Dict[str, bool] = {}
    errors: List[str] = []

    if req.min_chars > 0:
        ok = len(req.output_text.strip()) >= req.min_chars
        checks["min_chars"] = ok
        if not ok:
            errors.append(f"Output shorter than {req.min_chars} chars.")

    if req.expected_substring is not None:
        ok = req.expected_substring in req.output_text
        checks["expected_substring"] = ok
        if not ok:
            errors.append(f"Missing expected substring: {req.expected_substring}")

    if req.regex_pattern is not None:
        ok = re.search(req.regex_pattern, req.output_text) is not None
        checks["regex_pattern"] = ok
        if not ok:
            errors.append(f"Regex did not match: {req.regex_pattern}")

    if req.require_valid_json or req.required_json_keys:
        try:
            parsed = json.loads(req.output_text)
            checks["valid_json"] = True
            if req.required_json_keys:
                missing = [k for k in req.required_json_keys if not isinstance(parsed, dict) or k not in parsed]
                checks["required_json_keys"] = len(missing) == 0
                if missing:
                    errors.append(f"Missing JSON keys: {', '.join(missing)}")
        except Exception as exc:
            checks["valid_json"] = False
            errors.append(f"Invalid JSON: {exc}")

    total = len(checks)
    passed_count = sum(1 for v in checks.values() if v)
    score = round(passed_count / total, 4) if total else 1.0
    return EvalRuleResult(passed=all(checks.values()) if checks else True, score=score, checks=checks, errors=errors)


def check_regression(req: RegressionCheckRequest) -> RegressionCheckResult:
    """Compare candidate eval report against baseline to enforce CI quality & latency gates."""
    pass_delta = round(req.candidate.pass_rate - req.baseline.pass_rate, 4)
    base_p95 = max(req.baseline.latency_p95_ms, 1e-6)
    p95_delta_pct = round((req.candidate.latency_p95_ms - req.baseline.latency_p95_ms) / base_p95, 4)

    reasons: List[str] = []
    if pass_delta < -req.max_pass_rate_drop:
        reasons.append(f"Pass rate dropped by {-pass_delta:.2%} (limit {req.max_pass_rate_drop:.2%}).")
    if p95_delta_pct > req.max_p95_latency_increase_pct:
        reasons.append(f"p95 latency increased by {p95_delta_pct:.2%} (limit {req.max_p95_latency_increase_pct:.2%}).")

    return RegressionCheckResult(
        passed=len(reasons) == 0,
        pass_rate_delta=pass_delta,
        p95_latency_delta_pct=p95_delta_pct,
        reasons=reasons,
    )


class EvalBenchmarkStore:
    """SQLite WAL-backed store for saving historical benchmark runs."""

    def __init__(self, db_path: str | Path = ":memory:") -> None:
        self.db_path = str(db_path)
        self._conn = sqlite3.connect(self.db_path, check_same_thread=False)
        self._conn.row_factory = sqlite3.Row
        if self.db_path != ":memory:":
            self._conn.execute("PRAGMA journal_mode=WAL;")
            self._conn.execute("PRAGMA synchronous=NORMAL;")
        self._conn.execute(
            """
            CREATE TABLE IF NOT EXISTS eval_benchmarks (
                benchmark_id TEXT PRIMARY KEY,
                suite_name TEXT NOT NULL,
                winner_model_id TEXT,
                reports_json TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
            """
        )
        self._conn.commit()

    def save_benchmark(self, suite_name: str, comparison: EvalCompareResponse) -> BenchmarkRecord:
        record = BenchmarkRecord(
            benchmark_id=f"eval_{uuid.uuid4().hex[:12]}",
            suite_name=suite_name,
            winner_model_id=comparison.winner_model_id,
            reports=comparison.reports,
            created_at=datetime.now(timezone.utc).isoformat(),
        )
        self._conn.execute(
            """
            INSERT INTO eval_benchmarks (benchmark_id, suite_name, winner_model_id, reports_json, created_at)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                record.benchmark_id,
                record.suite_name,
                record.winner_model_id,
                json.dumps([r.model_dump() for r in record.reports]),
                record.created_at,
            ),
        )
        self._conn.commit()
        return record

    def list_benchmarks(self, limit: int = 25) -> List[BenchmarkRecord]:
        rows = self._conn.execute(
            "SELECT * FROM eval_benchmarks ORDER BY created_at DESC LIMIT ?",
            (limit,),
        ).fetchall()
        return [
            BenchmarkRecord(
                benchmark_id=r["benchmark_id"],
                suite_name=r["suite_name"],
                winner_model_id=r["winner_model_id"],
                reports=[EvalAggregateReport(**item) for item in json.loads(r["reports_json"])],
                created_at=r["created_at"],
            )
            for r in rows
        ]

    def close(self) -> None:
        self._conn.close()


def get_health() -> EvalsHealthStatus:
    """Return service health metadata for ai-evals."""
    return EvalsHealthStatus()
