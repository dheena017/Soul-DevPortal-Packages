"""Isolated internal unit tests for splats-3d."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import analyze_splat_cloud, generate_orbit_path, parse_ply_header
from internal.models import CameraOrbitRequest, GaussianSplat, Vec3

SAMPLE_PLY = """ply
format binary_little_endian 1.0
element vertex 125000
property float x
property float y
property float z
property float opacity
property float scale_0
property float scale_1
property float scale_2
property float rot_0
property float rot_1
property float rot_2
property float rot_3
property float f_rest_0
property float f_rest_1
property float f_rest_2
property float f_rest_3
property float f_rest_4
property float f_rest_5
property float f_rest_6
property float f_rest_7
property float f_rest_8
end_header
"""


def test_parse_ply_header() -> None:
    info = parse_ply_header(SAMPLE_PLY)
    assert info.vertex_count == 125000
    assert info.has_gaussian_attributes is True
    assert info.sh_degree == 1


def test_analyze_splat_cloud() -> None:
    splats = [
        GaussianSplat(position=Vec3(x=0.0, y=0.0, z=0.0), opacity=0.8),
        GaussianSplat(position=Vec3(x=2.0, y=0.0, z=0.0), opacity=0.4),
    ]
    stats = analyze_splat_cloud(splats)
    assert stats.splat_count == 2
    assert stats.centroid.x == 1.0
    assert stats.bounding_radius == 1.0
    assert abs(stats.mean_opacity - 0.6) < 1e-6


def test_generate_orbit_path() -> None:
    poses = generate_orbit_path(CameraOrbitRequest(radius=4.0, elevation_deg=0.0, num_frames=4))
    assert len(poses) == 4
    assert abs(poses[0].position.x - 4.0) < 1e-5
    assert abs(poses[1].position.z - 4.0) < 1e-5


if __name__ == "__main__":
    test_parse_ply_header()
    test_analyze_splat_cloud()
    test_generate_orbit_path()
    print("OK internal: splats-3d")
