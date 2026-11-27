"""Isolated internal unit tests for physics-3d."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import raycast_spheres, simulate_3d_step
from internal.models import Ray3D, RigidBody3D, Sim3DRequest, Vec3


def test_sphere_ground_bounce_and_collision() -> None:
    b1 = RigidBody3D(id="s1", position=Vec3(x=0.0, y=0.9, z=0.0), velocity=Vec3(x=0, y=-5, z=0), radius=1.0)
    b2 = RigidBody3D(id="s2", position=Vec3(x=1.5, y=1.0, z=0.0), velocity=Vec3(x=-2, y=0, z=0), radius=1.0)
    res = simulate_3d_step(Sim3DRequest(bodies=[b1, b2], dt=0.05))
    assert ("s1", "s2") in res.contacts
    assert res.bodies[0].velocity.y > 0.0
    assert res.kinetic_energy > 0.0


def test_raycast_hit_and_miss() -> None:
    target = RigidBody3D(id="orb", position=Vec3(x=0.0, y=0.0, z=-10.0), radius=2.0)
    hit = raycast_spheres(
        Ray3D(origin=Vec3(x=0.0, y=0.0, z=0.0), direction=Vec3(x=0.0, y=0.0, z=-1.0)),
        [target],
    )
    assert hit is not None
    assert hit.body_id == "orb"
    assert hit.distance == 8.0

    miss = raycast_spheres(
        Ray3D(origin=Vec3(x=0.0, y=0.0, z=0.0), direction=Vec3(x=1.0, y=0.0, z=0.0)),
        [target],
    )
    assert miss is None


if __name__ == "__main__":
    test_sphere_ground_bounce_and_collision()
    test_raycast_hit_and_miss()
    print("OK internal: physics-3d")
