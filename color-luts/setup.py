from setuptools import setup, find_packages

setup(
    name="workspace-color-luts",
    version="2.0.0",
    description="Three.js LUT shader passes, 3D LUTs, and tone mapping.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
