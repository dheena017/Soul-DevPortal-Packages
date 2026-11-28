"""Interactive, demo, and CLI runner for @workspace/ai-agents."""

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
    EnhancePromptRequest,
    PromptTaskType,
    enhance_prompt,
    get_capabilities,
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


def collect_interactive_input(c: _Ansi) -> EnhancePromptRequest:
    print(c.bold(c.cyan("=== @workspace/ai-agents — Prompt Enhancer ===")))
    prompt = input(f"{c.cyan('Prompt')} {c.yellow('[A futuristic city at sunset]')}: ").strip() or "A futuristic city at sunset"
    choices = [t.value for t in PromptTaskType]
    while True:
        raw = input(f"{c.cyan('Task type')} ({'/'.join(choices)}) {c.yellow('[video_prompt]')}: ").strip().lower() or "video_prompt"
        if raw in choices:
            task = PromptTaskType(raw)
            break
        print(f"  Choose one of: {', '.join(choices)}")
    tone = input(f"{c.cyan('Tone')} {c.yellow('[cinematic]')}: ").strip() or "cinematic"
    return EnhancePromptRequest(prompt=prompt, task_type=task, tone=tone)


def run_demo() -> dict[str, Any]:
    req = EnhancePromptRequest(prompt="A neon cyberpunk street in the rain", task_type=PromptTaskType.VIDEO_PROMPT, tone="cinematic", target_duration_sec=10)
    return enhance_prompt(req).model_dump()


def format_report(data: dict[str, Any], elapsed_ms: float, c: _Ansi) -> str:
    return "\n".join([
        "",
        c.bold(c.cyan("=== AI Agents Prompt Report ===")),
        f"{c.dim('Status   :')} {c.green('[OK]')}",
        f"{c.dim('Task     :')} {data.get('task_type')}",
        f"{c.dim('Original :')} {data.get('original_prompt')}",
        f"{c.dim('Enhanced :')} {data.get('enhanced_prompt')}",
        f"{c.dim('Elapsed  :')} {elapsed_ms:.2f}ms",
    ])


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Run @workspace/ai-agents prompt enhancer.")
    p.add_argument("--demo", action="store_true", help="Run built-in prompt enhancement demo.")
    p.add_argument("--health", action="store_true", help="Print capability report.")
    p.add_argument("--prompt", help="Prompt text.")
    p.add_argument("--task-type", default="video_prompt", choices=[t.value for t in PromptTaskType])
    p.add_argument("--tone", default="cinematic")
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
            res = enhance_prompt(EnhancePromptRequest.model_validate_json(raw)).model_dump()
        elif args.prompt:
            res = enhance_prompt(EnhancePromptRequest(prompt=args.prompt, task_type=PromptTaskType(args.task_type), tone=args.tone)).model_dump()
        else:
            res = enhance_prompt(collect_interactive_input(c)).model_dump()
    except (KeyboardInterrupt, EOFError):
        print(f"\n{c.yellow('Cancelled by user.')}")
        return 130

    elapsed = (time.perf_counter() - t0) * 1000
    print(json.dumps(res, indent=2, default=str) if args.json else format_report(res, elapsed, c))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
