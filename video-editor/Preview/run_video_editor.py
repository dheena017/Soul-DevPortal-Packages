"""Interactive, demo, and CLI runner for @workspace/video-editor."""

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

from external import (  # noqa: E402
    ClipItem,
    TimelineEDL,
    TrackSpec,
    build_ffmpeg_trim_concat,
    parse_timecode,
    validate_edl,
)

SAMPLE_INPUT: dict[str, Any] = {
    "fps": 30.0,
    "tracks": [{"id": "v1", "kind": "video"}],
    "clips": [
        {
            "id": "c1",
            "source": "in.mp4",
            "track_id": "v1",
            "in_sec": 0.0,
            "out_sec": 5.0,
            "timeline_start_sec": 0.0,
            "speed": 1.0,
        }
    ],
    "output_path": "final.mp4",
}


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
        raw = input(f"{c.cyan(label)} ({opts}) {c.yellow(f'[{default}]')}: ").strip().lower() or default
        if raw in choices:
            return raw
        print(f"  {c.red('Invalid choice.')} Choose one of: {opts}")


def _prompt_float(
    label: str,
    default: float,
    c: _Ansi,
    min_val: float | None = None,
    max_val: float | None = None,
) -> float:
    while True:
        raw = input(f"{c.cyan(label)} {c.yellow(f'[{default}]')}: ").strip()
        if not raw:
            return default
        try:
            val = float(raw)
            if min_val is not None and val < min_val:
                print(f"  {c.red('Value must be >=')} {min_val}.")
                continue
            if max_val is not None and val > max_val:
                print(f"  {c.red('Value must be <=')} {max_val}.")
                continue
            return val
        except ValueError:
            print(f"  {c.red('Please enter a valid number.')}")


def _to_data(obj: Any) -> Any:
    if isinstance(obj, BaseModel):
        return obj.model_dump()
    if isinstance(obj, list):
        return [_to_data(x) for x in obj]
    if isinstance(obj, dict):
        return {k: _to_data(v) for k, v in obj.items()}
    return obj


def collect_and_run_interactive(c: _Ansi) -> tuple[dict[str, Any], float]:
    print(c.bold(c.cyan("=== @workspace/video-editor — Interactive Runner ===")))
    action = _prompt_choice("Action", ["build_ffmpeg", "validate", "timecode"], "build_ffmpeg", c)

    if action == "timecode":
        tc = _prompt_str("Timecode (HH:MM:SS:FF)", "00:00:10:15", c)
        fps = _prompt_float("FPS (1-240)", 30.0, c, min_val=0.001, max_val=240.0)
        t0 = time.perf_counter()
        secs = parse_timecode(tc, fps=fps)
        return ({"timecode": tc, "fps": fps, "seconds": secs, "frames": round(secs * fps)}, (time.perf_counter() - t0) * 1000)

    fps = _prompt_float("FPS (1-240)", 30.0, c, min_val=0.001, max_val=240.0)
    track_id = _prompt_str("Track ID", "v1", c)
    track_kind = _prompt_choice("Track kind", ["video", "audio"], "video", c)
    clip_id = _prompt_str("Clip ID", "c1", c)
    source = _prompt_str("Source media path", "in.mp4", c)
    in_sec = _prompt_float("Clip in (sec)", 0.0, c, min_val=0.0)
    out_sec = _prompt_float("Clip out (sec)", max(5.0, in_sec + 1.0), c, min_val=in_sec + 0.01)
    timeline_start = _prompt_float("Timeline start (sec)", 0.0, c, min_val=0.0)
    speed = _prompt_float("Playback speed (0.1-16)", 1.0, c, min_val=0.01, max_val=16.0)
    output_path = _prompt_str("Output path", "final.mp4", c) if action == "build_ffmpeg" else "final.mp4"

    t0 = time.perf_counter()
    edl = TimelineEDL(
        fps=fps,
        tracks=[TrackSpec(id=track_id, kind=track_kind)],  # type: ignore[arg-type]
        clips=[
            ClipItem(
                id=clip_id,
                source=source,
                track_id=track_id,
                in_sec=in_sec,
                out_sec=out_sec,
                timeline_start_sec=timeline_start,
                speed=speed,
            )
        ],
    )
    validation = validate_edl(edl)
    res: dict[str, Any] = {"validation": _to_data(validation)}
    if action == "build_ffmpeg" and validation.valid:
        res["ffmpeg"] = _to_data(build_ffmpeg_trim_concat(edl, output_path=output_path))
    return res, (time.perf_counter() - t0) * 1000


def run_demo() -> dict[str, Any]:
    edl = TimelineEDL.model_validate(SAMPLE_INPUT)
    validation = validate_edl(edl)
    ffmpeg = build_ffmpeg_trim_concat(edl, output_path=SAMPLE_INPUT["output_path"])
    return {"validation": _to_data(validation), "ffmpeg": _to_data(ffmpeg)}


def format_report(data: Any, elapsed_ms: float, c: _Ansi) -> str:
    valid = data.get("validation", {}).get("valid", True) if isinstance(data, dict) else True
    badge = c.green("[PASSED]") if valid else c.red("[FAILED]")
    return "\n".join([
        "",
        c.bold(c.cyan("=== @workspace/video-editor Report ===")),
        f"{c.dim('Status  :')} {badge}",
        f"{c.dim('Elapsed :')} {elapsed_ms:.2f}ms",
        c.dim("Output  :"),
        json.dumps(data, indent=2, default=str),
    ])


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Run @workspace/video-editor interactively or in demo mode.")
    p.add_argument("--demo", action="store_true", help="Run with built-in sample EDL.")
    p.add_argument("--health", action="store_true", help="Print package status.")
    p.add_argument("--input-json", help="JSON string or @file.json matching TimelineEDL.")
    p.add_argument("--json", action="store_true", help="Output result as JSON.")
    p.add_argument("--no-color", action="store_true", help="Disable ANSI colors.")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    c = _Ansi(_use_color(args.no_color, args.json))
    try:
        if args.health:
            t0 = time.perf_counter()
            res: Any = {"package": "video-editor", "status": "ok"}
            elapsed = (time.perf_counter() - t0) * 1000
        elif args.demo:
            t0 = time.perf_counter()
            res = run_demo()
            elapsed = (time.perf_counter() - t0) * 1000
        elif args.input_json:
            t0 = time.perf_counter()
            raw = Path(args.input_json[1:]).read_text(encoding="utf-8") if args.input_json.startswith("@") else args.input_json
            edl = TimelineEDL.model_validate_json(raw)
            res = _to_data(validate_edl(edl))
            elapsed = (time.perf_counter() - t0) * 1000
        else:
            res, elapsed = collect_and_run_interactive(c)
    except (KeyboardInterrupt, EOFError):
        print(f"\n{c.yellow('Cancelled by user.')}")
        return 130
    except Exception as exc:
        if args.json:
            print(json.dumps({"error": str(exc)}, indent=2))
        else:
            print(f"\n{c.red('[ERROR]')} {exc}")
        return 1

    print(json.dumps(res, indent=2, default=str) if args.json else format_report(res, elapsed, c))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
