from setuptools import setup, find_packages

setup(
    name="workspace-image-maker",
    version="2.0.0",
    description="Canvas/SVG composition and local FLUX.1/SDXL/ComfyUI generation.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
