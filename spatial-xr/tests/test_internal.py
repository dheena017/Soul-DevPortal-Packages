"""Isolated internal unit tests for spatial-xr."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import (
    euler_to_quaternion,
    project_point_to_viewport,
    quaternion_to_euler,
    raycast_plane,
)
from internal.models import (
    EulerAnglesDeg,
    HitTestRay,
    PlaneTarget,
    ProjectPointRequest,
    Vec3,
)


def test_euler_quaternion_roundtrip() -> None:
    euler = EulerAnglesDeg(roll=15.0, pitch=30.0, yaw=45.0)
    q = euler_to_quaternion(euler)
    back = quaternion_to_euler(q)
    assert abs(back.roll - 15.0) < 1e-4
    assert abs(back.pitch - 30.0) < 1e-4
    assert abs(back.yaw - 45.0) < 1e-4


def test_raycast_plane() -> None:
    ray = HitTestRay(origin=Vec3(x=0, y=2, z=0), direction=Vec3(x=0, y=-1, z=0))
    plane = PlaneTarget(point=Vec3(x=0, y=0, z=0), normal=Vec3(x=0, y=1, z=0))
    res = raycast_plane(ray, plane)
    assert res.hit is True
    assert res.distance == 2.0
    assert res.hit_point == Vec3(x=0, y=0, z=0)


def test_project_point() -> None:
    res = project_point_to_viewport(
        ProjectPointRequest(point_world=Vec3(x=0, y=0, z=-5), viewport_width=1920, viewport_height=1080)
    )
    assert res.visible is True
    assert res.pixel_x == 960.0
    assert res.pixel_y == 540.0


if __name__ == "__main__":
    test_euler_quaternion_roundtrip()
    test_raycast_plane()
    test_project_point()
    print("OK internal: spatial-xr")
