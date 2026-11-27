"""Isolated internal unit tests for image-maker."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import build_comfyui_workflow, render_canvas_svg
from internal.models import CanvasComposition, CanvasLayer, GenerationPrompt


def test_comfyui_workflow_and_svg() -> None:
    wf = build_comfyui_workflow(
        GenerationPrompt(positive="cyberpunk skyline at dusk", width=1024, height=1024, steps=4, model_preset="flux1-schnell")
    )
    assert "5" in wf.prompt_graph
    assert wf.prompt_graph["5"]["inputs"]["steps"] == 4
    assert wf.estimated_vram_gb > 10.0

    svg = render_canvas_svg(
        CanvasComposition(
            width=800,
            height=600,
            layers=[CanvasLayer(id="title", kind="text", x=40, y=80, width=200, height=40, content="Hello <World>")],
        )
    )
    assert "Hello &lt;World&gt;" in svg
    assert 'viewBox="0 0 800 600"' in svg


if __name__ == "__main__":
    test_comfyui_workflow_and_svg()
    print("OK internal: image-maker")
