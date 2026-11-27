"""Isolated internal unit tests for data-charts."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import build_chart_plan, compute_nice_ticks, compute_series_stats
from internal.models import ChartSeries, ChartSpec, DataPoint


def test_nice_ticks() -> None:
    ticks = compute_nice_ticks(3.0, 97.0, max_ticks=6)
    assert ticks[0].value <= 3.0
    assert ticks[-1].value >= 97.0
    assert ticks[0].normalized_pos == 0.0
    assert ticks[-1].normalized_pos == 1.0


def test_series_stats_and_plan() -> None:
    spec = ChartSpec(
        title="Revenue",
        chart_type="pie",
        series=[
            ChartSeries(
                name="Q1",
                points=[DataPoint(label="A", value=25.0), DataPoint(label="B", value=75.0)],
            )
        ],
    )
    stats = compute_series_stats(spec.series[0])
    assert stats.mean == 50.0
    assert stats.total == 100.0
    plan = build_chart_plan(spec)
    assert plan.series[0].points[0].share_pct == 25.0
    assert plan.series[0].points[1].share_pct == 75.0


if __name__ == "__main__":
    test_nice_ticks()
    test_series_stats_and_plan()
    print("OK internal: data-charts")
