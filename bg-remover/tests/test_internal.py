"""Isolated internal unit tests for bg-remover."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import analyze_alpha_mask, plan_background_removal
from internal.models import MattingConfig


def test_plan_and_mask_metrics() -> None:
    plan = plan_background_removal(MattingConfig(model="modnet", alpha_matting=True), 1920, 1080)
    assert plan.valid, plan.errors
    assert plan.input_size == (512, 512)
    assert plan.expected_memory_mb > 26.0

    bad = plan_background_removal(MattingConfig(foreground_threshold=10, background_threshold=200), 800, 600)
    assert not bad.valid

    metrics = analyze_alpha_mask(
        [
            [0, 0, 0, 0],
            [0, 255, 255, 0],
            [0, 255, 0, 0],
        ],
        threshold=128,
    )
    assert metrics.foreground_pixels == 3
    assert metrics.bounding_box == (1, 1, 2, 2)


if __name__ == "__main__":
    test_plan_and_mask_metrics()
    print("OK internal: bg-remover")
