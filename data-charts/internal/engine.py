"""Core internal engine for data-charts (nice axis ticks, series stats, normalized chart plans)."""

import math
import statistics
from typing import List
from .models import (
    AxisTick,
    ChartRenderPlan,
    ChartSeries,
    ChartSpec,
    NormalizedPoint,
    NormalizedSeries,
    SeriesStats,
)


def _nice_num(range_val: float, round_val: bool) -> float:
    if range_val <= 0:
        return 1.0
    exponent = math.floor(math.log10(range_val))
    fraction = range_val / (10.0 ** exponent)
    if round_val:
        if fraction < 1.5:
            nice = 1.0
        elif fraction < 3.0:
            nice = 2.0
        elif fraction < 7.0:
            nice = 5.0
        else:
            nice = 10.0
    else:
        if fraction <= 1.0:
            nice = 1.0
        elif fraction <= 2.0:
            nice = 2.0
        elif fraction <= 5.0:
            nice = 5.0
        else:
            nice = 10.0
    return nice * (10.0 ** exponent)


def compute_nice_ticks(min_val: float, max_val: float, max_ticks: int = 6) -> List[AxisTick]:
    """Compute human-readable axis ticks using Heckbert's nice-number algorithm."""
    if min_val == max_val:
        delta = abs(min_val) * 0.1 if min_val != 0 else 1.0
        min_val -= delta
        max_val += delta
    if min_val > max_val:
        min_val, max_val = max_val, min_val

    nice_range = _nice_num(max_val - min_val, False)
    tick_spacing = _nice_num(nice_range / max(1, max_ticks - 1), True)
    nice_min = math.floor(min_val / tick_spacing) * tick_spacing
    nice_max = math.ceil(max_val / tick_spacing) * tick_spacing

    span = nice_max - nice_min
    if span <= 0:
        span = 1.0

    ticks: List[AxisTick] = []
    cur = nice_min
    # Guard against floating point drift
    while cur <= nice_max + tick_spacing * 0.5:
        val = round(cur, 8)
        label = f"{int(val)}" if abs(val - round(val)) < 1e-6 else f"{val:g}"
        norm = max(0.0, min(1.0, (val - nice_min) / span))
        ticks.append(AxisTick(value=val, label=label, normalized_pos=round(norm, 6)))
        cur += tick_spacing
    return ticks


def compute_series_stats(series: ChartSeries) -> SeriesStats:
    """Compute descriptive statistics for a chart data series."""
    vals = [p.value for p in series.points]
    n = len(vals)
    total = sum(vals)
    mean_v = total / n
    med_v = statistics.median(vals)
    std_v = statistics.pstdev(vals) if n > 1 else 0.0
    return SeriesStats(
        name=series.name,
        count=n,
        total=round(total, 6),
        min_val=min(vals),
        max_val=max(vals),
        mean=round(mean_v, 6),
        median=round(med_v, 6),
        std_dev=round(std_v, 6),
    )


def build_chart_plan(spec: ChartSpec) -> ChartRenderPlan:
    """Build a normalized chart render plan with nice Y-axis ticks and series statistics."""
    all_vals = [p.value for s in spec.series for p in s.points]
    raw_min = min(0.0, min(all_vals)) if spec.chart_type in ("bar", "area") else min(all_vals)
    raw_max = max(all_vals)
    ticks = compute_nice_ticks(raw_min, raw_max, spec.max_ticks)
    y_min = ticks[0].value
    y_max = ticks[-1].value
    y_span = (y_max - y_min) or 1.0

    norm_series: List[NormalizedSeries] = []
    stats_list: List[SeriesStats] = []

    for s in spec.series:
        stats_list.append(compute_series_stats(s))
        total_abs = sum(abs(p.value) for p in s.points) or 1.0
        n_pts = len(s.points)
        n_points: List[NormalizedPoint] = []
        for idx, pt in enumerate(s.points):
            nx = idx / max(1, n_pts - 1) if n_pts > 1 else 0.5
            ny = (pt.value - y_min) / y_span
            share = round((abs(pt.value) / total_abs) * 100.0, 2) if spec.chart_type == "pie" else None
            n_points.append(
                NormalizedPoint(
                    label=pt.label,
                    value=pt.value,
                    norm_x=round(nx, 6),
                    norm_y=round(ny, 6),
                    share_pct=share,
                )
            )
        norm_series.append(NormalizedSeries(name=s.name, points=n_points))

    return ChartRenderPlan(
        title=spec.title,
        chart_type=spec.chart_type,
        y_min=y_min,
        y_max=y_max,
        y_ticks=ticks,
        series=norm_series,
        stats=stats_list,
    )
