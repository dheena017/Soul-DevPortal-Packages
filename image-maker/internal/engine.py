"""Core internal engine for image-maker."""

from html import escape
from typing import Any, Dict, List
from .models import CanvasComposition, ComfyWorkflowSpec, GenerationPrompt


def build_comfyui_workflow(prompt: GenerationPrompt) -> ComfyWorkflowSpec:
    """Build a ComfyUI API node graph for FLUX.1 or SDXL image generation."""
    warnings: List[str] = []
    if prompt.width % 8 != 0 or prompt.height % 8 != 0:
        raise ValueError("Generation width and height must be multiples of 8")
    if prompt.model_preset == "flux1-schnell" and prompt.steps > 8:
        warnings.append("flux1-schnell is distilled for 1-4 steps; >8 steps is unnecessary")
    if prompt.width * prompt.height > 1024 * 1024 and prompt.model_preset == "sdxl-base":
        warnings.append("Resolution exceeds native 1024x1024 SDXL training size")

    ckpt_map = {
        "flux1-dev": "flux1-dev.safetensors",
        "flux1-schnell": "flux1-schnell.safetensors",
        "sdxl-base": "sd_xl_base_1.0.safetensors",
    }

    graph: Dict[str, Any] = {
        "1": {"class_type": "CheckpointLoaderSimple", "inputs": {"ckpt_name": ckpt_map[prompt.model_preset]}},
        "2": {"class_type": "EmptyLatentImage", "inputs": {"width": prompt.width, "height": prompt.height, "batch_size": 1}},
        "3": {"class_type": "CLIPTextEncode", "inputs": {"text": prompt.positive, "clip": ["1", 1]}},
        "4": {"class_type": "CLIPTextEncode", "inputs": {"text": prompt.negative, "clip": ["1", 1]}},
        "5": {
            "class_type": "KSampler",
            "inputs": {
                "seed": prompt.seed,
                "steps": prompt.steps,
                "cfg": prompt.cfg_scale,
                "sampler_name": prompt.sampler,
                "scheduler": prompt.scheduler,
                "denoise": 1.0,
                "model": ["1", 0],
                "positive": ["3", 0],
                "negative": ["4", 0],
                "latent_image": ["2", 0],
            },
        },
        "6": {"class_type": "VAEDecode", "inputs": {"samples": ["5", 0], "vae": ["1", 2]}},
        "7": {"class_type": "SaveImage", "inputs": {"filename_prefix": "soul_gen", "images": ["6", 0]}},
    }

    base_vram = 12.0 if prompt.model_preset.startswith("flux1") else 6.5
    pixel_factor = (prompt.width * prompt.height) / (1024 * 1024)
    est_vram = round(base_vram + 1.5 * pixel_factor, 2)

    return ComfyWorkflowSpec(
        model_preset=prompt.model_preset,
        prompt_graph=graph,
        estimated_vram_gb=est_vram,
        warnings=warnings,
    )


def render_canvas_svg(comp: CanvasComposition) -> str:
    """Compose a layered CanvasComposition into a standalone SVG string."""
    parts: List[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{comp.width}" height="{comp.height}" viewBox="0 0 {comp.width} {comp.height}">',
        f'  <rect width="100%" height="100%" fill="{escape(comp.background, quote=True)}"/>',
    ]
    for layer in comp.layers:
        if layer.kind == "rect":
            parts.append(
                f'  <rect id="{escape(layer.id, quote=True)}" x="{layer.x}" y="{layer.y}" '
                f'width="{layer.width}" height="{layer.height}" fill="{escape(layer.fill, quote=True)}"/>'
            )
        elif layer.kind == "text":
            parts.append(
                f'  <text id="{escape(layer.id, quote=True)}" x="{layer.x}" y="{layer.y}" '
                f'fill="{escape(layer.fill, quote=True)}" font-family="sans-serif" font-size="24">{escape(layer.content)}</text>'
            )
        elif layer.kind == "image":
            parts.append(
                f'  <image id="{escape(layer.id, quote=True)}" x="{layer.x}" y="{layer.y}" '
                f'width="{layer.width}" height="{layer.height}" href="{escape(layer.content, quote=True)}"/>'
            )
    parts.append("</svg>")
    return "\n".join(parts)
