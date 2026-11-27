"""Isolated internal unit tests for viewer-3d."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import list_format_capabilities, plan_format_conversion, plan_lod_chain
from internal.models import ConversionRequest, MeshFormat, MeshStats


def test_conversion_plan() -> None:
    caps = list_format_capabilities()
    assert len(caps) == 7

    plan = plan_format_conversion(
        ConversionRequest(source_format=MeshFormat.GLB, target_format=MeshFormat.STL, draco_compress=True)
    )
    assert len(plan.lossy_warnings) == 3
    assert "export_stl" in plan.pipeline_steps


def test_lod_plan() -> None:
    lod = plan_lod_chain(MeshStats(triangle_count=100000, vertex_count=60000, texture_memory_mb=8.0))
    assert len(lod.levels) == 4
    assert lod.levels[0].target_triangles == 100000
    assert lod.levels[1].target_triangles == 50000
    assert lod.levels[3].estimated_glb_mb < lod.levels[0].estimated_glb_mb


if __name__ == "__main__":
    test_conversion_plan()
    test_lod_plan()
    print("OK internal: viewer-3d")
