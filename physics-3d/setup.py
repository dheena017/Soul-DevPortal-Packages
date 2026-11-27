from setuptools import setup, find_packages

setup(
    name="workspace-physics-3d",
    version="2.0.0",
    description="Rapier/Cannon-es browser physics and PyBullet/Trimesh collision baking.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
