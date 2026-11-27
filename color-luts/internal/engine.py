"""Core internal engine for color-luts."""

from typing import List, Tuple
from .models import ColorFilterResult, ColorGradeConfig, CubeLUTMetadata


def _parse_triplet(parts: List[str]) -> Tuple[float, float, float]:
    if len(parts) != 3:
        raise ValueError(f"Expected 3 float values, got {len(parts)}")
    return (float(parts[0]), float(parts[1]), float(parts[2]))


def parse_cube_lut(content: str) -> CubeLUTMetadata:
    """Parse an Adobe .cube 3D LUT file header and validate its RGB table."""
    title = ""
    lut_size = 0
    domain_min: Tuple[float, float, float] = (0.0, 0.0, 0.0)
    domain_max: Tuple[float, float, float] = (1.0, 1.0, 1.0)
    entries: List[Tuple[float, float, float]] = []
    errors: List[str] = []

    for lineno, raw in enumerate(content.splitlines(), start=1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split()
        kw = parts[0].upper()

        if kw == "TITLE":
            title = line[len(parts[0]):].strip().strip('"')
        elif kw == "LUT_3D_SIZE":
            try:
                lut_size = int(parts[1])
                if lut_size < 2 or lut_size > 256:
                    errors.append(f"Line {lineno}: LUT_3D_SIZE {lut_size} out of range [2, 256]")
            except (IndexError, ValueError):
                errors.append(f"Line {lineno}: invalid LUT_3D_SIZE")
        elif kw == "LUT_1D_SIZE":
            errors.append(f"Line {lineno}: 1D LUTs are not supported; expected LUT_3D_SIZE")
        elif kw == "DOMAIN_MIN":
            try:
                domain_min = _parse_triplet(parts[1:])
            except ValueError as exc:
                errors.append(f"Line {lineno}: invalid DOMAIN_MIN ({exc})")
        elif kw == "DOMAIN_MAX":
            try:
                domain_max = _parse_triplet(parts[1:])
            except ValueError as exc:
                errors.append(f"Line {lineno}: invalid DOMAIN_MAX ({exc})")
        else:
            try:
                entries.append(_parse_triplet(parts))
            except ValueError as exc:
                errors.append(f"Line {lineno}: invalid LUT entry ({exc})")

    if lut_size == 0:
        errors.append("Missing LUT_3D_SIZE header")
    expected = lut_size ** 3 if lut_size > 0 else 0
    if expected > 0 and len(entries) != expected:
        errors.append(f"Expected {expected} LUT entries for size {lut_size}, found {len(entries)}")

    return CubeLUTMetadata(
        valid=len(errors) == 0,
        title=title,
        lut_3d_size=lut_size,
        domain_min=domain_min,
        domain_max=domain_max,
        entry_count=len(entries),
        expected_entries=expected,
        errors=errors,
    )


def build_color_grade_filter(cfg: ColorGradeConfig) -> ColorFilterResult:
    """Build FFmpeg eq/lut3d/tonemap filter chain and Three.js shader uniforms."""
    # Map exposure stops roughly into eq brightness [-1, 1]
    brightness = round(max(-1.0, min(1.0, cfg.exposure / 3.0)), 4)
    chain: List[str] = [
        f"eq=brightness={brightness}:contrast={cfg.contrast:.3f}:saturation={cfg.saturation:.3f}:gamma={cfg.gamma:.3f}"
    ]
    if cfg.lut_path:
        safe_path = cfg.lut_path.replace("'", "\\'")
        chain.append(f"lut3d=file='{safe_path}'")
    if cfg.tone_map != "none":
        chain.append(f"tonemap={cfg.tone_map}")

    uniforms = {
        "u_exposure": cfg.exposure,
        "u_contrast": cfg.contrast,
        "u_saturation": cfg.saturation,
        "u_gamma": cfg.gamma,
        "u_toneMapMode": cfg.tone_map,
        "u_hasLut": cfg.lut_path is not None,
    }
    return ColorFilterResult(ffmpeg_filter=",".join(chain), threejs_uniforms=uniforms)
