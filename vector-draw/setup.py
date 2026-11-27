from setuptools import setup, find_packages

setup(
    name="workspace-vector-draw",
    version="2.0.0",
    description="Interactive vector paths, SVG generation, and raster-to-SVG tracing.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
