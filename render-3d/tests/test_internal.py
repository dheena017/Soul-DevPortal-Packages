"""Isolated internal unit tests for render-3d."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import build_render_job, list_render_presets
from internal.models import RenderEngine, RenderPresetRequest


def test_render_job_builder() -> None:
    presets = list_render_presets()
    assert "cycles_final_4k" in presets

    req = RenderPresetRequest(
        blend_file="hero_shot.blend",
        engine=RenderEngine.CYCLES,
        frame_start=1,
        frame_end=10,
        samples=128,
    )
    job = build_render_job(req)
    assert job.total_frames == 10
    assert "-E" in job.cli_args and "CYCLES" in job.cli_args
    assert "-a" in job.cli_args
    assert job.estimated_total_seconds == round(job.estimated_seconds_per_frame * 10, 2)


if __name__ == "__main__":
    test_render_job_builder()
    print("OK internal: render-3d")
