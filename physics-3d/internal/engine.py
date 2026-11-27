"""Standalone pure-Python 3D rigid-body sphere physics & raycasting engine."""

import math
from typing import List, Optional, Tuple
from .models import (
    Physics3DHealthStatus,
    Ray3D,
    RayHit,
    RigidBody3D,
    Sim3DRequest,
    Sim3DResult,
    Vec3,
)


def _dot(a: Vec3, b: Vec3) -> float:
    return a.x * b.x + a.y * b.y + a.z * b.z


def _sub(a: Vec3, b: Vec3) -> Vec3:
    return Vec3(x=a.x - b.x, y=a.y - b.y, z=a.z - b.z)


def _add(a: Vec3, b: Vec3) -> Vec3:
    return Vec3(x=a.x + b.x, y=a.y + b.y, z=a.z + b.z)


def _scale(v: Vec3, s: float) -> Vec3:
    return Vec3(x=v.x * s, y=v.y * s, z=v.z * s)


def _normalize(v: Vec3) -> Vec3:
    length = math.sqrt(_dot(v, v))
    if length == 0.0:
        raise ValueError("Cannot normalize zero-length vector")
    return _scale(v, 1.0 / length)


def simulate_3d_step(req: Sim3DRequest) -> Sim3DResult:
    """Integrate 3D rigid spheres, resolve ground & sphere-sphere contacts, and compute KE."""
    if req.dt <= 0:
        raise ValueError("dt must be positive")

    bodies = [b.model_copy(deep=True) for b in req.bodies]
    for b in bodies:
        if b.is_static:
            continue
        b.velocity = _add(b.velocity, _scale(req.gravity, req.dt))
        b.position = _add(b.position, _scale(b.velocity, req.dt))
        if b.position.y - b.radius < req.ground_y:
            b.position.y = req.ground_y + b.radius
            if b.velocity.y < 0:
                b.velocity.y = -b.velocity.y * b.restitution

    contacts: List[Tuple[str, str]] = []
    for i in range(len(bodies)):
        for j in range(i + 1, len(bodies)):
            a, b = bodies[i], bodies[j]
            delta = _sub(b.position, a.position)
            dist_sq = _dot(delta, delta)
            min_dist = a.radius + b.radius
            if dist_sq < min_dist * min_dist:
                contacts.append((a.id, b.id))
                dist = math.sqrt(dist_sq) if dist_sq > 1e-12 else 1e-6
                normal = _scale(delta, 1.0 / dist) if dist_sq > 1e-12 else Vec3(x=1.0, y=0.0, z=0.0)
                rel_vel = _sub(b.velocity, a.velocity)
                vel_along_normal = _dot(rel_vel, normal)
                if vel_along_normal < 0:
                    e = min(a.restitution, b.restitution)
                    inv_m_a = 0.0 if a.is_static else 1.0 / max(a.mass, 1e-6)
                    inv_m_b = 0.0 if b.is_static else 1.0 / max(b.mass, 1e-6)
                    if inv_m_a + inv_m_b > 0:
                        j_imp = -(1.0 + e) * vel_along_normal / (inv_m_a + inv_m_b)
                        impulse = _scale(normal, j_imp)
                        if not a.is_static:
                            a.velocity = _sub(a.velocity, _scale(impulse, inv_m_a))
                        if not b.is_static:
                            b.velocity = _add(b.velocity, _scale(impulse, inv_m_b))

    ke = 0.0
    for b in bodies:
        if not b.is_static:
            ke += 0.5 * b.mass * _dot(b.velocity, b.velocity)

    return Sim3DResult(bodies=bodies, contacts=contacts, kinetic_energy=round(ke, 4))


def raycast_spheres(ray: Ray3D, bodies: List[RigidBody3D]) -> Optional[RayHit]:
    """Find the closest ray-sphere intersection along ray.direction."""
    direction = _normalize(ray.direction)
    closest: Optional[RayHit] = None

    for b in bodies:
        oc = _sub(ray.origin, b.position)
        proj = _dot(oc, direction)
        c = _dot(oc, oc) - b.radius * b.radius
        disc = proj * proj - c
        if disc < 0.0:
            continue
        t = -proj - math.sqrt(disc)
        if t < 0.0:
            t = -proj + math.sqrt(disc)
        if t >= 0.0 and (closest is None or t < closest.distance):
            hit_pt = _add(ray.origin, _scale(direction, t))
            closest = RayHit(
                body_id=b.id,
                distance=round(t, 4),
                point=Vec3(x=round(hit_pt.x, 4), y=round(hit_pt.y, 4), z=round(hit_pt.z, 4)),
            )
    return closest


def get_health() -> Physics3DHealthStatus:
    """Return service health metadata for physics-3d."""
    return Physics3DHealthStatus()
