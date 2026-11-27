"""Core GLTF/GLB/OBJ/USDZ format capability matrix and LOD planner for viewer-3d."""

from typing import Dict, List

from .models import (
    ConversionPlan,
    ConversionRequest,
    FormatCapability,
    LODLevel,
    LODPlanResult,
    MeshFormat,
    MeshStats,
)

FORMAT_CAPABILITIES: Dict[MeshFormat, FormatCapability] = {
    MeshFormat.GLB: FormatCapability(
        format=MeshFormat.GLB, supports_pbr_materials=True, supports_animation=True,
        supports_draco=True, web_native=True, ar_quicklook_compatible=False,
    ),
    MeshFormat.GLTF: FormatCapability(
        format=MeshFormat.GLTF, supports_pbr_materials=True, supports_animation=True,
        supports_draco=True, web_native=True, ar_quicklook_compatible=False,
    ),
    MeshFormat.USDZ: FormatCapability(
        format=MeshFormat.USDZ, supports_pbr_materials=True, supports_animation=True,
        supports_draco=False, web_native=False, ar_quicklook_compatible=True,
    ),
    MeshFormat.FBX: FormatCapability(
        format=MeshFormat.FBX, supports_pbr_materials=True, supports_animation=True,
        supports_draco=False, web_native=False, ar_quicklook_compatible=False,
    ),
    MeshFormat.OBJ: FormatCapability(
        format=MeshFormat.OBJ, supports_pbr_materials=False, supports_animation=False,
        supports_draco=False, web_native=False, ar_quicklook_compatible=False,
    ),
    MeshFormat.STL: FormatCapability(
        format=MeshFormat.STL, supports_pbr_materials=False, supports_animation=False,
        supports_draco=False, web_native=False, ar_quicklook_compatible=False,
    ),
    MeshFormat.PLY: FormatCapability(
        format=MeshFormat.PLY, supports_pbr_materials=False, supports_animation=False,
        supports_draco=False, web_native=False, ar_quicklook_compatible=False,
    ),
}


def list_format_capabilities() -> List[FormatCapability]:
    return list(FORMAT_CAPABILITIES.values())


def plan_format_conversion(req: ConversionRequest) -> ConversionPlan:
    """Plan mesh conversion between 3D formats with lossy capability warnings."""
    src_cap = FORMAT_CAPABILITIES[req.source_format]
    dst_cap = FORMAT_CAPABILITIES[req.target_format]
    warnings: List[str] = []
    steps: List[str] = [f"load_{req.source_format.value}"]

    if src_cap.supports_pbr_materials and not dst_cap.supports_pbr_materials:
        warnings.append(f"Target '{req.target_format.value}' drops PBR materials and textures.")
    if src_cap.supports_animation and not dst_cap.supports_animation:
        warnings.append(f"Target '{req.target_format.value}' does not support skeletal/keyframe animations.")
    if req.draco_compress and not dst_cap.supports_draco:
        warnings.append(f"Draco compression is only supported for GLTF/GLB; skipped for '{req.target_format.value}'.")

    if req.target_format in (MeshFormat.GLB, MeshFormat.GLTF):
        if req.embed_textures and req.target_format == MeshFormat.GLB:
            steps.append("pack_textures_binary")
        if req.draco_compress:
            steps.append("draco_mesh_compression")
        backend = "pygltflib+trimesh"
    elif req.source_format == MeshFormat.FBX or req.target_format == MeshFormat.USDZ:
        backend = "pyassimp+usd_from_gltf"
    else:
        backend = "trimesh"

    steps.append(f"export_{req.target_format.value}")
    return ConversionPlan(
        source_format=req.source_format,
        target_format=req.target_format,
        pipeline_steps=steps,
        lossy_warnings=warnings,
        recommended_backend=backend,
    )


def plan_lod_chain(stats: MeshStats, ratios: List[float] | None = None) -> LODPlanResult:
    """Compute progressive LOD decimation targets and estimated GLB payload sizes."""
    ratios = ratios or [1.0, 0.5, 0.25, 0.1]
    coverages = [0.5, 0.25, 0.1, 0.02]
    levels: List[LODLevel] = []

    for idx, ratio in enumerate(ratios):
        r = max(0.02, min(1.0, ratio))
        tris = max(4, int(round(stats.triangle_count * r)))
        verts = max(4, int(round(stats.vertex_count * r)))
        # Rough GLB geometry footprint: ~36 bytes/vertex + ~12 bytes/triangle + scaled texture share
        geom_mb = ((verts * 36) + (tris * 12)) / (1024 * 1024)
        tex_mb = stats.texture_memory_mb * (1.0 if idx == 0 else max(0.25, r))
        cov = coverages[idx] if idx < len(coverages) else round(0.02 / (idx + 1), 3)
        levels.append(
            LODLevel(
                level=idx,
                ratio=round(r, 3),
                target_triangles=tris,
                target_vertices=verts,
                min_screen_coverage=cov,
                estimated_glb_mb=round(geom_mb + tex_mb, 3),
            )
        )

    return LODPlanResult(source_triangles=stats.triangle_count, levels=levels)
