"""Interactive, demo, and CLI runner for @workspace/ai-router."""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
from pathlib import Path
from typing import Any

PKG_ROOT = Path(__file__).resolve().parent.parent
if str(PKG_ROOT) not in sys.path:
    sys.path.insert(0, str(PKG_ROOT))

from external import (  # noqa: E402
    AITaskModality,
    RoutePlanRequest,
    RoutingStrategy,
    get_capabilities,
    plan_route,
)


class _Ansi:
    def __init__(self, enabled: bool) -> None:
        if enabled and os.name == "nt":
            os.system("")
        self.enabled = enabled

    def _c(self, code: str, text: str) -> str:
        return f"\033[{code}m{text}\033[0m" if self.enabled else text

    def cyan(self, t: str) -> str: return self._c("96", t)
    def green(self, t: str) -> str: return self._c("92", t)
    def yellow(self, t: str) -> str: return self._c("93", t)
    def dim(self, t: str) -> str: return self._c("90", t)
    def bold(self, t: str) -> str: return self._c("1", t)


def _use_color(no_color: bool, as_json: bool) -> bool:
    return not (no_color or as_json or os.environ.get("NO_COLOR")) and sys.stdout.isatty()


def collect_interactive_input(c: _Ansi) -> RoutePlanRequest:
    print(c.bold(c.cyan("=== @workspace/ai-router — Route Planner ===")))
    modalities = [m.value for m in AITaskModality]
    while True:
        m = input(f"{c.cyan('Modality')} ({'/'.join(modalities)}) {c.yellow('[video]')}: ").strip().lower() or "video"
        if m in modalities:
            break
        print(f"  Choose one of: {', '.join(modalities)}")
    strategies = [s.value for s in RoutingStrategy]
    while True:
        s = input(f"{c.cyan('Strategy')} ({'/'.join(strategies)}) {c.yellow('[quality_first]')}: ").strip().lower() or "quality_first"
        if s in strategies:
            break
        print(f"  Choose one of: {', '.join(strategies)}")
    return RoutePlanRequest(modality=AITaskModality(m), strategy=RoutingStrategy(s), max_vram_gb=12.0, allow_cloud=True)


def run_demo() -> dict[str, Any]:
    req = RoutePlanRequest(modality=AITaskModality.VIDEO, strategy=RoutingStrategy.QUALITY_FIRST, max_vram_gb=12.0, allow_cloud=True)
    return plan_route(req).model_dump()


def format_report(data: dict[str, Any], elapsed_ms: float, c: _Ansi) -> str:
    primary = data.get("primary", {})
    return "\n".join([
        "",
        c.bold(c.cyan("=== AI Router Plan ===")),
        f"{c.dim('Status   :')} {c.green('[OK]')}",
        f"{c.dim('Modality :')} {data.get('modality')} ({data.get('strategy')})",
        f"{c.dim('Primary  :')} {primary.get('provider')} / {primary.get('model_id')} (${primary.get('estimated_cost_usd')})",
        f"{c.dim('Reason   :')} {data.get('reason')}",
        f"{c.dim('Elapsed  :')} {elapsed_ms:.2f}ms",
    ])


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Plan AI model routes via @workspace/ai-router.")
    p.add_argument("--demo", action="store_true", help="Run built-in route planning demo.")
    p.add_argument("--health", action="store_true", help="Print capability report.")
    p.add_argument("--modality", choices=[m.value for m in AITaskModality])
    p.add_argument("--strategy", default="quality_first", choices=[s.value for s in RoutingStrategy])
    p.add_argument("--input-json", help="JSON string or @file.json.")
    p.add_argument("--json", action="store_true", help="Output as JSON.")
    p.add_argument("--no-color", action="store_true", help="Disable ANSI colors.")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    c = _Ansi(_use_color(args.no_color, args.json))
    t0 = time.perf_counter()
    try:
        if args.health:
            res = get_capabilities().model_dump()
        elif args.demo:
            res = run_demo()
        elif args.input_json:
            raw = Path(args.input_json[1:]).read_text(encoding="utf-8") if args.input_json.startswith("@") else args.input_json
            res = plan_route(RoutePlanRequest.model_validate_json(raw)).model_dump()
        elif args.modality:
            res = plan_route(RoutePlanRequest(modality=AITaskModality(args.modality), strategy=RoutingStrategy(args.strategy))).model_dump()
        else:
            res = plan_route(collect_interactive_input(c)).model_dump()
    except (KeyboardInterrupt, EOFError):
        print(f"\n{c.yellow('Cancelled by user.')}")
        return 130

    elapsed = (time.perf_counter() - t0) * 1000
    print(json.dumps(res, indent=2, default=str) if args.json else format_report(res, elapsed, c))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
