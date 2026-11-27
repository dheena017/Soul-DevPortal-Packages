from setuptools import setup, find_packages

setup(
    name="workspace-shader-graph",
    version="2.0.0",
    description="GLSL/WGSL node shader graph and PBR texture map generator.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
