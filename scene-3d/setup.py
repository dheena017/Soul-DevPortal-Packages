from setuptools import setup, find_packages

setup(
    name="workspace-scene-3d",
    version="2.0.0",
    description="React Three Fiber scenes, Blender Python, Trimesh, and CadQuery.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
