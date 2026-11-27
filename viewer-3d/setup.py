from setuptools import setup, find_packages

setup(
    name="workspace-viewer-3d",
    version="2.0.0",
    description="GLTF/GLB viewer and Trimesh/Assimp/pygltflib mesh conversion.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
