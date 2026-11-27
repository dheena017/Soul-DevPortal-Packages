from setuptools import setup, find_packages

setup(
    name="workspace-ai-3d",
    version="2.0.0",
    description="Generate .glb 3D meshes via TripoSR, Hunyuan3D, Trellis & Meshy.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
