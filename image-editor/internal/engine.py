"""Core internal engine for image-editor."""

from typing import List
from .models import TransformPipeline, TransformPlan


def plan_image_transforms(pipeline: TransformPipeline) -> TransformPlan:
    """Validate crop/resize/rotate/filter pipeline and emit pyvips + FFmpeg transform plans."""
    errors: List[str] = []
    vips_ops: List[str] = []
    vf_chain: List[str] = []

    cur_w = pipeline.source_width
    cur_h = pipeline.source_height

    if pipeline.crop is not None:
        c = pipeline.crop
        if c.x + c.width > cur_w or c.y + c.height > cur_h:
            errors.append(
                f"Crop ({c.x},{c.y} {c.width}x{c.height}) exceeds source bounds {cur_w}x{cur_h}"
            )
        else:
            cur_w, cur_h = c.width, c.height
            vips_ops.append(f"crop({c.x}, {c.y}, {c.width}, {c.height})")
            vf_chain.append(f"crop={c.width}:{c.height}:{c.x}:{c.y}")

    if pipeline.resize is not None:
        r = pipeline.resize
        if r.mode == "exact":
            cur_w, cur_h = r.width, r.height
        elif r.mode == "fit":
            scale = min(r.width / cur_w, r.height / cur_h)
            cur_w = max(1, int(round(cur_w * scale)))
            cur_h = max(1, int(round(cur_h * scale)))
        elif r.mode == "fill":
            cur_w, cur_h = r.width, r.height
        vips_ops.append(f"thumbnail_image({cur_w}, height={cur_h})")
        vf_chain.append(f"scale={cur_w}:{cur_h}:flags=lanczos")

    rf = pipeline.rotate_flip
    if rf.angle_deg in (90, 270):
        cur_w, cur_h = cur_h, cur_w
    if rf.angle_deg != 0:
        vips_ops.append(f"rot('d{rf.angle_deg}')")
        if rf.angle_deg == 90:
            vf_chain.append("transpose=1")
        elif rf.angle_deg == 180:
            vf_chain.append("hflip,vflip")
        elif rf.angle_deg == 270:
            vf_chain.append("transpose=2")
    if rf.flip_h:
        vips_ops.append("flip('horizontal')")
        vf_chain.append("hflip")
    if rf.flip_v:
        vips_ops.append("flip('vertical')")
        vf_chain.append("vflip")

    flt = pipeline.filters
    if flt.brightness != 1.0 or flt.contrast != 1.0 or flt.saturation != 1.0:
        eq_bright = round(flt.brightness - 1.0, 3)
        vips_ops.append(f"linear({flt.contrast}, {eq_bright})")
        vf_chain.append(f"eq=brightness={eq_bright}:contrast={flt.contrast:.3f}:saturation={flt.saturation:.3f}")
    if flt.blur_sigma > 0:
        vips_ops.append(f"gaussblur({flt.blur_sigma})")
        vf_chain.append(f"gblur=sigma={flt.blur_sigma:.2f}")

    return TransformPlan(
        valid=len(errors) == 0,
        output_width=cur_w,
        output_height=cur_h,
        vips_ops=vips_ops,
        ffmpeg_vf=",".join(vf_chain) if vf_chain else "null",
        errors=errors,
    )
