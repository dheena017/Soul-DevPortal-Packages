from setuptools import setup, find_packages

setup(
    name="workspace-spatial-xr",
    version="2.0.0",
    description="React Three XR, equirectangular v360 projection, and USDZ export.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
