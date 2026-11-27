"""Core 3D transform math (Euler->Quaternion, 4x4 TRS, hierarchy AABB) for scene-3d."""

import math
from typing import Dict, List

from .models import (
    BoundingBox3D,
    Quaternion,
    SceneGraphSummary,
    SceneNode,
    TRSMatrixResult,
    Transform3D,
    Vec3,
)


def euler_to_quaternion(euler_deg: Vec3) -> Quaternion:
    """Convert XYZ Euler angles (degrees) to a unit quaternion."""
    rx = math.radians(euler_deg.x) * 0.5
    ry = math.radians(euler_deg.y) * 0.5
    rz = math.radians(euler_deg.z) * 0.5

    cx, sx = math.cos(rx), math.sin(rx)
    cy, sy = math.cos(ry), math.sin(ry)
    cz, sz = math.cos(rz), math.sin(rz)

    w = cx * cy * cz + sx * sy * sz
    x = sx * cy * cz - cx * sy * sz
    y = cx * sy * cz + sx * cy * sz
    z = cx * cy * sz - sx * sy * cz

    norm = math.sqrt(x * x + y * y + z * z + w * w) or 1.0
    return Quaternion(
        x=round(x / norm, 6),
        y=round(y / norm, 6),
        z=round(z / norm, 6),
        w=round(w / norm, 6),
    )


def compose_trs_matrix(transform: Transform3D) -> TRSMatrixResult:
    """Compose a 4x4 row-major TRS matrix from position, Euler rotation, and scale."""
    q = euler_to_quaternion(transform.rotation_deg)
    xx, yy, zz = q.x * q.x, q.y * q.y, q.z * q.z
    xy, xz, yz = q.x * q.y, q.x * q.z, q.y * q.z
    wx, wy, wz = q.w * q.x, q.w * q.y, q.w * q.z

    sx, sy, sz = transform.scale.x, transform.scale.y, transform.scale.z
    tx, ty, tz = transform.position.x, transform.position.y, transform.position.z

    m = [
        [round((1.0 - 2.0 * (yy + zz)) * sx, 6), round((2.0 * (xy - wz)) * sy, 6), round((2.0 * (xz + wy)) * sz, 6), round(tx, 6)],
        [round((2.0 * (xy + wz)) * sx, 6), round((1.0 - 2.0 * (xx + zz)) * sy, 6), round((2.0 * (yz - wx)) * sz, 6), round(ty, 6)],
        [round((2.0 * (xz - wy)) * sx, 6), round((2.0 * (yz + wx)) * sy, 6), round((1.0 - 2.0 * (xx + yy)) * sz, 6), round(tz, 6)],
        [0.0, 0.0, 0.0, 1.0],
    ]
    return TRSMatrixResult(quaternion=q, matrix_4x4=m)


def _mat_mul(a: List[List[float]], b: List[List[float]]) -> List[List[float]]:
    out = [[0.0] * 4 for _ in range(4)]
    for i in range(4):
        for j in range(4):
            out[i][j] = sum(a[i][k] * b[k][j] for k in range(4))
    return out


def _transform_point(m: List[List[float]], p: Vec3) -> Vec3:
    return Vec3(
        x=m[0][0] * p.x + m[0][1] * p.y + m[0][2] * p.z + m[0][3],
        y=m[1][0] * p.x + m[1][1] * p.y + m[1][2] * p.z + m[1][3],
        z=m[2][0] * p.x + m[2][1] * p.y + m[2][2] * p.z + m[2][3],
    )


def compute_world_bounds(nodes: List[SceneNode]) -> SceneGraphSummary:
    """Evaluate parent-child world matrices and compute the merged world AABB."""
    if not nodes:
        zero = Vec3()
        return SceneGraphSummary(
            node_count=0,
            max_depth=0,
            world_bounds=BoundingBox3D(min_corner=zero, max_corner=zero, center=zero, size=zero),
        )

    by_id: Dict[str, SceneNode] = {n.id: n for n in nodes}
    world_mats: Dict[str, List[List[float]]] = {}
    depths: Dict[str, int] = {}

    def resolve(node_id: str, visiting: set[str]) -> tuple[List[List[float]], int]:
        if node_id in world_mats:
            return world_mats[node_id], depths[node_id]
        if node_id in visiting:
            raise ValueError(f"Cycle detected in scene graph at node '{node_id}'")
        visiting.add(node_id)
        node = by_id[node_id]
        local_m = compose_trs_matrix(node.transform).matrix_4x4
        if node.parent_id and node.parent_id in by_id:
            parent_m, parent_d = resolve(node.parent_id, visiting)
            world_m = _mat_mul(parent_m, local_m)
            depth = parent_d + 1
        else:
            world_m = local_m
            depth = 1
        visiting.remove(node_id)
        world_mats[node_id] = world_m
        depths[node_id] = depth
        return world_m, depth

    min_x = min_y = min_z = float("inf")
    max_x = max_y = max_z = float("-inf")
    max_depth = 0

    for n in nodes:
        wm, d = resolve(n.id, set())
        max_depth = max(max_depth, d)
        hx, hy, hz = n.local_half_extents.x, n.local_half_extents.y, n.local_half_extents.z
        for sx in (-hx, hx):
            for sy in (-hy, hy):
                for sz in (-hz, hz):
                    wp = _transform_point(wm, Vec3(x=sx, y=sy, z=sz))
                    min_x, max_x = min(min_x, wp.x), max(max_x, wp.x)
                    min_y, max_y = min(min_y, wp.y), max(max_y, wp.y)
                    min_z, max_z = min(min_z, wp.z), max(max_z, wp.z)

    min_c = Vec3(x=round(min_x, 4), y=round(min_y, 4), z=round(min_z, 4))
    max_c = Vec3(x=round(max_x, 4), y=round(max_y, 4), z=round(max_z, 4))
    center = Vec3(
        x=round((min_c.x + max_c.x) * 0.5, 4),
        y=round((min_c.y + max_c.y) * 0.5, 4),
        z=round((min_c.z + max_c.z) * 0.5, 4),
    )
    size = Vec3(
        x=round(max_c.x - min_c.x, 4),
        y=round(max_c.y - min_c.y, 4),
        z=round(max_c.z - min_c.z, 4),
    )

    return SceneGraphSummary(
        node_count=len(nodes),
        max_depth=max_depth,
        world_bounds=BoundingBox3D(min_corner=min_c, max_corner=max_c, center=center, size=size),
    )
