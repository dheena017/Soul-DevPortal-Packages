"""Core internal engine for splats-3d (3D Gaussian Splatting)."""

import math
from typing import List, Set
from .models import (
    CameraOrbitRequest,
    CameraPose,
    GaussianSplat,
    PLYHeaderInfo,
    PLYProperty,
    SplatSceneStats,
    Vec3,
)

_REQUIRED_3DGS_PROPS: Set[str] = {
    "x", "y", "z", "opacity", "scale_0", "scale_1", "scale_2", "rot_0", "rot_1", "rot_2", "rot_3"
}


def parse_ply_header(header_text: str) -> PLYHeaderInfo:
    """Parse an ASCII/binary PLY header and detect 3D Gaussian Splat attributes."""
    lines = [line.strip() for line in header_text.splitlines() if line.strip()]
    if not lines or lines[0].lower() != "ply":
        raise ValueError("Invalid PLY header: must start with 'ply'")

    fmt = "unknown"
    vertex_count = 0
    properties: List[PLYProperty] = []
    in_vertex_element = False

    for line in lines[1:]:
        if line == "end_header":
            break
        parts = line.split()
        if parts[0] == "format" and len(parts) >= 2:
            fmt = " ".join(parts[1:])
        elif parts[0] == "element" and len(parts) >= 3:
            in_vertex_element = parts[1] == "vertex"
            if in_vertex_element:
                vertex_count = int(parts[2])
        elif parts[0] == "property" and len(parts) >= 3 and in_vertex_element:
            properties.append(PLYProperty(dtype=parts[1], name=parts[2]))

    prop_names = {p.name for p in properties}
    has_3dgs = _REQUIRED_3DGS_PROPS.issubset(prop_names)
    sh_rest_count = sum(1 for name in prop_names if name.startswith("f_rest_"))
    if sh_rest_count >= 45:
        sh_degree = 3
    elif sh_rest_count >= 24:
        sh_degree = 2
    elif sh_rest_count >= 9:
        sh_degree = 1
    else:
        sh_degree = 0

    return PLYHeaderInfo(
        format=fmt,
        vertex_count=vertex_count,
        properties=properties,
        has_gaussian_attributes=has_3dgs,
        sh_degree=sh_degree,
    )


def analyze_splat_cloud(splats: List[GaussianSplat]) -> SplatSceneStats:
    """Compute spatial bounding box, centroid, bounding radius, and mean attributes."""
    if not splats:
        raise ValueError("splats list must not be empty")

    xs = [s.position.x for s in splats]
    ys = [s.position.y for s in splats]
    zs = [s.position.z for s in splats]

    b_min = Vec3(x=min(xs), y=min(ys), z=min(zs))
    b_max = Vec3(x=max(xs), y=max(ys), z=max(zs))
    n = float(len(splats))
    cx, cy, cz = sum(xs) / n, sum(ys) / n, sum(zs) / n
    centroid = Vec3(x=cx, y=cy, z=cz)

    max_dist_sq = max(
        (s.position.x - cx) ** 2 + (s.position.y - cy) ** 2 + (s.position.z - cz) ** 2
        for s in splats
    )
    mean_opacity = sum(s.opacity for s in splats) / n
    mean_scale = sum((s.scale.x + s.scale.y + s.scale.z) / 3.0 for s in splats) / n

    return SplatSceneStats(
        splat_count=len(splats),
        bounds_min=b_min,
        bounds_max=b_max,
        centroid=centroid,
        bounding_radius=round(math.sqrt(max_dist_sq), 6),
        mean_opacity=round(mean_opacity, 6),
        mean_scale=round(mean_scale, 6),
    )


def generate_orbit_path(req: CameraOrbitRequest) -> List[CameraPose]:
    """Generate a smooth 360-degree orbital camera path around a target center."""
    elev_rad = math.radians(req.elevation_deg)
    horiz_r = req.radius * math.cos(elev_rad)
    y_offset = req.radius * math.sin(elev_rad)

    poses: List[CameraPose] = []
    for i in range(req.num_frames):
        theta = (2.0 * math.pi * i) / req.num_frames
        px = req.center.x + horiz_r * math.cos(theta)
        py = req.center.y + y_offset
        pz = req.center.z + horiz_r * math.sin(theta)
        poses.append(
            CameraPose(
                frame_index=i,
                position=Vec3(x=round(px, 6), y=round(py, 6), z=round(pz, 6)),
                target=req.center,
                up=Vec3(x=0.0, y=1.0, z=0.0),
                fov_deg=req.fov_deg,
            )
        )
    return poses
