"""Interactive, demo, and CLI runner for @workspace/ai-inpaint."""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
from pathlib import Path
from typing import Any

from pydantic import BaseModel

PKG_ROOT = Path(__file__).resolve().parent.parent
if str(PKG_ROOT) not in sys.path:
    sys.path.insert(0, str(PKG_ROOT))

from external import InpaintJobRequest, plan_inpaint_job, get_health  # noqa: E402

SAMPLE_INPUT: dict[str, Any] = {'model_id': 'propainter', 'frame_width': 1920, 'frame_height': 1080, 'total_frames': 10, 'fps': 24, 'regions': [{'id': 'demo-001', 'shape': 'bbox', 'bbox': {'x': 10, 'y': 10, 'width': 1920, 'height': 1080}, 'points': [{'x': 10, 'y': 10}], 'feather_px': 4, 'start_frame': 0, 'end_frame': 10}], 'temporal_window': 10, 'temporal_overlap': 8}


class _Ansi:
    """Lightweight ANSI color helper with Windows VT100 and NO_COLOR support."""

    def __init__(self, enabled: bool) -> None:
        if enabled and os.name == "nt":
            os.system("")
        self.enabled = enabled

    def _c(self, code: str, text: str) -> str:
        return f"\033[{code}m{text}\033[0m" if self.enabled else text

    def cyan(self, t: str) -> str: return self._c("96", t)
    def green(self, t: str) -> str: return self._c("92", t)
    def yellow(self, t: str) -> str: return self._c("93", t)
    def red(self, t: str) -> str: return self._c("91", t)
    def magenta(self, t: str) -> str: return self._c("95", t)
    def dim(self, t: str) -> str: return self._c("90", t)
    def bold(self, t: str) -> str: return self._c("1", t)


def _use_color(no_color: bool, as_json: bool) -> bool:
    if no_color or as_json or os.environ.get("NO_COLOR"):
        return False
    return sys.stdout.isatty()


def _prompt_str(label: str, default: str, c: _Ansi) -> str:
    raw = input(f"{c.cyan(label)} {c.yellow(f'[{default}]')}: ").strip()
    return raw or default


def _prompt_choice(label: str, choices: list[str], default: str, c: _Ansi) -> str:
    opts = "/".join(choices)
    while True:
        raw = input(f"{c.cyan(label)} ({opts}) {c.yellow(f'[{default}]')}: ").strip() or default
        if raw in choices:
            return raw
        print(f"  {c.red('Invalid choice.')} Choose one of: {opts}")


def _prompt_number(
    label: str,
    parser: type[int] | type[float],
    default: int | float,
    c: _Ansi,
    min_val: float | None = None,
    max_val: float | None = None,
) -> int | float:
    while True:
        raw = input(f"{c.cyan(label)} {c.yellow(f'[{default}]')}: ").strip()
        if not raw:
            return default
        try:
            val = parser(raw)
            if min_val is not None and val < min_val:
                print(f"  {c.red('Value must be >=')} {min_val}.")
                continue
            if max_val is not None and val > max_val:
                print(f"  {c.red('Value must be <=')} {max_val}.")
                continue
            return val
        except ValueError:
            print(f"  {c.red('Please enter a valid')} {parser.__name__}.")


def _prompt_bool(label: str, default: bool, c: _Ansi) -> bool:
    d_str = "y" if default else "n"
    raw = input(f"{c.cyan(label)} (y/n) {c.yellow(f'[{d_str}]')}: ").strip().lower()
    if not raw:
        return default
    return raw in {"y", "yes", "true", "1"}


def _prompt_json(label: str, default: Any, c: _Ansi) -> Any:
    preview = json.dumps(default)
    if len(preview) > 60:
        preview = preview[:57] + "..."
    while True:
        raw = input(f"{c.cyan(label)} (JSON) {c.yellow(f'[{preview}]')}: ").strip()
        if not raw:
            return default
        try:
            return json.loads(raw)
        except json.JSONDecodeError:
            print(f"  {c.red('Invalid JSON.')} Press Enter for default or enter valid JSON.")


def _prompt_list(label: str, default: list[Any], elem_parser: Any, c: _Ansi) -> list[Any]:
    preview = ", ".join(str(x) for x in default[:4]) + (", ..." if len(default) > 4 else "")
    while True:
        raw = input(f"{c.cyan(label)} (comma-separated or JSON) {c.yellow(f'[{preview}]')}: ").strip()
        if not raw:
            return default
        try:
            if raw.startswith("["):
                val = json.loads(raw)
                if isinstance(val, list):
                    return [elem_parser(x) for x in val]
            return [elem_parser(x.strip()) for x in raw.split(",") if x.strip()]
        except Exception:
            print(f"  {c.red('Invalid list input.')} Press Enter for default.")


