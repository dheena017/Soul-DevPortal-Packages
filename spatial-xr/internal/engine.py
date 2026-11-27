"""Core internal engine for spatial-xr (6DoF math, ray-plane hit testing, projection)."""

import math
from .models import (
    EulerAnglesDeg,
    HitTestRay,
    HitTestResult,
    PlaneTarget,
    ProjectPointRequest,
    ProjectionResult,
    Quaternion,
    Vec3,
)


def normalize_quaternion(q: Quaternion) -> Quaternion:
    """Normalize a quaternion to unit length."""
    norm = math.sqrt(q.x * q.x + q.y * q.y + q.z * q.z + q.w * q.w)
    if norm < 1e-12:
        return Quaternion(x=0.0, y=0.0, z=0.0, w=1.0)
    return Quaternion(
        x=round(q.x / norm, 8),
        y=round(q.y / norm, 8),
        z=round(q.z / norm, 8),
        w=round(q.w / norm, 8),
    )


def euler_to_quaternion(euler: EulerAnglesDeg) -> Quaternion:
    """Convert ZYX Euler angles in degrees to a unit quaternion."""
    r = math.radians(euler.roll) * 0.5
    p = math.radians(euler.pitch) * 0.5
    y = math.radians(euler.yaw) * 0.5

    cr, sr = math.cos(r), math.sin(r)
    cp, sp = math.cos(p), math.sin(p)
    cy, sy = math.cos(y), math.sin(y)

    return normalize_quaternion(
        Quaternion(
            w=cr * cp * cy + sr * sp * sy,
            x=sr * cp * cy - cr * sp * sy,
            y=cr * sp * cy + sr * cp * sy,
            z=cr * cp * sy - sr * sp * cy,
        )
    )


def quaternion_to_euler(q: Quaternion) -> EulerAnglesDeg:
    """Convert a quaternion to ZYX Euler angles in degrees."""
    q = normalize_quaternion(q)
    sinr_cosp = 2.0 * (q.w * q.x + q.y * q.z)
    cosr_cosp = 1.0 - 2.0 * (q.x * q.x + q.y * q.y)
    roll = math.atan2(sinr_cosp, cosr_cosp)

    sinp = 2.0 * (q.w * q.y - q.z * q.x)
    pitch = math.copysign(math.pi / 2.0, sinp) if abs(sinp) >= 1.0 else math.asin(sinp)

    siny_cosp = 2.0 * (q.w * q.z + q.x * q.y)
    cosy_cosp = 1.0 - 2.0 * (q.y * q.y + q.z * q.z)
    yaw = math.atan2(siny_cosp, cosy_cosp)

    return EulerAnglesDeg(
        roll=round(math.degrees(roll), 6),
        pitch=round(math.degrees(pitch), 6),
        yaw=round(math.degrees(yaw), 6),
    )


def raycast_plane(ray: HitTestRay, plane: PlaneTarget) -> HitTestResult:
    """Intersect a 3D ray with a spatial plane for XR hit-testing."""
    denom = (
        ray.direction.x * plane.normal.x
        + ray.direction.y * plane.normal.y
        + ray.direction.z * plane.normal.z
    )
    if abs(denom) < 1e-8:
        return HitTestResult(hit=False)

    dx = plane.point.x - ray.origin.x
    dy = plane.point.y - ray.origin.y
    dz = plane.point.z - ray.origin.z
    t = (dx * plane.normal.x + dy * plane.normal.y + dz * plane.normal.z) / denom

    if t < 0.0:
        return HitTestResult(hit=False)

    hit_pt = Vec3(
        x=round(ray.origin.x + t * ray.direction.x, 6),
        y=round(ray.origin.y + t * ray.direction.y, 6),
        z=round(ray.origin.z + t * ray.direction.z, 6),
    )
    return HitTestResult(hit=True, distance=round(t, 6), hit_point=hit_pt)


def project_point_to_viewport(req: ProjectPointRequest) -> ProjectionResult:
    """Project a 3D world point onto a 2D viewport assuming camera looks down -Z."""
    rx = req.point_world.x - req.camera_position.x
    ry = req.point_world.y - req.camera_position.y
    rz = req.point_world.z - req.camera_position.z

    depth = -rz
    if depth <= 1e-6:
        return ProjectionResult(
            visible=False, ndc_x=0.0, ndc_y=0.0, pixel_x=0.0, pixel_y=0.0, depth=round(depth, 6)
        )

    f = 1.0 / math.tan(math.radians(req.fov_y_deg) * 0.5)
    ndc_x = (rx * f / req.aspect_ratio) / depth
    ndc_y = (ry * f) / depth

    visible = -1.0 <= ndc_x <= 1.0 and -1.0 <= ndc_y <= 1.0
    pixel_x = (ndc_x * 0.5 + 0.5) * req.viewport_width
    pixel_y = (0.5 - ndc_y * 0.5) * req.viewport_height

    return ProjectionResult(
        visible=visible,
        ndc_x=round(ndc_x, 6),
        ndc_y=round(ndc_y, 6),
        pixel_x=round(pixel_x, 2),
        pixel_y=round(pixel_y, 2),
        depth=round(depth, 6),
    )
