"""Isolated internal unit tests for game-2d."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import detect_aabb_collisions, step_2d_world
from internal.models import AABBBody, Step2DRequest


def test_step_gravity_and_floor_bounce() -> None:
    player = AABBBody(id="player", x=100, y=575, width=32, height=32, vy=100, restitution=0.5)
    res = step_2d_world(Step2DRequest(bodies=[player], dt=0.1, bounds_height=600))
    assert res.bodies[0].y == 568.0
    assert res.bodies[0].vy < 0.0  # bounced upward


def test_aabb_collision_detection() -> None:
    a = AABBBody(id="a", x=10, y=10, width=50, height=50)
    b = AABBBody(id="b", x=40, y=40, width=50, height=50)
    pairs = detect_aabb_collisions([a, b])
    assert len(pairs) == 1
    assert pairs[0].overlap_x == 20.0
    assert pairs[0].overlap_y == 20.0


if __name__ == "__main__":
    test_step_gravity_and_floor_bounce()
    test_aabb_collision_detection()
    print("OK internal: game-2d")
