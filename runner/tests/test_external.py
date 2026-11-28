"""External runner tests for @workspace/runner."""

from __future__ import annotations

import importlib.util
from pathlib import Path


def test_preview_runner() -> None:
    """Verify Preview/run_runner.py demo and health modes."""
    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_runner.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_runner", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    print("OK external: runner")