def _to_data(obj: Any) -> Any:
    if isinstance(obj, BaseModel):
        return obj.model_dump()
    if isinstance(obj, list):
        return [_to_data(x) for x in obj]
    if isinstance(obj, dict):
        return {k: _to_data(v) for k, v in obj.items()}
    return obj


def collect_interactive_input(c: _Ansi) -> InpaintJobRequest:
    """Prompt the user interactively for InpaintJobRequest fields."""
    print(c.bold(c.cyan("=== @workspace/ai-inpaint — Interactive Runner ===")))
    data: dict[str, Any] = {}
    data['model_id'] = _prompt_str('model_id', 'propainter', c)
    data['frame_width'] = _prompt_number('frame_width', int, 1920, c, min_val=1e-06, max_val=None)
    data['frame_height'] = _prompt_number('frame_height', int, 1080, c, min_val=1e-06, max_val=None)
    data['total_frames'] = _prompt_number('total_frames', int, 10, c, min_val=1e-06, max_val=None)
    data['fps'] = _prompt_number('fps', int, 24, c, min_val=1e-06, max_val=None)
    item_regions: dict[str, Any] = {}
    item_regions['id'] = _prompt_str('regions[0].id', 'demo-001', c)
    item_regions['shape'] = _prompt_choice('regions[0].shape', ['bbox', 'polygon'], 'bbox', c)
    item_regions['bbox'] = {'x': 10, 'y': 10, 'width': 1920, 'height': 1080}
    item_regions['points'] = [{'x': 10, 'y': 10}]
    item_regions['feather_px'] = _prompt_number('regions[0].feather_px', int, 4, c, min_val=0.0, max_val=64.0)
    item_regions['start_frame'] = _prompt_number('regions[0].start_frame', int, 0, c, min_val=0.0, max_val=None)
    item_regions['end_frame'] = _prompt_number('regions[0].end_frame', int, 10, c, min_val=0.0, max_val=None)
    data['regions'] = [item_regions]
    data['temporal_window'] = _prompt_number('temporal_window', int, 10, c, min_val=8.0, max_val=120.0)
    data['temporal_overlap'] = _prompt_number('temporal_overlap', int, 8, c, min_val=0.0, max_val=32.0)
    return InpaintJobRequest.model_validate(data)


def run_demo() -> Any:
    """Execute plan_inpaint_job with built-in sample input."""
    req = InpaintJobRequest.model_validate(SAMPLE_INPUT)
    return _to_data(plan_inpaint_job(req))


def format_report(data: Any, elapsed_ms: float, c: _Ansi) -> str:
    """Format output for terminal display."""
    passed = data.get("passed", True) if isinstance(data, dict) else True
    badge = c.green("[PASSED]") if passed else c.red("[FAILED]")
    lines = [
        "",
        c.bold(c.cyan("=== @workspace/ai-inpaint Report ===")),
        f"{c.dim('Status  :')} {badge}",
        f"{c.dim('Elapsed :')} {elapsed_ms:.2f}ms",
        c.dim("Output  :"),
        json.dumps(data, indent=2, default=str),
    ]
    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Run @workspace/ai-inpaint interactively or in demo mode.")
    p.add_argument("--demo", action="store_true", help="Run with built-in sample input.")
    p.add_argument("--health", action="store_true", help="Print package health/capability status.")
    p.add_argument("--input-json", help="JSON string or @file.json matching InpaintJobRequest.")
    p.add_argument("--json", action="store_true", help="Output result as JSON.")
    p.add_argument("--no-color", action="store_true", help="Disable ANSI colors.")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    c = _Ansi(_use_color(args.no_color, args.json))
    try:
        if args.health:
            t0 = time.perf_counter(); res = _to_data(get_health())
        elif args.demo:
            t0 = time.perf_counter()
            res = run_demo()
        elif args.input_json:
            raw = Path(args.input_json[1:]).read_text(encoding="utf-8") if args.input_json.startswith("@") else args.input_json
            req = InpaintJobRequest.model_validate_json(raw)
            t0 = time.perf_counter()
            res = _to_data(plan_inpaint_job(req))
        else:
            req = collect_interactive_input(c)
            t0 = time.perf_counter()
            res = _to_data(plan_inpaint_job(req))
    except (KeyboardInterrupt, EOFError):
        print(f"\n{c.yellow('Cancelled by user.')}")
        return 130
    except Exception as exc:
        if args.json:
            print(json.dumps({"error": str(exc)}, indent=2))
        else:
            print(f"\n{c.red('[ERROR]')} {exc}")
        return 1
    except Exception as exc:
        if args.json:
            print(json.dumps({"error": str(exc)}, indent=2))
        else:
            print(f"\n{c.red('[ERROR]')} {exc}")
        return 1

    elapsed = (time.perf_counter() - t0) * 1000
    print(json.dumps(res, indent=2, default=str) if args.json else format_report(res, elapsed, c))
    if isinstance(res, dict) and res.get("passed") is False:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
