from setuptools import setup, find_packages

setup(
    name="workspace-mockups-tryon",
    version="2.0.0",
    description="R3F Decal mockups, OpenCV homography warp, and IDM-VTON.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
