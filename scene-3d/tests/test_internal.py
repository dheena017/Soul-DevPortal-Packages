"""Isolated internal unit tests for scene-3d."""

import math
import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import compose_trs_matrix, compute_world_bounds, euler_to_quaternion
from internal.models import SceneNode, Transform3D, Vec3


def test_quaternion_and_trs() -> None:
    q = euler_to_quaternion(Vec3(x=0.0, y=90.0, z=0.0))
    assert abs(q.y - math.sqrt(0.5)) < 1e-4
    assert abs(q.w - math.sqrt(0.5)) < 1e-4

    trs = compose_trs_matrix(Transform3D(position=Vec3(x=3.0, y=4.0, z=5.0)))
    assert trs.matrix_4x4[0][3] == 3.0
    assert trs.matrix_4x4[1][3] == 4.0
    assert trs.matrix_4x4[2][3] == 5.0


def test_scene_hierarchy_bounds() -> None:
    nodes = [
        SceneNode(id="root", name="Root", transform=Transform3D(position=Vec3(x=10.0, y=0.0, z=0.0))),
        SceneNode(id="child", name="Child", parent_id="root", transform=Transform3D(position=Vec3(x=2.0, y=0.0, z=0.0))),
    ]
    summary = compute_world_bounds(nodes)
    assert summary.node_count == 2
    assert summary.max_depth == 2
    assert summary.world_bounds.max_corner.x == 12.5


if __name__ == "__main__":
    test_quaternion_and_trs()
    test_scene_hierarchy_bounds()
    print("OK internal: scene-3d")
