"""Interactive, demo, and CLI runner for @workspace/ai-local."""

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

from external import VramFitRequest, check_vram_fit, get_capabilities, list_local_models  # noqa: E402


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
    def red(self, t: str) -> str: return self._c("91", t)
    def dim(self, t: str) -> str: return self._c("90", t)
    def bold(self, t: str) -> str: return self._c("1", t)


def _use_color(no_color: bool, as_json: bool) -> bool:
    return not (no_color or as_json or os.environ.get("NO_COLOR")) and sys.stdout.isatty()


def collect_interactive_input(c: _Ansi) -> VramFitRequest:
    print(c.bold(c.cyan("=== @workspace/ai-local — VRAM Fit Checker ===")))
    models = list_local_models()
    default_id = models[0].id if models else "llama-3.2-3b"
    model_id = input(f"{c.cyan('Model ID')} {c.yellow(f'[{default_id}]')}: ").strip() or default_id
    while True:
        raw = input(f"{c.cyan('Available VRAM (MB)')} {c.yellow('[8192]')}: ").strip() or "8192"
        try:
            vram = int(raw)
            if vram >= 0:
                break
        except ValueError:
            pass
        print("  Enter a non-negative integer.")
    return VramFitRequest(model_id=model_id, available_vram_mb=vram)


def run_demo() -> dict[str, Any]:
    models = list_local_models()
    model_id = models[0].id if models else "llama-3.2-3b"
    return check_vram_fit(model_id, 8192).model_dump()


def format_report(data: dict[str, Any], elapsed_ms: float, c: _Ansi) -> str:
    fits = data.get("fits", True)
    badge = c.green("[FITS]") if fits else c.red("[INSUFFICIENT VRAM]")
    return "\n".join([
        "",
        c.bold(c.cyan("=== AI Local VRAM Report ===")),
        f"{c.dim('Status   :')} {badge}",
        f"{c.dim('Details  :')} {json.dumps(data, default=str)}",
        f"{c.dim('Elapsed  :')} {elapsed_ms:.2f}ms",
    ])


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Check local model VRAM fit via @workspace/ai-local.")
    p.add_argument("--demo", action="store_true", help="Run built-in VRAM fit demo.")
    p.add_argument("--health", action="store_true", help="Print capability report.")
    p.add_argument("--model-id", help="Model ID.")
    p.add_argument("--vram-mb", type=int, default=8192, help="Available VRAM in MB.")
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
            req = VramFitRequest.model_validate_json(raw)
            res = check_vram_fit(req.model_id, req.available_vram_mb).model_dump()
        elif args.model_id:
            res = check_vram_fit(args.model_id, args.vram_mb).model_dump()
        else:
            req = collect_interactive_input(c)
            res = check_vram_fit(req.model_id, req.available_vram_mb).model_dump()
    except (KeyboardInterrupt, EOFError):
        print(f"\n{c.yellow('Cancelled by user.')}")
        return 130

    elapsed = (time.perf_counter() - t0) * 1000
    print(json.dumps(res, indent=2, default=str) if args.json else format_report(res, elapsed, c))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
